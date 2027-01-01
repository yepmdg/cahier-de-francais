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
    {"id": "listen", "name": "Listening (Comprendre)", "desc": "FIDE Comprendre: the question words and answers from the official listening samples."},
    {"id": "speak", "name": "Speaking starters", "desc": "Ready-made openings for the FIDE speaking tasks: opinions, habits, agreeing, asking to repeat."},
    {"id": "oral", "name": "Oral exam words", "desc": "Vocabulary from 32 FIDE oral exam situations (official samples and practice situations)."},
    {"id": "fhome", "name": "Housing", "desc": "FIDE situations: renting a flat, the régie, problems in the building."},
    {"id": "fhealth", "name": "Health", "desc": "FIDE situations: doctor, pharmacy, insurance, emergencies."},
    {"id": "fadmin", "name": "Admin and post", "desc": "FIDE situations: commune, permits, forms, deadlines, post office, bills."},
    {"id": "ftrans", "name": "Transport", "desc": "FIDE situations: train, bus, tickets, delays."},
    {"id": "fschool", "name": "School and kids", "desc": "FIDE situations: crèche, school, teachers, absences."},
    {"id": "flink", "name": "Linking words", "desc": "Connectors that make FIDE letters and e-mails read better."},
    {"id": "fswiss", "name": "Swiss French", "desc": "Words used in Suisse romande that the FIDE texts take for granted."},
    {"id": "poss", "name": "Possessives", "desc": "mon, ton, son, notre, votre, leur: who owns it, and what agrees with what."},
    {"id": "tenses", "name": "Verb tenses", "desc": "Conjugation drills: présent, imparfait, passé composé, conditionnel."},
    {"id": "shop", "name": "Shopping", "desc": "At the market, the shop and the bank."},
    {"id": "small", "name": "Small words", "desc": "Prepositions, adverbs, conjunctions and verbs with a fixed preposition (penser à, avoir besoin de): the small words Italian speakers swap most."},
    {"id": "pron", "name": "Object pronouns", "desc": "COD le / la / les, COI lui / leur, y, en, moi / toi: which one, and where it goes in the sentence."},
    {"id": "common", "name": "Everyday words", "desc": "Common words and phrases: n'importe quel, personne, aucun, chaque, environ, de toute façon, volontiers."},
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
     "ctx": "FIDE task 6 / 8. Restaurant Ming confirmed your family party, you need to change the date. Version from your sheet, rewritten on 14.12.26.",
     "parts": [
         ["Opening", "Bonjour Madame Chen,"],
         ["Thanks", "Je vous remercie pour votre e-mail et pour la confirmation de notre réservation."],
         ["Reason", "Malheureusement, je dois déplacer notre fête de famille, car mon frère, qui habite à l'étranger, a un problème de vol et ne pourra pas être présent le samedi 21 août."],
         ["Request", "Avez-vous de la disponibilité pour les samedis suivants, le 28 août ou le 4 septembre, également à 12h00 ?"],
         ["Contact", "Vous pouvez me contacter directement par téléphone au 079 123 45 67 ou par e-mail à cette adresse."],
         ["Closing", "Dans l'attente de votre réponse, je vous adresse mes cordiales salutations."],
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
     "ctx": "FIDE task 12 (folder 7): your own e-mail to Clara with the corrections from 27.10.26. Keep tu from start to end: ton, ta, tes.",
     "parts": [
         ["Opening", "Chère Clara,"],
         ["Congratulations", "Je suis très heureux d'avoir reçu ton courriel et je veux te faire mes plus grandes félicitations pour ta confirmation d'acceptation dans la Haute École !"],
         ["Why I write", "Je t'écris pour te donner quelques conseils sur le choix d'un cours de français."],
         ["What matters", "À propos des questions que tu as concernant le choix d'un cours : à mon avis, il est important de pouvoir travailler à son rythme et de choisir un cours adapté à son niveau."],
         ["My advice", "Pour ta situation, il me semble adapté de choisir un cours privé. Je te conseille de prendre des cours particuliers, car tu peux définir tes objectifs et avancer à ton rythme. Ton enseignant adapte son cours à ta demande."],
         ["Wish", "J'espère que mes conseils t'aideront. Encore toutes mes félicitations et bonne chance pour ta prochaine expérience !"],
         ["Closing", "À bientôt,"],
         ["Signature", "Andrea"],
     ]},
    {"title": "Teacher's model: I can't be home for the works (formal)",
     "ctx": "FIDE A2-B1 writing task from 05.11.26: the teacher's corrigé, formal version. The régie changes the water meters on 18 November.",
     "parts": [
         ["Subject", "Objet : Demande de report d'intervention - Changement des compteurs d'eau (5e étage)"],
         ["Opening", "Madame, Monsieur,"],
         ["Reason", "Je vous contacte concernant la modernisation des compteurs d'eau prévue dans notre immeuble le mercredi 18 novembre 2026."],
         ["Situation", "Je réside au 5e étage, mon logement est concerné par la plage horaire de l'après-midi. Malheureusement, en raison de contraintes professionnelles impératives, il me sera totalement impossible d'être présent à mon domicile ce jour-là. De plus, je n'ai aucun voisin disponible dans l'immeuble pour me rendre service, je ne peux donc pas confier mes clés."],
         ["Request", "Afin de pouvoir réaliser ces travaux, je sollicite donc la possibilité de convenir d'un nouveau rendez-vous avec le technicien. Je serais disponible le jeudi 19 novembre à partir de 14 h ou le vendredi 20 novembre durant toute la matinée."],
         ["Thanks", "Je vous remercie par avance pour votre compréhension et reste à votre disposition pour toute précision complémentaire."],
         ["Closing", "Veuillez agréer, Madame, Monsieur, l'expression de mes salutations distinguées."],
         ["Signature", "Andrea Madrigali"],
     ]},
    {"title": "Teacher's model: I can't be home for the works (simple)",
     "ctx": "Same task, the teacher's short A2 version. Short sentences are fine for the FIDE: date, floor, why, a new date, thanks.",
     "parts": [
         ["Subject", "Objet : Changement des compteurs d'eau - Appartement au 5e étage"],
         ["Opening", "Bonjour,"],
         ["Reason", "Je vous écris pour les travaux d'eau du mercredi 18 novembre 2026."],
         ["Situation", "J'habite au 5e étage. Je ne peux pas être à la maison ce jour-là. Je dois travailler toute la journée et je n'ai pas de voisin pour donner mes clés."],
         ["Request", "Est-ce qu'il est possible de fixer un autre rendez-vous ? Je suis libre le jeudi 19 novembre le matin ou le vendredi 20 novembre toute la journée."],
         ["Thanks", "Merci beaucoup pour votre compréhension."],
         ["Closing", "Cordialement,"],
         ["Signature", "Andrea Madrigali"],
     ]},
    {"title": "Your régie e-mail, corrected",
     "ctx": "Your own draft as saved on 05.11.26 (folder 9) with the mistakes fixed. Still missing for the FIDE task: the date (18 novembre) and why no neighbour can take the keys. Compare with the teacher's models above.",
     "parts": [
         ["Opening", "Madame, Monsieur,"],
         ["Thanks", "J'ai bien reçu votre avis et je vous remercie de l'information."],
         ["Situation", "À propos du passage des techniciens : malheureusement, je ne serai pas disponible. Toute la journée, je dois travailler au bureau."],
         ["Request", "Pourriez-vous me proposer un autre rendez-vous, s'il vous plaît ? Je serai disponible aux horaires que vous avez proposés dans votre avis, le jeudi ou le vendredi suivant."],
         ["Closing", "Dans l'attente d'un retour de votre part, je vous adresse mes meilleures salutations."],
         ["Signature", "Andrea Madrigali"],
     ]},
    {"title": "Teacher's model: power cut, I work from home (formal)",
     "ctx": "FIDE A2-B1 writing task of 09.11.26: the teacher's corrigé, B1 version. Electricity cut on Tuesday 24 November, 8 h to 12 h, Secteur Nord.",
     "parts": [
         ["Subject", "Objet : Demande de solution alternative - Coupure d'électricité du 24 novembre (Rue de la Gare)"],
         ["Opening", "Madame, Monsieur,"],
         ["Reason", "Je vous contacte concernant l'interruption du réseau électrique prévue le mardi 24 novembre 2026."],
         ["Situation", "Résidant au 15, Rue de la Gare, mon logement se situe dans le Secteur Nord, concerné par la coupure de la matinée (8 h 00 - 12 h 00). Exerçant mon activité en télétravail ce jour-là, l'électricité m'est absolument indispensable. En effet, je dois participer à plusieurs réunions en ligne et la batterie de mon ordinateur portable ne fonctionne plus, ce qui m'oblige à le maintenir constamment branché."],
         ["Request", "Par conséquent, je me permets de vous contacter pour savoir s'il serait possible de mettre à disposition un espace de travail temporaire alimenté en électricité, ou si vous avez une autre alternative à me proposer."],
         ["Closing", "En vous remerciant par avance pour votre compréhension, je vous prie d'agréer, Madame, Monsieur, mes salutations distinguées."],
         ["Signature", "Andrea Madrigali\n079 123 45 67"],
     ]},
    {"title": "Teacher's model: power cut, I work from home (simple)",
     "ctx": "Same task, the teacher's short A2 version: the date, your address, why you need electricity, one clear question, thanks.",
     "parts": [
         ["Subject", "Objet : Coupure d'électricité du 24 novembre - Rue de la Gare"],
         ["Opening", "Bonjour,"],
         ["Reason", "Je vous écris à propos de la coupure d'électricité du mardi 24 novembre 2026."],
         ["Situation", "J'habite au 15, Rue de la Gare. Ce matin-là, entre 8 h 00 et 12 h 00, je dois travailler à la maison sur mon ordinateur. Malheureusement, la batterie de mon ordinateur est cassée et il doit rester branché. Je ne peux pas travailler sans électricité."],
         ["Request", "Est-ce qu'il existe une solution ? Est-ce qu'il y a un local ou un bureau avec de l'électricité près de chez moi ?"],
         ["Thanks", "Merci beaucoup pour votre aide."],
         ["Closing", "Cordialement,"],
         ["Signature", "Andrea Madrigali\n079 123 45 67"],
     ]},
    {"title": "Your power-cut e-mail, corrected",
     "ctx": "Your own draft as saved on 09.11.26 (folder 10) with the mistakes fixed. The notice is an avis, not an e-mail you received, and 'laptop' is un ordinateur portable. Compare with the teacher's models above.",
     "parts": [
         ["Opening", "Madame, Monsieur,"],
         ["Thanks", "J'ai bien lu votre avis et je vous remercie de l'information."],
         ["Situation", "J'habite au 1, rue de la Gare (Secteur Nord) et la coupure d'électricité est prévue le mardi 24 novembre de 8 h à 12 h pour mon bâtiment. Malheureusement, ce jour-là, je dois impérativement travailler à domicile et j'ai besoin d'une connexion Internet pour le télétravail et d'électricité pour mon ordinateur."],
         ["Request", "Pourriez-vous me proposer une autre solution pour alimenter mon ordinateur portable ? Ou savez-vous s'il existe un espace de coworking où je pourrais travailler ?"],
         ["Closing", "Dans l'attente de votre réponse, je vous prie d'agréer, Madame, Monsieur, mes salutations distinguées."],
         ["Signature", "Andrea Madrigali"],
     ]},
    {"title": "Teacher's model: advising a friend",
     "ctx": "FIDE task 12, the teacher's corrected version (folder 9). Compare it with your own e-mail above.",
     "parts": [
         ["Opening", "Salut Clara,\nJ'espère que tu vas bien !"],
         ["Why I write", "Je t'écris suite à ton message pour te conseiller un cours de français adapté à ton projet d'entrer en Haute École."],
         ["What matters", "Selon moi, ce qui est le plus important dans un cours, c'est d'avoir un rythme personnalisé et un suivi sur mesure pour bien travailler les points faibles."],
         ["My advice", "C'est pourquoi je te conseille de choisir le « Cours privé de français ». C'est une formule idéale : le professeur est complètement dédié à toi, ce qui te permettra de fixer tes propres objectifs et d'avancer à ton rythme."],
         ["Ask to reply", "Dis-moi ce que tu en penses !"],
         ["Closing", "À très vite,"],
         ["Signature", "Paola"],
     ]},
    {"title": "Teacher's model: complaint after a trip (simple)",
     "ctx": "Teacher chat 08.12.26: a complaint after a stay in Bora Bora (bungalow booked, standard room given). Short A2 version.",
     "parts": [
         ["Subject", "Objet : Réclamation - Voyage à Bora Bora (réservation n° 204)"],
         ["Opening", "Madame, Monsieur,"],
         ["Reason", "Je vous écris après mon voyage en Polynésie française, du 10 au 20 août. J'avais réservé et payé un bungalow sur pilotis au Resort Tahiti."],
         ["Problem", "Malheureusement, à mon arrivée, il y avait un problème. L'hôtel m'a donné une chambre standard avec deux lits séparés et vue sur la piscine, pas sur la mer. J'ai parlé avec la réception, mais tous les bungalows étaient complets. J'étais très déçu(e)."],
         ["Request", "Je vous demande un remboursement de la différence de prix."],
         ["Closing", "Cordialement,"],
         ["Signature", "Andrea Madrigali"],
     ]},
    {"title": "Teacher's model: complaint after a trip (formal)",
     "ctx": "Teacher chat 08.12.26: the same complaint, B1 version. Note Or (however), Malgré + noun, and the participle clause Ce désagrément ayant gâché.",
     "parts": [
         ["Subject", "Objet : Réclamation suite à mon séjour au Resort Tahiti (dossier n° 204)"],
         ["Opening", "Madame, Monsieur,"],
         ["Reason", "De retour de mon séjour à Bora Bora (Polynésie française), du 10 au 20 août derniers, je me permets de vous écrire pour vous exprimer ma profonde déception."],
         ["Problem", "En effet, j'avais réservé par votre agence un bungalow sur pilotis avec accès direct à l'océan. Or, à mon arrivée au complexe hôtelier, on m'a installé dans une chambre ordinaire du bâtiment principal, équipée de deux lits simples et donnant sur le jardin. Malgré ma réclamation immédiate à la réception, il a été impossible de changer de logement avant la fin du séjour."],
         ["Request", "Ce désagrément ayant gâché une partie de mes vacances, je souhaite obtenir un dédommagement financier."],
         ["Closing", "Dans l'attente de votre réponse, je vous prie d'agréer, Madame, Monsieur, mes salutations distinguées."],
         ["Signature", "Andrea Madrigali"],
     ]},
    {"title": "Your hotel room e-mail, corrected",
     "ctx": "Your own draft of 08.12.26 (folder 11): wrong room category, smaller than on the website, no air conditioning, noisy neighbours. Mistakes fixed with the class corrections.",
     "parts": [
         ["Opening", "Madame, Monsieur,"],
         ["Situation", "Je suis client de votre resort et je séjourne actuellement dans la chambre 101, de type « Standard »."],
         ["Reason", "Je vous écris pour vous demander s'il est possible de changer de chambre."],
         ["Problem", "Ma réservation en ligne était pour une chambre de type « Premium », mais on m'a attribué une chambre de catégorie inférieure. De plus, cette chambre est plus petite que ce qui est indiqué sur votre site internet et il n'y a pas de climatisation. Ma compagne et moi sommes également dérangés par le bruit important des voisins de l'étage supérieur."],
         ["Request", "Merci d'examiner notre demande dans les meilleurs délais, afin de pouvoir profiter de notre séjour."],
         ["Closing", "Dans l'attente de votre réponse, je vous adresse mes meilleures salutations."],
         ["Signature", "Andrea Madrigali"],
     ]},
    {"title": "Your heating letter, corrected",
     "ctx": "Exam simulation of 21.12.26 (folder 12), Tâche 10: the heating has not worked for a week and nobody came. Your text with the mistakes fixed (example address).",
     "parts": [
         ["Place and date", "Genève, le 21 décembre 2026"],
         ["Subject", "Objet : Problème de chauffage"],
         ["Opening", "Madame, Monsieur,"],
         ["Reason", "Je vous écris au sujet du chauffage de mon appartement situé à la rue de la Paix 5, au 4e étage, appartement numéro 6."],
         ["Problem", "Le chauffage ne fonctionne plus depuis une semaine. J'ai contacté votre bureau il y a six jours, mais malheureusement personne n'est venu."],
         ["Request", "Je vous prie d'envoyer un technicien dans les prochains jours. Je suis disponible tous les matins entre 8h00 et 12h00."],
         ["Closing", "Je vous remercie de votre attention et je vous prie d'agréer, Madame, Monsieur, mes salutations distinguées."],
         ["Signature", "Andrea Madrigali"],
     ]},
    {"title": "Your e-mail to Léa, corrected",
     "ctx": "Exam simulation of 21.12.26 (folder 12), Tâche 12: your friend Léa looks for a flat in Switzerland. Your text with the mistakes fixed.",
     "parts": [
         ["Opening", "Chère Léa,"],
         ["Thanks", "Ça m'a fait tellement plaisir de recevoir ton message ! Je comprends tout à fait ta situation : chercher un appartement en Suisse, ce n'est pas facile."],
         ["Advice 1", "À mon avis, le plus important est d'avoir un dossier de candidature complet : n'oublie pas d'ajouter tes trois dernières fiches de salaire et une attestation de non-poursuite. Pense aussi à l'emplacement de l'appartement et au temps de trajet entre ton domicile et ton travail."],
         ["Advice 2", "En ce qui concerne un logement moins cher, essaie de regarder les annonces sur les réseaux sociaux ou sur des sites spécialisés. Tu peux aussi chercher un peu en dehors du centre-ville, où les loyers sont plus bas."],
         ["Wishes", "Je te souhaite bonne chance pour trouver ton nouvel appartement. Bon courage et tiens-moi au courant !"],
         ["Closing", "À bientôt,"],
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
SETMAP = {"poss": "poss", "accents": "spell", "verbs": "verbs", "formal": "formal", "invite": "invite",
          "phone": "phone", "grammar": "grammar", "numbers": "numbers", "listen": "listen",
          "small": "small", "pron": "pron", "common": "common"}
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
ENGLISH = set("the every this friends strangers shops work family children with and of for only unsure use but".split())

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
    if len(toks_en & ENGLISH) >= 1:
        return out
    base = {"s": card["c"], "c": ci}
    # verb tables: one blank per person
    if ", nous " in b and f.endswith("(present)"):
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
    prefix, units = split_units(f, b)
    single = len(units) == 1
    if card["c"] == "poss":
        # possessives: blank the possessive word, and offer its family as choices
        for en, alts, kind in units:
            hint = (prefix + ": " + en) if (prefix and en) else (en or f)
            alt = alts[0]
            m = next((m for m in WORD.finditer(alt) if m.group().lower() in POSS_FAMILY), None)
            if m and WORD.search(alt[:m.start()] + alt[m.end():]):
                w = m.group()
                out.append(dict(base, k="cloze", t=alt[:m.start()] + "___" + alt[m.end():], a=[w], h=hint))
                fam = [x for x in POSS_FAMILY[w.lower()] if x != w.lower()]
                opts = [x.capitalize() if w[0].isupper() else x for x in fam][:3] + [w]
                rnd.shuffle(opts)
                out.append(dict(base, k="choice", t=alt[:m.start()] + "___" + alt[m.end():], a=[w], o=opts, h=hint))
            if en and len(alt) <= 48 and "\n" not in alt:
                out.append(dict(base, k="write", t=hint, a=alts, h="Write it in French"))
        return out
    wcount = lambda x: len(WORD.findall(x))
    def can_write(en, alts):
        if not en or len(en) > 80:
            return False
        short = [a for a in alts if wcount(a) <= 6 and len(a) <= 48 and "..." not in a and "\n" not in a]
        if not short:
            return False
        return short
    choices = 0
    for ui, (en, alts, kind) in enumerate(units):
        hint = (prefix + ": " + en) if (prefix and en) else (en or f)
        sentence = bool(en and re.search(r"[.!?]\s*$", en))
        starts_func = sum(1 for alt in alts if (re.match(r"^(\w+)['\s]", alt) or [None, ""])[1].lower() in FUNC) if alts else 0
        rule_list = kind == "alts" and ((card["c"] == "grammar") or (len(alts) >= 3 and not sentence and starts_func * 2 >= len(alts)))
        if rule_list:
            # examples of one rule: blank the small grammar word the rule is about
            made = 0
            target = {w.lower() for w in WORD.findall(f)} & FUNC
            if "de" in target:
                target.add("d")
            for alt in alts[:5]:
                toks = list(WORD.finditer(alt))
                pick = [m for m in toks if m.group().lower() in target] or [m for m in toks if m.group().lower() in FUNC]
                for m in pick[:1]:
                    if True:
                        e_end = m.end() + (1 if alt[m.end():m.end() + 1] in ("'", "’") else 0)
                        out.append(dict(base, k="cloze", t=alt[:m.start()] + "___" + alt[e_end:], a=[alt[m.start():e_end]], h=hint))
                        made += 1
                        break
            if made:
                continue
        sub = {"b": " / ".join(alts), "w": card["w"]}
        a_list, cands = candidates(sub)
        used, clozes = set(), 0
        max_cl = 3 if single else 1
        for sc, ai, s0, s1, w in cands:
            if clozes >= max_cl or (clozes >= 2 and sc < 6):
                break
            if w.lower() in used:
                continue
            alt = a_list[ai]
            if not WORD.search(alt[:s0] + alt[s1:]):
                continue
            used.add(w.lower())
            out.append(dict(base, k="cloze", t=alt[:s0] + "___" + alt[s1:], a=[w], h=hint))
            clozes += 1
        if choices < (1 if single else 2):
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
                alt = a_list[ai]
                out.append(dict(base, k="choice", t=alt[:s0] + "___" + alt[s1:], a=[w], o=opts, h=hint))
                choices += 1
                break
        ok_alts = can_write(en, alts) if not (kind == "alts" and card["c"] == "grammar") else False
        if ok_alts:
            out.append(dict(base, k="write", t=hint, a=ok_alts, h="Write it in French"))
    return out[:9]

POSS_FAMILY = {}
for fam in (["mon", "ma", "mes"], ["ton", "ta", "tes"], ["son", "sa", "ses", "leur"], ["notre", "nos", "votre"],
            ["votre", "vos", "notre"], ["leur", "leurs", "son"], ["le mien", "la mienne"], ["le sien", "la sienne"]):
    for w in fam:
        if " " not in w:
            POSS_FAMILY.setdefault(w, fam)
for w in ("mien", "tien", "sien", "mienne", "tienne", "sienne"):
    POSS_FAMILY[w] = ["mien", "mienne", "tien", "tienne", "sien", "sienne"]
POSS_FAMILY["leurs"] = ["leur", "leurs", "ses"]
PAREN = re.compile(r"\s*\([^)]*\)")
FUNC = {"à", "au", "aux", "en", "du", "de", "d", "des", "la", "le", "les", "l", "ce", "cet", "cette", "ces", "un", "une", "me", "te"}

def expand_en(f2):
    """'Sit down (vous / tu)' -> ['Sit down (vous)', 'Sit down (tu)']; otherwise split on ' / '."""
    m = re.match(r"^(.*?)\(([^()]+ / [^()]+)\)(.*)$", f2)
    if m and " / " not in (m.group(1) + m.group(3)):
        return [f"{m.group(1)}({o.strip()}){m.group(3)}".strip() for o in m.group(2).split(" / ")]
    return [x.strip() for x in f2.split(" / ")]

def split_units(f, b):
    """Split a card into single items: [(english or None, [french alternatives], kind)].
    kind: 'one' single item, 'syn' synonyms for one meaning, 'alts' several French options for one prompt."""
    prefix, f2 = "", f
    m = re.match(r"^([^:/]{2,30}):\s+(.+)$", f)
    if m and " / " in m.group(2):
        prefix, f2 = m.group(1), m.group(2)
    # comma list first, when English and French have the same number of items ("nursery, childcare worker")
    b_clean = PAREN.sub("", b).strip()
    if ", " in b_clean and not re.search(r"[.?!;…]|,\s*$", b_clean):
        fr_items = [x.strip() for x in b_clean.split(", ")]
        en_items = [x.strip() for x in PAREN.sub("", f2).split(", ")]
        if len(fr_items) == len(en_items) > 1 and all(len(WORD.findall(x)) <= 6 for x in fr_items):
            res = []
            for ee, ff in zip(en_items, fr_items):
                opts = [x.strip() for x in ff.split(" / ")]
                res.append((ee, opts, "syn" if len(opts) > 1 else "one"))
            return prefix, res
    fp = expand_en(f2)
    bp = [PAREN.sub("", x).strip() for x in b.split(" / ")]
    if len(bp) > 1 and len(fp) == len(bp):
        pairs = [(e, [x], "one") for e, x in zip(fp, bp)]
    elif len(bp) > 1 and len(fp) == 1:
        pairs = [(f2, bp, "alts")]
    elif len(bp) == 1:
        pairs = [(f2, bp, "one")]
    else:
        pairs = [(None, [x], "one") for x in bp]
    out = []
    for e, alts, kind in pairs:
        a0 = alts[0]
        listy = len(alts) == 1 and ", " in a0 and not re.search(r"[.?!:;…,]\s*$|[.?!;…]", a0)
        if listy:
            fr_items = [x.strip() for x in a0.split(", ")]
            short = all(len(WORD.findall(x)) <= 4 for x in fr_items)
            en_items = [x.strip() for x in PAREN.sub("", e).split(", ")] if e else []
            if short and e and len(en_items) == len(fr_items):
                out += [(ee, [ff], "one") for ee, ff in zip(en_items, fr_items)]
                continue
            if short and e and len(en_items) == 1:
                out.append((e, fr_items, "syn"))
                continue
        out.append((e, alts, kind))
    return prefix, out

# one flashcard per item, even when items share the same context
def comma_items(x):
    x = PAREN.sub("", x).strip()
    items = [y.strip() for y in x.split(", ")]
    if len(items) > 1 and not re.search(r"[.?!;…]|,\s*$|\d", x) and all(len(WORD.findall(y)) <= 6 for y in items):
        return items
    return [x]
split_cards, seen_ids = [], set()
def add_card(c, f, b, n, w):
    cid = c + ":" + f
    if cid in seen_ids:
        cid = cid + "#" + b
    seen_ids.add(cid)
    split_cards.append({"c": c, "f": f, "b": b, "n": n, "w": w, "id": cid})
for card in cards:
    if ", nous " in card["b"]:
        add_card(card["c"], card["f"], card["b"], card["n"], card["w"]); continue
    prefix, units = split_units(card["f"], card["b"])
    pieces = []
    for en, alts, kind in units:
        flat = [it for a in alts for it in comma_items(a)]
        for it in flat:
            pieces.append((en or card["f"], it, [o for o in flat if o != it]))
    if len(pieces) <= 1:
        add_card(card["c"], card["f"], card["b"], card["n"], card["w"]); continue
    for en, it, others in pieces:
        f = (prefix + ": " + en) if prefix else en
        note = card["n"]
        if others:
            note = (note + " " if note else "") + "Same group: " + ", ".join(others[:4]) + "."
        w = card["w"] if card["w"] and bare(it) not in bare(card["w"]) else ""
        add_card(card["c"], f, it, note, w)
print("cards split:", len(cards), "->", len(split_cards))
cards[:] = split_cards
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
            ex.append({"k": "cloze", "s": "tenses", "c": -1, "v": v["v"], "tn": tid, "p": k,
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
