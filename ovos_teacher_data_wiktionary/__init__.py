"""Words in every Emkay language, from Wiktionary – data for Emkay's teachers.

Data only, no code that runs: teacher-core finds it through the
``ovos.teacher.data`` entry point (``ovos_teacher_core.data.get("wiktionary")``).
The files in ``data/`` are licensed CC BY-SA 4.0 (see LICENSE and CREDITS.md).
"""
from os.path import dirname, join

DATA = {"path": join(dirname(__file__), "data"),
        "license": "CC BY-SA 4.0",
        "credit": "Words from Wiktionary (wiktionary.org), its contributors, extracted by "
                  "wiktextract (kaikki.org)"}
