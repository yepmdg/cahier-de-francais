# Cahier de français

Personal French study page for the Swiss FIDE exam (A2-B1): flashcards, fill-in exercises, verb tense drills and a mistake log that repeats wrong answers until they are fixed.

- `cahier_de_francais.html`: the built page (single file, works offline; progress is saved in the browser, or in the private account store when opened as a Claude artifact).
- `french_flashcards_anki.tsv`: the cards as a tab-separated file for Anki (File > Import).
- `src/`: sources and build. See `src/REFRESH.md` for formats and the build command.

Build:

```bash
cd src && python3 -I build.py ../cahier_de_francais.html ../french_flashcards_anki.tsv
```
