# Daily refresh of the "Cahier de français" artifact

Page: https://claude.ai/artifact/J77jNZKadJFU8JLonWwMBz (private, declares db + user for the private mistake log)
Sources: ~/Desktop/fr (Andrea's exercise files, subfolders 1..N) and Google Classroom course "Objectif FIDE"
(https://classroom.google.com/u/2/w/NjcxMTQzNjE5NTI3/t/all, Google account /u/2, teacher Paola Scuotto).

## Files in this folder
- cards.txt: flashcards, one per line: `cat|English prompt|French answer|note|what Andrea wrote (his mistake, optional)`.
  Categories: open, formal, close, invite, polite, spell, grammar, verbs, numbers, image, phone, talk, work, shop.
  Alternatives in the French answer are separated by ` / `. Exactly 5 fields, no `|` inside fields.
- exercises.txt: handmade fill-ins `set|sentence with one ___|answer;alt|hint` (sets: accents, verbs, formal, invite, phone, grammar, numbers).
- verbs.txt: verb tables (present forms, past participle, auxiliary, conditional stem). Other tenses are generated.
- verbs_ctx.txt: tense sentences `tense|verb|sentence with one ___|answers` (tense: pres, imp, pc, cond).
- build.py: LETTERS (model letters with labelled parts) and CATS live here. It also generates 3 to 4 exercises per card,
  all verb drills, and ranks verbs by frequency in ~/Desktop/fr.
- template.html: the page. Do not touch the progress/db code.
- state.json: what was already processed (fr file mtimes/sizes, Classroom materials with "Ultima modifica" and file names).
- render.swift: `swift render.swift <pdf> <outdir> <page numbers...>` renders PDF pages to JPEG (to see handwriting or ticks).

## Rules for new content
- Correct French with all accents. English prompts. Never use the em dash character anywhere.
- Andrea's own mistakes are the most valuable: put what he wrote in field 5 and the corrected French in field 3.
- Teacher corrections (files named *corrigé*) replace the matching model in LETTERS and add their new phrases as cards.
- New verbs that matter can be added to verbs.txt (check every generated form before publishing).
- Keep cards short; one idea per card.

## Build and check
cd ~/Documents/french_flashcards/src
python3 -I build.py ../cahier_de_francais.html ../french_flashcards_anki.tsv
node -e "const h=require('fs').readFileSync(process.env.HOME+'/Documents/french_flashcards/cahier_de_francais.html','utf8');new Function(h.split('<script>')[1].split('</script>')[0].replace(/document|localStorage/g,'void 0&&x'));console.log('ok')"
grep -c '—' ../cahier_de_francais.html   (must print 0)

## Publish
Artifact tool: action "read" on the page URL first, then publish file_path ~/Documents/french_flashcards/cahier_de_francais.html
with that url and label "Daily refresh DD.MM.YY". Do not pass `capabilities` (keeps db + user, so Andrea's progress stays).

## Other source files
- oral_research.md: FIDE oral exam research (situations with vocabulary and model answers, phone scripts, questions). oral_parse.py reads it; its vocabulary becomes "Oral exam words" cards.
- letters_keys.py: KEY_FORMULAS highlighted inside the model letters, and BANK (formula bank by section, formal/informal). Add new key formulas here when a letter model changes.
- wrap.py: wraps the built page into a full HTML document (used for the Android app and local preview).
- ../android/build_apk.sh: builds ../android/out/cahier.apk (offline Android app). Needs JDK 17 (Homebrew openjdk@17) and the Android SDK in /opt/homebrew/share/android-commandlinetools. The signing key (android/release.keystore + keystore.pass) is local only and must never be committed or replaced, or the app can't be updated on the phone.

## GitHub (private repo yepmdg/cahier-de-francais)
Use the yepmdg login only for this repo, without switching the default gh account:
export GH_TOKEN=$(gh auth token --user yepmdg)
git -c user.name=yepmdg -c user.email=yepmdg@users.noreply.github.com commit -m "Daily refresh DD.MM.YY"
git -c credential.helper= -c credential.helper='!f() { echo username=yepmdg; echo "password=$GH_TOKEN"; }; f' push origin main
Before every push: `git grep -n -E -f src/.private_patterns HEAD` must find nothing. src/.private_patterns is a local, git-ignored list of Andrea's real phone, birth date and e-mail fragments; never copy its content into any tracked file.
Release with the APK: cp android/out/cahier.apk android/out/cahier-YYYY.MM.DD.apk, then
gh release create vYYYY.MM.DD android/out/cahier-YYYY.MM.DD.apk --repo yepmdg/cahier-de-francais --title "Cahier YYYY.MM.DD" --notes "..."
(if a release for today exists, use `gh release upload vYYYY.MM.DD <apk> --clobber`).

## Teacher chat screenshots (~/Desktop/Screenshots)
During the Zoom lessons the teacher (Paola Scuotto) writes words and corrections in the in-call chat and Andrea takes a screenshot.
The folder holds thousands of unrelated screenshots, so never open them one by one:
- OCR: `src/ocr <image>...` (compiled from src/ocr.swift; if missing, `swiftc -O src/ocr.swift -o src/ocr`). Prints `=== path` then the text.
- Candidates: files named `Screenshot YYYY-MM-DD at HH.MM.SS.png` newer than state.json "screenshots"."checked_until" whose OCR text contains
  "Scuotto", "Paola" or "In-call messages". Then Read (look at) each candidate to confirm it is the lesson chat and to read the text correctly.
- Several screenshots of the same chat overlap: take each teacher message once.
- What to add: each word or phrase she wrote becomes a card (English prompt, correct French, note "Teacher chat DD.MM.YY"); when she
  corrects Andrea (two versions, or "il y a / il y aura", "une coupeure / une coupure"), put the wrong version in field 5. Grammar notes
  (e.g. COD me, te, le, la) go to grammar, small words (par, soit ... soit, au fur et à mesure) to prep / adv / conj. Skip names, links and
  YouTube channel tips. Never copy the image into the repo.
- Record each processed file in "screenshots"."used" (file name: "added N cards" or "duplicate" or "not French"), then set "checked_until"
  to the newest screenshot timestamp checked.

## Small words group (small / pron / common)
Group "Small words" in the app = categories small, pron, common plus flink. Cards in cards.txt, fill-ins in exercises.txt with the same set names.
- small: prepositions, adverbs, conjunctions and verbs with a fixed preposition (penser à, avoir besoin de, s'occuper de, entrer dans).
- pron: object pronouns: COD le / la / les, COI lui / leur, y, en, stressed moi / toi / eux, double-pronoun order, position, past participle agreement.
- common: everyday words and phrases (n'importe quel, personne, aucun, chaque, environ, de toute façon, volontiers, tant pis).
Andrea's mistakes and teacher-chat notes on any of these go here too (field 5 = what he wrote), each with at least one fill-in.
Never write a whole table as a comma list in field 3: build.py splits comma lists into one card per item. Write a table as a sentence ending with a period.
