# SPDX-License-Identifier: Apache-2.0 (the script; the data it writes is CC BY-SA 4.0)
"""Build the word data from English Wiktionary, as extracted by wiktextract
(kaikki.org), read from standard input one entry per line:

    curl -s https://kaikki.org/dictionary/English/kaikki.org-dictionary-English.jsonl \\
        | python tools/build.py ovos_teacher_data_wiktionary/data

English Wiktionary's translation tables are the hub (on an entry or on
each of its senses). Every English word has
senses, and each sense lists its translations: "dog – a domestic animal" has
da hund, de Hund (masculine), fr chien (masculine) … Every word in the same
sense means the same, so a sense ties all our languages together at once:
Danish "egern" and German "Eichhörnchen" share the sense of "squirrel".

Written, gzipped and tab separated:

    senses.tsv.gz   id, part of speech, how many of our languages it has
                    (a sense every language has is an everyday one), the
                    English gloss of the sense
    <lang>.tsv.gz   word, sense id, gender (m, f, n, c or empty) – in
                    Wiktionary's own order, the usual word first

English has the headword of each sense, and the sense's English synonyms.

for English (the headwords) and every Emkay language. Only senses with
translations into at least MIN_LANGS of them are kept – the everyday words a
child meets, not the rare ones – and only common parts of speech.
"""
import gzip
import json
import os
import sys
from collections import defaultdict

LANGS = ["ca", "da", "de", "es", "eu", "fr", "gl", "it", "nb", "nl", "pt", "sv"]
ALIASES = {"no": "nb", "nob": "nb"}
POS = {"noun", "verb", "adj", "adv", "pron", "prep", "conj", "intj", "num", "phrase"}
GENDERS = {"masculine": "m", "feminine": "f", "neuter": "n", "common": "c", "common-gender": "c"}
#: the standard language behind each code – "Bavarian German" and "Alemannic
#: German" share German's code, but a child learning German wants German
NAMES = {"ca": {"Catalan"}, "da": {"Danish"}, "de": {"German"}, "es": {"Spanish"}, "eu": {"Basque"},
         "fr": {"French"}, "gl": {"Galician"}, "it": {"Italian"}, "nb": {"Norwegian Bokmål", "Norwegian"},
         "nl": {"Dutch"}, "pt": {"Portuguese"}, "sv": {"Swedish"}}
DIALECT_TAGS = {"Alemannic-German", "Swiss-German", "Austrian", "Bavarian", "dialectal", "obsolete", "archaic",
                "Nynorsk", "Brazil"}
MIN_LANGS = int(os.environ.get("MIN_LANGS", "4"))
MAX_WORD = 40


def clean(word):
    word = (word or "").strip()
    if not word or len(word) > MAX_WORD or "\t" in word or "\n" in word:
        return None
    return word


def main(out):
    os.makedirs(out, exist_ok=True)
    senses = []                                  # (pos, gloss)
    words = defaultdict(list)                    # lang -> [(word, sid, gender)]
    seen = 0
    for line in sys.stdin:
        try:
            e = json.loads(line)
        except ValueError:
            continue
        seen += 1
        if seen % 200000 == 0:
            print(f"{seen} entries, {len(senses)} senses", file=sys.stderr, flush=True)
        if e.get("lang_code") != "en" or e.get("pos") not in POS:
            continue
        head = clean(e.get("word"))
        if not head:
            continue
        groups = defaultdict(list)
        # translations on the entry, grouped by their sense's gloss, and on each sense
        tables = [(t.get("sense") or "", t) for t in e.get("translations") or []]
        for s in e.get("senses") or []:
            gloss = ((s.get("glosses") or [""])[0])
            tables += [(t.get("sense") or gloss, t) for t in s.get("translations") or []]
        synonyms = defaultdict(list)            # English synonyms of a sense
        for s in e.get("senses") or []:
            gloss = ((s.get("glosses") or [""])[0])
            synonyms[gloss] += [w for w in (clean(x.get("word")) for x in s.get("synonyms") or []) if w]
        for gloss, t in tables:
            code = t.get("code") or t.get("lang_code")
            code = ALIASES.get(code, code)
            word = clean(t.get("word"))
            tags = t.get("tags") or []
            if code in LANGS and word and t.get("lang") in NAMES[code] and not DIALECT_TAGS & set(tags):
                groups[gloss].append((code, word, tags))
        for gloss, trs in groups.items():
            if len({c for c, _, _ in trs}) < MIN_LANGS:
                continue
            sid = len(senses)
            langs = len({c for c, _, _ in trs})
            senses.append((e["pos"], langs, " ".join(gloss.split())[:200]))
            words["en"].append((head, sid, ""))
            for syn in synonyms.get(gloss, []):
                if syn != head:
                    words["en"].append((syn, sid, ""))
            done = set()
            for code, word, tags in trs:
                if (code, word) in done:
                    continue
                done.add((code, word))
                gender = next((GENDERS[t] for t in tags if t in GENDERS), "")
                words[code].append((word, sid, gender))
    with gzip.open(os.path.join(out, "senses.tsv.gz"), "wt", encoding="utf-8", compresslevel=9) as f:
        for sid, (pos, langs, gloss) in enumerate(senses):
            f.write(f"{sid}\t{pos}\t{langs}\t{gloss}\n")
    for lang, rows in words.items():
        with gzip.open(os.path.join(out, f"{lang}.tsv.gz"), "wt", encoding="utf-8", compresslevel=9) as f:
            for word, sid, gender in rows:
                f.write(f"{word}\t{sid}\t{gender}\n")
    print(f"done: {seen} entries, {len(senses)} senses, "
          + ", ".join(f"{k} {len(v)}" for k, v in sorted(words.items())), file=sys.stderr)


if __name__ == "__main__":
    main(sys.argv[1])
