# Subject sources

Each `s_<subject>.py` writes one subject in the `data/curriculum.json` format, using `mk.py`.
Spec points are short summaries in our own words with the official spec number (exam board copyright),
plus a link to the official specification. `[H]` marks Higher tier only content.

Fields beyond the original format, used by subjects added from December 2026:
`icon` (reuse another subject's icon), `papers` (default exam dates), `past` (past-paper page),
`qual` (website name, code, slug), `note` (options or set texts covered, shown in the subject picker) and `opts` (option groups: name, how many to take, choices with their topic ids; the app shows a "Which options do you take?" box and switches the other choices off).

To change one: edit the script, run it in this folder (`python3 s_bio.py` writes `bio8461.json`),
then replace that subject in `data/curriculum.json` and run `python3 tools/build.py`.
