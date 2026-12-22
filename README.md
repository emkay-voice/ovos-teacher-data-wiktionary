# <img src='https://raw.githubusercontent.com/emkay-voice/ovos-teacher-data-wiktionary/main/icon.png' card_color='#37474F' width='50' height='50' style='vertical-align:bottom'/> Words from Wiktionary – data for Emkay's teachers

> **Concept** – an idea being tried out: built, but not yet used day to day.

What a word is in another language, what it means, and other words for it – in
every [Emkay](https://github.com/emkay-voice/emkay) language, **offline**.
Nothing that is said is sent anywhere, which is why Emkay doesn't use
OpenVoiceOS' translation plugins.

It is **data, not code**: the words come from Wiktionary and are licensed
CC BY-SA 4.0, so they live here, apart from the Apache-2.0 code of the teachers
([the rule](https://github.com/emkay-voice/ovos-teacher-core/blob/main/docs/DATA.md)).
The [language teacher](https://github.com/emkay-voice/ovos-skill-language-teacher)
uses it for "hvad hedder egern på engelsk?", "hvad betyder ubiquitous?" and
"andre ord for glad" – and then offers to put the word on the child's word list.

[![Build](https://github.com/emkay-voice/ovos-teacher-data-wiktionary/actions/workflows/publish.yml/badge.svg)](https://github.com/emkay-voice/ovos-teacher-data-wiktionary/actions/workflows/publish.yml)

## Install

```
pip install ovos-teacher-data-wiktionary
```

Teachers find it through teacher-core: `ovos_teacher_core.data.get("wiktionary")`.

## What is in it

English Wiktionary's translation tables are the hub. Every sense of an English
word lists its translations, so all the words in one sense mean the same thing:
Danish *egern*, English *squirrel* and German *Eichhörnchen* share a sense, and
Danish *glad* and *lykkelig* do too. That ties every language to every other
at once, sense by sense, without going through English word by word.

About 70,000 senses – the everyday ones, translated into at least four of the
languages – in Catalan, Danish, Dutch, English, Basque, French, Galician, German,
Italian, Norwegian, Portuguese, Spanish and Swedish. **6 MB** in all, gzipped,
small enough for Emkay Light.

```
data/senses.tsv.gz   id, part of speech, how many languages have it, English gloss
data/<lang>.tsv.gz   word, sense id, gender (m, f, n, c or empty) – the usual word first
```

## Building it again

```
curl -s https://kaikki.org/dictionary/English/kaikki.org-dictionary-English.jsonl \
    | python tools/build.py ovos_teacher_data_wiktionary/data
```

It reads the 3.4 GB extract as it downloads and keeps nothing else (about 20
minutes).

## Questions and ideas

Ask, share an idea or show what you made in [Teachers](https://github.com/orgs/emkay-voice/discussions/categories/teachers) in Emkay's discussions – reading needs no account. Something that doesn't work goes in this repo's [issues](https://github.com/emkay-voice/ovos-teacher-data-wiktionary/issues).

## License

The data: **CC BY-SA 4.0** – see [LICENSE](LICENSE) and [CREDITS.md](CREDITS.md).
`tools/build.py`: Apache-2.0. Made by [emkay-voice](https://github.com/emkay-voice), maintained by Andreas Lorensen.
