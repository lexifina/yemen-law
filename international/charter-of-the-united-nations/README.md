# ميثاق الأمم المتحدة

Reference text: an international instrument named by the Constitution (المادة 6 من الدستور: تؤكد الدولة العمل بميثاق الأمم المتحدة والإعلان العالمي لحقوق الإنسان وميثاق جامعة الدول العربية). It is not this state's own
legislation; it is held here because the Constitution relies on it.

- Instrument: signed at San Francisco on 26 June 1945, in force 24 October 1945; the text includes the amendments to Articles 23, 27, 61 and 109 (in force 1965, 1968 and 1973).
- Text: the Arabic text published by the United Nations (un.org),
  <https://www.un.org/ar/about-us/un-charter/full-text>, retrieved 2026-12-10; sha256 of the page `da8ac9b76e75f2e6555032eb1fe4d33eb1ea46da43149db95ecee823911841b6`.
- Files: `preamble.md`, `art-001.md` to `art-111.md` (one per article, one paragraph per
  line of the source), `closing.md` where the text has a closing clause, and `structure.md` (the part and chapter
  headings, each with the article it precedes). Every line written was checked against the page (263/263).
- Reproduce: `python -X utf8 tools/constitution/intl_texts.py un-charter ar --repo .`
