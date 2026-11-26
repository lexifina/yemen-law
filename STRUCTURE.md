# Structure of yemen-law

Folder names are in Arabic, the language people search Yemeni law in. Years and numbers use Western digits.
Every folder holds at most 1,000 entries.

| Folder | What | One file is |
| --- | --- | --- |
| `دستور/` | The Constitution of the Republic of Yemen | one article (`art-001.md`) |
| `قوانين/<السنة>/<الرقم>-<الموضوع>/` | Laws (قانون), by year and number | one article (`مادة-001.md`) |
| `قرارات-جمهورية/<السنة>/<الرقم>-<الموضوع>/` | Republican decrees and decree-laws (قرار جمهوري، قرار جمهوري بقانون) | one article |
| `لوائح/<السنة>/<الرقم>-<الموضوع>/` | Executive and other regulations (لائحة) | one article |
| `قرارات/<السنة>/<الرقم>-<الموضوع>/` | Decisions of the Prime Minister, the Council of Ministers and ministers | one article |
| `اتفاقيات/<السنة>/<الموضوع>/` | Treaties Yemen is party to, by the year Yemen joined | one article |
| `data/`, `tools/` | Tables, charts and the tools to read the history | |

## Versions and dates

- One commit per version of an instrument, in the order the versions took effect.
- The author date is 12:00 Aden time on the day the version took effect. Before 1970 the date is 1970-01-01 and the
  real day starts the commit subject.
- Every commit carries the trailers `Kind:`, `In-force:` (the day) and `In-force-basis:` (the clause or date the day
  comes from: the instrument's own entry-into-force article read with its date of issue, or the latest amendment the
  text shows), and `Source:`.
- An instrument whose day cannot be read from the text is held, not committed.
- The author is the instrument itself (or, for a consolidated text, the latest amending instrument).

## Sources

- The legal library of the Office of the Attorney General (agoyemen.net), which publishes the texts with the
  amendments marked.
- Laws and official acts are texts of the state, published for the public.

`constitution/` was renamed `دستور/` on 2026-11-26 (a rename only; no text changed).
