# Credits

The words in `ovos_teacher_data_wiktionary/data/` come from
**[English Wiktionary](https://en.wiktionary.org)**, written by its contributors
and licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
(LICENSE). The history of every page, with its authors, is on Wiktionary.

They were extracted from Wiktionary by
**[wiktextract](https://github.com/tatuylonen/wiktextract)** (Tatu Ylonen) and
downloaded as the English dictionary from **[kaikki.org](https://kaikki.org)**.

## What was changed

`tools/build.py` keeps only part of it and puts it in another form:

- only English words' translation tables, and of those only the translations into
  Catalan, Danish, Dutch, Basque, French, Galician, German, Italian, Norwegian
  Bokmål, Portuguese, Spanish and Swedish – standard languages, not dialects;
- only senses translated into at least four of them (everyday words);
- the word, the sense it belongs to, its gender – and for each sense its part of
  speech, how many of the languages have it, and its short English gloss;
- for English, also the synonyms listed for a sense.

Definitions, examples, quotations, etymologies and pronunciations are left out.
The data is shared under the same licence, CC BY-SA 4.0.
