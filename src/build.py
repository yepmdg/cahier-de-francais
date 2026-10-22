import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
out_html, out_tsv = sys.argv[1], sys.argv[2]

CATS = [
    {"id": "open", "name": "Opening a letter", "desc": "How to start a formal letter, an e-mail or a message to friends."},
    {"id": "formal", "name": "Formal letter body", "desc": "Ready-made sentences for replies, requests and the FIDE e-mail tasks."},
    {"id": "close", "name": "Closing a letter", "desc": "Salutations and sign-offs, from very formal to friends."},
    {"id": "invite", "name": "Invitations and replies", "desc": "Inviting, accepting, refusing and asking questions about a party."},
    {"id": "polite", "name": "Politeness (spoken)", "desc": "Greetings, thanks, apologies, congratulations and wishes."},
    {"id": "spell", "name": "Words I misspell", "desc": "Words taken from your exercises, with the accent or spelling you missed."},
    {"id": "grammar", "name": "Grammar traps", "desc": "Rules behind the mistakes that came up most often."},
    {"id": "verbs", "name": "Verbs", "desc": "Present tense of the verbs from lessons 1 and 3, plus polite forms."},
    {"id": "numbers", "name": "Numbers", "desc": "Swiss and French numbers, phone numbers, dates and times."},
    {"id": "image", "name": "Describing a picture", "desc": "FIDE speaking task 1: structures and vocabulary."},
    {"id": "phone", "name": "Phone call", "desc": "FIDE speaking task 2: calling to cancel or move an appointment."},
    {"id": "talk", "name": "Discussion", "desc": "FIDE speaking task 3: habits, preferences, past experiences and how to do things."},
    {"id": "work", "name": "Work and courses", "desc": "FIDE A2-B1 reading: unemployment (ORP), job search and French course ads."},
    {"id": "speak", "name": "Speaking starters", "desc": "Ready-made openings for the FIDE speaking tasks: opinions, habits, agreeing, asking to repeat."},
    {"id": "oral", "name": "Oral exam words", "desc": "Vocabulary from 32 FIDE oral exam situations (official samples and practice situations)."},
    {"id": "fhome", "name": "Housing", "desc": "FIDE situations: renting a flat, the régie, problems in the building."},
    {"id": "fhealth", "name": "Health", "desc": "FIDE situations: doctor, pharmacy, insurance, emergencies."},
    {"id": "fadmin", "name": "Admin and post", "desc": "FIDE situations: commune, permits, forms, deadlines, post office, bills."},
    {"id": "ftrans", "name": "Transport", "desc": "FIDE situations: train, bus, tickets, delays."},
    {"id": "fschool", "name": "School and kids", "desc": "FIDE situations: crèche, school, teachers, absences."},
    {"id": "flink", "name": "Linking words", "desc": "Connectors that make FIDE letters and e-mails read better."},
    {"id": "fswiss", "name": "Swiss French", "desc": "Words used in Suisse romande that the FIDE texts take for granted."},
    {"id": "tenses", "name": "Verb tenses", "desc": "Conjugation drills: présent, imparfait, passé composé, conditionnel."},
    {"id": "shop", "name": "Shopping", "desc": "At the market, the shop and the bank."},
]

LETTERS = [
    {"title": "Formal reply: I can't come to the appointment",
     "ctx": "Lesson 5, task 1b. You reply to a lady who offered you an appointment.",
     "parts": [
         ["Opening", "Bonjour Madame,"],
         ["Thanks", "J'ai bien reçu votre e-mail et je vous en remercie."],
         ["Reason", "Au sujet de votre demande de rendez-vous, malheureusement, je ne peux pas venir parce que j'ai des problèmes de santé."],
         ["Request", "Pourriez-vous me proposer une nouvelle date et une nouvelle heure, s'il vous plaît ?"],
         ["Availability", "Je reste à votre disposition pour toute information complémentaire."],
         ["Closing", "Cordiales salutations,"],
         ["Signature", "Andrea Madrigali"],
     ]},
    {"title": "Formal e-mail: moving a booking",
     "ctx": "FIDE task 6 / 8. Restaurant Ming confirmed your family party, you need to change the date.",
     "parts": [
         ["Opening", "Bonjour Madame Chen,"],
         ["Thanks", "Je vous remercie pour votre e-mail et pour la confirmation de notre réservation."],
         ["Reason", "Malheureusement, je dois déplacer notre fête de famille, car quelques personnes sont malades et elles ne pourront pas venir le samedi 21 août."],
         ["Request", "Avez-vous de la disponibilité le samedi 28 août ou le samedi 4 septembre, également à midi ?"],
         ["Contact", "Vous pouvez me joindre au 079 123 45 67 ou par e-mail à cette adresse."],
         ["Closing", "Dans l'attente de votre réponse, je vous adresse mes meilleures salutations."],
         ["Signature", "Andrea Madrigali"],
     ]},
    {"title": "Formal letter: asking for a work certificate",
     "ctx": "FIDE task 10, as corrected by your teacher on Classroom (22.10.26). A paper letter: recipient, subject, date, opening, body, closing, signature.",
     "parts": [
         ["Recipient", "IDEA SA\nService du personnel\nMme Annette Blaser\nRoute de Soleure 56\n2500 Bienne"],
         ["Subject", "Objet : Demande de certificat de travail"],
         ["Date", "Genève, le 15 octobre 2026"],
         ["Opening", "Madame Blaser,"],
         ["Reason", "Je vous écris car je n'ai pas encore reçu de certificat de travail de votre part."],
         ["Who I am", "Je m'appelle Andrea Madrigali, né en 1994, et mon numéro AVS est le 756.1234.5678.90."],
         ["When and what", "J'ai travaillé au sein de votre entreprise du 10 août 2022 au 1er septembre 2026 en tant que chef de programme."],
         ["Why it's urgent", "J'ai urgemment besoin de mon certificat de travail car je suis actuellement en train d'effectuer des démarches auprès de l'Office régional de placement (ORP) et je dois leur transmettre mon dossier de candidature complet le plus rapidement possible."],
         ["Closing", "Je vous remercie par avance de votre aide et vous prie d'agréer, Madame Blaser, mes salutations distinguées."],
         ["Signature", "Andrea Madrigali"],
     ]},
    {"title": "Informal reply: yes to a party",
     "ctx": "Lesson 3, task 1. Thomas invites you to a board game evening.",
     "parts": [
         ["Opening", "Salut Thomas,"],
         ["Thanks", "Merci pour ton invitation ! Je vais bien et je suis très content de venir à ta soirée jeux de société. Je confirme ma participation."],
         ["What I bring", "On va apporter une bonne bouteille de vin rouge et une quiche aux épinards faite maison."],
         ["Questions", "Sais-tu s'il y a des personnes végétariennes ou avec des restrictions alimentaires ?\nSamedi, ma copine sera aussi en ville : est-ce que ça pose un problème si elle vient avec moi ? Je pense que ça lui ferait plaisir de rencontrer tout le monde."],
         ["Ask to reply", "Dis-moi !"],
         ["Closing", "À samedi,"],
         ["Signature", "Andrea"],
     ]},
    {"title": "Informal reply: no, I can't come",
     "ctx": "Same invitation, but you have to say no politely.",
     "parts": [
         ["Opening", "Salut Thomas,"],
         ["Thanks", "Merci beaucoup pour ton invitation, c'est très gentil !"],
         ["Refusal + reason", "Malheureusement, je ne peux pas venir samedi, parce que je pars en voyage avec ma copine ce week-end-là."],
         ["Regret", "C'est vraiment dommage, j'adore les jeux de société."],
         ["Proposal", "On peut se voir la semaine prochaine pour boire un verre ?"],
         ["Wish", "Je vous souhaite une très bonne soirée !"],
         ["Closing", "Bises,"],
         ["Signature", "Andrea"],
     ]},
    {"title": "Phone script: moving an appointment",
     "ctx": "FIDE speaking task 2. You call the doctor's practice because you can't come.",
     "parts": [
         ["Greeting", "Bonjour, c'est Andrea Madrigali à l'appareil. Est-ce bien le cabinet médical ?"],
         ["Why I call", "Je vous appelle au sujet de mon rendez-vous de demain à 10 heures."],
         ["The problem", "Malheureusement, j'ai eu un imprévu au travail et je ne vais pas pouvoir venir. Je suis vraiment désolé."],
         ["Request", "Est-ce qu'il serait possible de reporter le rendez-vous ? Avez-vous une autre disponibilité cette semaine ou la semaine prochaine ?"],
         ["New slot", "Est-ce que jeudi à 14 heures vous conviendrait ? Sinon, je suis disponible à partir de vendredi."],
         ["Confirm", "C'est parfait pour moi, c'est noté."],
         ["Thanks, goodbye", "Merci beaucoup pour votre compréhension. Encore toutes mes excuses pour ce désagrément. Bonne journée !"],
     ]},
    {"title": "Informal e-mail: advising a friend",
     "ctx": "FIDE task 12 (folder 7). Clara wants a French course before going to a Haute École. At least 50 words.",
     "parts": [
         ["Opening", "Salut Clara,"],
         ["Why I write", "Je t'écris parce que tu m'as demandé un conseil pour ton cours de français."],
         ["What matters", "À mon avis, dans un cours de français, c'est important de pratiquer l'oral et l'écrit, d'avoir un bon enseignant et de travailler en petits groupes."],
         ["My advice", "Je te conseille le cours « Français pour les études ». Tu vas apprendre à rédiger des textes, à résumer et à améliorer tes textes toute seule. Ce cours me semble parfait pour la Haute École."],
         ["Practical info", "Il dure 9 fois 1h30, plus 5 heures de travail à la maison, et il coûte 720 francs."],
         ["Wish", "Bonne chance pour ton inscription !"],
         ["Closing", "Bises,"],
         ["Signature", "Andrea"],
     ]},
]

exec(open(os.path.join(HERE, "letters_keys.py"), encoding="utf-8").read())
for L in LETTERS:
    L["parts"] = [[lab, mark_keys(txt)] for lab, txt in L["parts"]]

cards = []
for line in open(os.path.join(HERE, "cards.txt"), encoding="utf-8"):
    line = line.rstrip("\n")
    if not line or line.startswith("#"):
        continue
    c, f, b, n, w = line.split("|")
    cards.append({"c": c, "f": f, "b": b, "n": n, "w": w})

exec(open(os.path.join(HERE, "oral_parse.py"), encoding="utf-8").read().split('if __name__')[0])
ORAL = parse_oral(os.path.join(HERE, "oral_research.md"))
have = {c["b"].lower() for c in cards}
for st in ORAL["situations"]:
    for fr, en in st["vocab"]:
        if fr.lower() in have or "|" in fr + en:
            continue
        have.add(fr.lower())
        cards.append({"c": "oral", "f": en, "b": fr, "n": "Oral situation: " + st["title"], "w": ""})
ids = {k["id"] for k in CATS}
assert all(c["c"] in ids for c in cards), [c for c in cards if c["c"] not in ids]
SETMAP = {"accents": "spell", "verbs": "verbs", "formal": "formal", "invite": "invite",
          "phone": "phone", "grammar": "grammar", "numbers": "numbers"}
ex = []
for line in open(os.path.join(HERE, "exercises.txt"), encoding="utf-8"):
    line = line.rstrip("\n")
    if not line or line.startswith("#"):
        continue
    st, t, a, hnt = line.split("|")
    assert t.count("___") == 1, t
    ex.append({"k": "cloze", "s": SETMAP[st], "c": -1, "t": t, "a": a.split(";"), "h": hnt})
handmade = len(ex)

# ---- generated exercises: several per flashcard ----
import re, random, zlib, unicodedata
from collections import Counter
WORD = re.compile(r"[A-Za-zÀ-ÖØ-öø-ÿœŒ]+(?:-[A-Za-zÀ-ÖØ-öø-ÿœŒ]+)*")
ACC = re.compile(r"[àâäçéèêëîïôöùûüÿœæÀÂÄÇÉÈÊËÎÏÔÖÙÛÜŸŒÆ]")
STOP = set("""le la les l de d du des un une et ou en au aux je j tu il elle on nous vous ils elles me m te t se s
ce c cet cette ces qu que qui ne n pas y a est sont mon ma mes ton ta tes son sa ses notre votre vos leur leurs
pour par sur dans avec chez si plus très bien oui non""".split())
KEEP_SHORT = {"à", "où", "là", "ça"}
ENGLISH = set("the every this friends strangers shops work family children with and of for only unsure use".split())

def bare(s):
    return unicodedata.normalize("NFD", s).encode("ascii", "ignore").decode().lower()

SWAPS = [("é", "è"), ("è", "é"), ("ê", "é"), ("é", "e"), ("è", "e"), ("ê", "e"), ("à", "a"), ("â", "a"),
         ("ç", "c"), ("î", "i"), ("ô", "o"), ("û", "u"), ("ù", "u"), ("ë", "e"), ("œ", "oe")]
def variants(w):
    out = []
    for a, b in SWAPS:
        if a in w:
            v = w.replace(a, b, 1)
            if v != w and v not in out:
                out.append(v)
    nb = bare(w) if w.islower() else None
    if nb and nb != w and nb not in out:
        out.insert(0, nb)
    return out

def candidates(card):
    alts = [a.strip() for a in card["b"].split(" / ") if a.strip()]
    wrong = {bare(m.group()) for m in WORD.finditer(card["w"])}
    wrong_exact = {m.group().lower() for m in WORD.finditer(card["w"])}
    cands = []
    for ai, alt in enumerate(alts):
        for m in WORD.finditer(alt):
            w = m.group(); lw = w.lower()
            if w.isupper() and len(w) > 1:  # ORP, AVS, CV
                continue
            if lw in STOP and lw not in KEEP_SHORT:
                continue
            if len(w) < 3 and lw not in KEEP_SHORT:
                continue
            sc = min(len(w), 9) / 2
            if ACC.search(w): sc += 4
            if card["w"]:
                if lw not in wrong_exact: sc += 5   # you wrote it differently
                if bare(w) in wrong and lw not in wrong_exact: sc += 2  # same word, wrong accents
            cands.append((sc, ai, m.start(), m.end(), w))
    cands.sort(key=lambda x: -x[0])
    return alts, cands

def gen(ci, card):
    out = []
    rnd = random.Random(zlib.crc32((card["c"] + card["f"]).encode()))
    f, b = card["f"], card["b"]
    toks_en = {t.lower() for t in WORD.findall(b)}
    if len(toks_en & ENGLISH) >= 2:
        return out
    base = {"s": card["c"], "c": ci}
    # verb tables: one blank per person
    if ", nous " in b and "(" in f:
        inf = f.split(" (")[0]
        for part in b.split(", "):
            part = part.strip()
            if "'" in part and part.index("'") <= 2:
                pro, form = part[: part.index("'") + 1], part[part.index("'") + 1:]
            elif " " in part:
                pro, form = part.split(" ", 1)
                pro += " "
            else:
                continue
            out.append(dict(base, k="cloze", t=f"{inf} : {pro}___", a=[form], h="present tense"))
        return out
    # number lists: one blank per number
    nums = [x.strip() for x in re.sub(r"\(.*?\)", "", f).split(",")]
    words = [x.strip() for x in b.split(",")]
    if card["c"] == "numbers" and len(nums) == len(words) > 1 and all(re.fullmatch(r"\d+", n) for n in nums):
        note = re.search(r"\((.*?)\)", f)
        for n, w in zip(nums, words):
            out.append(dict(base, k="cloze", t=f"{n} = ___", a=[w], h="in letters" + (f", {note.group(1)}" if note else "")))
        return out
    alts, cands = candidates(card)
    used = set()
    clozes = 0
    for sc, ai, s0, s1, w in cands:
        if clozes >= 3 or (clozes >= 2 and sc < 6):
            break
        if w.lower() in used:
            continue
        used.add(w.lower())
        alt = alts[ai]
        rest = alt[:s0] + alt[s1:]
        if not WORD.search(rest):
            continue
        out.append(dict(base, k="cloze", t=alt[:s0] + "___" + alt[s1:], a=[w], h=f))
        clozes += 1
    # spelling choice on the best accented word
    for sc, ai, s0, s1, w in cands:
        if not ACC.search(w):
            continue
        opts = variants(w)
        for m in WORD.finditer(card["w"]):
            ww = m.group()
            if bare(ww) == bare(w) and ww != w and ww not in opts:
                opts.insert(0, ww)
        opts = [o for o in opts if o != w][:2]
        if not opts:
            continue
        opts.append(w)
        rnd.shuffle(opts)
        alt = alts[ai]
        out.append(dict(base, k="choice", t=alt[:s0] + "___" + alt[s1:], a=[w], o=opts, h=f))
        break
    # write the whole thing for short cards
    ok = lambda a: len(WORD.findall(a)) <= 6 and len(a) <= 48 and "..." not in a
    fparts = [x.strip() for x in f.split(" / ")]
    if len(fparts) > 1:
        if len(fparts) == len(alts):
            for fp, a in zip(fparts, alts):
                if ok(a):
                    out.append(dict(base, k="write", t=fp, a=[a], h="Write it in French"))
    else:
        short = [a for a in alts if ok(a)]
        if short and len(f) <= 80:
            out.append(dict(base, k="write", t=f, a=short, h="Write it in French"))
    return out

for ci, card in enumerate(cards):
    ex.extend(gen(ci, card))
assert all(e["t"].count("___") == 1 for e in ex if e["k"] != "write"), [e for e in ex if e["k"] != "write" and e["t"].count("___") != 1][:3]
# ---- verb tenses ----
exec(open(os.path.join(HERE, "verbs_gen.py"), encoding="utf-8").read())
VERBS = load(HERE)
import subprocess
FR = os.path.expanduser("~/Desktop/fr")
corpus = []
for root, _, files in os.walk(FR):
    for fn in files:
        fp = os.path.join(root, fn)
        if fn.startswith("~$"):
            continue
        try:
            if fn.endswith(".docx"):
                corpus.append(subprocess.run(["textutil", "-convert", "txt", "-stdout", fp], capture_output=True, text=True, timeout=60).stdout)
            elif fn.endswith(".pdf"):
                import pypdf
                corpus.append("\n".join((pg.extract_text() or "") for pg in pypdf.PdfReader(fp).pages))
        except Exception as err:
            print("skip", fn, err)
text = unicodedata.normalize("NFC", "\n".join(corpus)).lower().replace("\u2019", "'")
words = Counter(re.findall(r"[a-zàâäçéèêëîïôöùûüÿœ]+", text))
for v in VERBS:
    v["n"] = sum(words[f.lower()] for f in forms_of(v) if " " not in f)
VERBS.sort(key=lambda v: -v["n"])
TN = {t["id"]: t["name"] for t in TENSES}
for v in VERBS:
    for tid in ("pres", "imp", "pc", "cond"):
        for k, forms in enumerate(v["t"][tid]):
            ex.append({"k": "cloze", "s": "tenses", "c": -1, "v": v["v"], "tn": tid,
                       "t": pron(k, forms[0]).replace("il ", "il / elle ").replace("ils ", "ils / elles ") + "___",
                       "a": forms, "h": f"{v['v']} · {TN[tid]}"})
for line in open(os.path.join(HERE, "verbs_ctx.txt"), encoding="utf-8"):
    line = line.strip()
    if not line or line.startswith("#"):
        continue
    tid, verb, t, a = line.split("|")
    assert t.count("___") == 1 and verb in {v["v"] for v in VERBS}, line
    ex.append({"k": "cloze", "s": "tenses", "c": -1, "v": verb, "tn": tid, "t": t, "a": a.split(";"), "h": f"{verb} · {TN[tid]}"})
print("verbs by frequency:", [(v["v"], v["n"]) for v in VERBS])

seen = set()
for e in ex:
    key = e["k"] + "|" + e["t"] + "|" + e["a"][0] + "|" + (cards[e["c"]]["f"] if e["c"] >= 0 else "")
    i = format(zlib.crc32(key.encode()), "08x")
    while i in seen:
        i = format(zlib.crc32((key + i).encode()), "08x")
    seen.add(i); e["id"] = i
blob = json.dumps([CATS, cards, LETTERS, ex, VERBS, ORAL, BANK], ensure_ascii=False)
assert "—" not in blob, "em dash found"

tpl = open(os.path.join(HERE, "template.html"), encoding="utf-8").read()
html = (tpl.replace("/*CATS*/", json.dumps(CATS, ensure_ascii=False))
           .replace("/*CARDS*/", json.dumps(cards, ensure_ascii=False))
           .replace("/*LETTERS*/", json.dumps(LETTERS, ensure_ascii=False))
           .replace("/*EX*/", json.dumps(ex, ensure_ascii=False))
           .replace("/*VERBS*/", json.dumps(VERBS, ensure_ascii=False))
           .replace("/*TENSES*/", json.dumps(TENSES, ensure_ascii=False))
           .replace("/*ORAL*/", json.dumps(ORAL, ensure_ascii=False))
           .replace("/*BANK*/", json.dumps(BANK, ensure_ascii=False)))
open(out_html, "w", encoding="utf-8").write(html)

name = {k["id"]: k["name"] for k in CATS}
with open(out_tsv, "w", encoding="utf-8") as fh:
    for c in cards:
        back = c["b"] + (" (" + c["n"] + ")" if c["n"] else "") + (" | You wrote: " + c["w"] if c["w"] else "")
        fh.write("\t".join([c["f"], back, name[c["c"]]]) + "\n")

print(len(ex), "exercises (", handmade, "handmade );", len(cards), "cards;", sum(1 for c in cards if c["w"]), "with your mistakes")
print(Counter(c["c"] for c in cards))

print(Counter(e["k"] for e in ex))
per = Counter(e["c"] for e in ex if e["c"] >= 0)
print("cards with 0 exercises:", [cards[i]["f"] for i in range(len(cards)) if per[i] == 0])
print("min/avg per card:", min(per.get(i,0) for i in range(len(cards))), round(sum(per.values())/len(cards),1))
