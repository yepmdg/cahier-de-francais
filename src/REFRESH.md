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
