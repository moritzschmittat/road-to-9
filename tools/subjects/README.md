# Subject sources

Each `s_<subject>.py` writes one subject in the `data/curriculum.json` format, using `mk.py`.
Spec points are short summaries in our own words with the official spec number (exam board copyright),
plus a link to the official specification. `[H]` marks Higher tier only content.

Fields beyond the original format, used by subjects added from December 2026:
`icon` (reuse another subject's icon), `papers` (default exam dates), `past` (past-paper page),
`qual` (website name, code, slug), `note` (options or set texts covered, shown in the subject picker) and `opts` (option groups: name, how many to take, choices with their topic ids; with `books: 1` on each group; the app asks and takes the other choices out of the plan).

To change one: edit the script, run it in this folder (`python3 s_bio.py` writes `bio8461.json`),
then replace that subject in `data/curriculum.json` and run `python3 tools/build.py`.

Subjects with options or set books are built in two steps: the first script made the original topics; `s_lit4et1.py`, `s_rs8062.py`,
`s_hist8145.py`, `s_hist1hi0.py`, `s_lit1et0.py`, `s_dt8552mat.py` and `s_classics.py` (Latin and Greek) add the other choices straight to `data/curriculum.json` (run in this folder, any number of times).
`s_geog.py` only sets the groups for Geography.
AQA's historic environment sites change every year: see `s_hist8145.py`. OCR's Latin and Greek texts and topics are for 2027 and 2028: see `s_classics.py`.
