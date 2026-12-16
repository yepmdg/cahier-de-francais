# Key formulas highlighted inside the model letters (longest match first).
KEY_FORMULAS = [
    "Bonjour Madame Chen,", "Bonjour Madame,", "Madame Blaser,", "Salut Thomas,", "Salut Clara,",
    "J'ai bien reçu votre e-mail et je vous en remercie", "Je vous remercie pour votre e-mail",
    "Merci pour ton invitation", "Merci beaucoup pour ton invitation", "c'est très gentil", "Je confirme ma participation",
    "Au sujet de votre demande de rendez-vous", "Malheureusement", "malheureusement", "je ne peux pas venir",
    "je dois déplacer", "Je vous écris car", "Je t'écris parce que",
    "qui habite à l'étranger", "ne pourra pas être présent", "pour les samedis suivants",
    "Vous pouvez me contacter directement par téléphone au", "je vous adresse mes cordiales salutations",
    "Pourriez-vous me proposer", "Avez-vous de la disponibilité", "Est-ce qu'il serait possible de reporter le rendez-vous",
    "Avez-vous une autre disponibilité", "vous conviendrait", "c'est noté",
    "Je reste à votre disposition pour toute information complémentaire", "Vous pouvez me joindre au",
    "Objet :", "Genève, le", "Je m'appelle", "au sein de votre entreprise", "en tant que",
    "J'ai urgemment besoin de", "effectuer des démarches auprès de", "le plus rapidement possible",
    "Je vous remercie par avance de votre aide", "vous prie d'agréer, Madame Blaser, mes salutations distinguées",
    "Dans l'attente de votre réponse, je vous adresse mes meilleures salutations", "Cordiales salutations,",
    "À samedi,", "Bises,", "Dis-moi !", "On va apporter", "Sais-tu s'il y a", "est-ce que ça pose un problème si",
    "ça lui ferait plaisir", "C'est vraiment dommage", "On peut se voir", "Je vous souhaite une très bonne soirée",
    "Bonne chance pour", "c'est Andrea Madrigali à l'appareil", "Je vous appelle au sujet de", "j'ai eu un imprévu",
    "je ne vais pas pouvoir venir", "Je suis vraiment désolé", "Merci beaucoup pour votre compréhension",
    "Encore toutes mes excuses pour ce désagrément", "Bonne journée !", "À mon avis", "c'est important de",
    "Je te conseille", "me semble parfait pour",
    "Chère Clara,", "Je suis très heureux d'avoir reçu", "mes plus grandes félicitations", "Je t'écris pour te donner quelques conseils",
    "À propos des questions que tu as concernant", "il est important de", "il me semble adapté de", "Je te conseille de",
    "J'espère que mes conseils t'aideront", "Encore toutes mes félicitations", "bonne chance pour", "À bientôt,",
    "Je vous écris au sujet du", "ce jour-là", "je dois absolument", "aucun voisin n'est disponible", "Serait-il possible de fixer un autre rendez-vous", "J'ai bien reçu votre avis", "aux mêmes horaires", "Pouvez-vous me donner un autre rendez-vous",
    "Je suis disponible", "Je vous remercie par avance de votre compréhension", "Meilleures salutations,", "J'espère que tu vas bien",
    "Je t'écris suite à ton message", "Selon moi, ce qui est le plus important", "C'est pourquoi je te conseille de", "ce qui te permettra de",
    "Dis-moi ce que tu en penses", "À très vite,",
    "Je vous écris au sujet de", "Y a-t-il", "ou une autre solution", "Je vous remercie par avance de votre réponse",
    "Je vous contacte concernant", "Je réside au", "en raison de contraintes professionnelles", "il me sera totalement impossible d'être présent",
    "je n'ai aucun voisin disponible", "je sollicite donc la possibilité de convenir d'un nouveau rendez-vous", "Je serais disponible",
    "reste à votre disposition pour toute précision complémentaire", "Veuillez agréer, Madame, Monsieur, l'expression de mes salutations distinguées",
    "Je vous écris pour", "Est-ce qu'il est possible de fixer un autre rendez-vous", "Je suis libre", "Merci beaucoup pour votre compréhension",
    "Cordialement,", "Pourriez-vous me proposer un autre rendez-vous", "que vous avez proposés", "Dans l'attente d'un retour de votre part",
    "Je vous écris à propos de", "Résidant au", "mon logement se situe dans", "l'électricité m'est absolument indispensable", "En effet,",
    "ce qui m'oblige à", "Par conséquent, je me permets de vous contacter pour savoir s'il serait possible de", "mettre à disposition",
    "ou si vous avez une autre alternative à me proposer", "En vous remerciant par avance pour votre compréhension", "je vous prie d'agréer, Madame, Monsieur, mes salutations distinguées",
    "Est-ce qu'il existe une solution", "Merci beaucoup pour votre aide", "J'ai bien lu votre avis", "ou savez-vous s'il existe", "Dans l'attente de votre réponse",
    "Je vous écris après mon voyage", "Je vous demande un remboursement de la différence de prix", "De retour de mon séjour",
    "je me permets de vous écrire pour vous exprimer ma profonde déception", "En effet, j'avais réservé", "Or, à mon arrivée",
    "Malgré ma réclamation immédiate", "Ce désagrément ayant gâché une partie de mes vacances", "je souhaite obtenir un dédommagement financier",
    "je séjourne actuellement dans", "s'il est possible de", "on m'a attribué", "De plus,", "plus petite que ce qui est indiqué",
    "Merci d'examiner notre demande dans les meilleurs délais", "afin de pouvoir profiter de notre séjour",
]

def mark_keys(text):
    spans = []
    for k in sorted(KEY_FORMULAS, key=len, reverse=True):
        start = 0
        while True:
            i = text.find(k, start)
            if i < 0:
                break
            j = i + len(k)
            if not any(a < j and i < b for a, b in spans):
                spans.append((i, j))
            start = j
    for a, b in sorted(spans, reverse=True):
        text = text[:a] + "[[" + text[a:b] + "]]" + text[b:]
    return text

# Formula bank: [section, [[French, English, register], ...]]
BANK = [
    ["Opening", [
        ["Madame, Monsieur,", "formal letter, you don't know the person", "formal"],
        ["Madame, / Monsieur,", "formal, one person", "formal"],
        ["Bonjour Madame Chen,", "formal e-mail", "formal"],
        ["Chère Madame,", "formal but warmer", "formal"],
        ["Salut Thomas, / Coucou Sarah !", "to a friend", "informal"],
        ["Cher Paul, / Chère Anna,", "dear (man / woman)", "informal"],
    ]],
    ["Thanks", [
        ["J'ai bien reçu votre e-mail et je vous en remercie.", "I received your e-mail, thank you", "formal"],
        ["Je vous remercie pour votre message.", "thank you for your message", "formal"],
        ["Merci pour votre réponse rapide.", "thanks for your quick reply", "formal"],
        ["Merci pour ton invitation !", "thanks for the invitation", "informal"],
        ["C'est très gentil !", "that's very kind", "informal"],
        ["Je suis très heureux d'avoir reçu ton courriel.", "I'm very happy to have received your e-mail", "informal"],
        ["Mes plus grandes félicitations pour...", "my warmest congratulations on...", "both"],
    ]],
    ["Reason: why I write", [
        ["Je vous écris car...", "I'm writing because...", "formal"],
        ["Je me permets de vous écrire au sujet de...", "I'm writing to you about...", "formal"],
        ["Au sujet de votre demande, ...", "regarding your request", "formal"],
        ["Je vous contacte concernant...", "I'm contacting you about...", "formal"],
        ["Suite à notre conversation téléphonique, ...", "following our phone call", "formal"],
        ["Je vous écris à propos de la coupure d'électricité du...", "I'm writing about the power cut of...", "formal"],
        ["Je me permets de vous écrire pour vous exprimer ma profonde déception.", "I'm writing to express my deep disappointment (complaint)", "formal"],
        ["De retour de mon séjour à..., je me permets de vous écrire.", "back from my stay in..., I'm writing to you", "formal"],
        ["Je t'écris parce que...", "I'm writing because...", "informal"],
        ["Je t'écris suite à ton message pour...", "I'm writing following your message to...", "informal"],
        ["Je t'écris pour te donner quelques conseils sur...", "I'm writing to give you some advice about...", "informal"],
        ["À propos des questions que tu as concernant...", "about the questions you have on...", "informal"],
    ]],
    ["Bad news, apologies and regret", [
        ["Malheureusement, je ne peux pas venir.", "unfortunately I can't come", "both"],
        ["Je suis dans l'impossibilité de me rendre au rendez-vous.", "I'm unable to attend the appointment", "formal"],
        ["En raison de contraintes professionnelles, il me sera impossible d'être présent(e).", "because of work, I won't be able to be there", "formal"],
        ["Je vous prie d'excuser ce contretemps.", "please excuse this inconvenience", "formal"],
        ["Encore toutes mes excuses pour ce désagrément.", "sorry again for the trouble", "formal"],
        ["Je suis vraiment désolé(e).", "I'm really sorry", "both"],
        ["C'est vraiment dommage !", "that's a real pity", "informal"],
    ]],
    ["Asking", [
        ["Pourriez-vous me proposer une autre date ?", "could you suggest another date?", "formal"],
        ["Serait-il possible de reporter le rendez-vous ?", "would it be possible to postpone?", "formal"],
        ["Avez-vous de la disponibilité le... ?", "are you available on...?", "formal"],
        ["Je vous serais reconnaissant(e) de bien vouloir...", "I would be grateful if you could...", "formal"],
        ["Je sollicite la possibilité de convenir d'un nouveau rendez-vous.", "I ask to arrange a new appointment", "formal"],
        ["Je me permets de vous contacter pour savoir s'il serait possible de...", "I'm contacting you to ask whether it would be possible to...", "formal"],
        ["Avez-vous une autre alternative à me proposer ?", "do you have another option to offer me?", "formal"],
        ["Est-ce qu'il existe une solution ?", "is there a solution?", "formal"],
        ["Je souhaite obtenir un dédommagement financier.", "I'd like financial compensation (complaint)", "formal"],
        ["Je vous demande un remboursement de la différence de prix.", "I ask for a refund of the price difference", "formal"],
        ["Merci d'examiner notre demande dans les meilleurs délais.", "please look at our request as soon as possible", "formal"],
        ["Qu'est-ce que je peux apporter ?", "what can I bring?", "informal"],
        ["Est-ce que ça pose un problème si... ?", "is it a problem if...?", "informal"],
        ["Sais-tu s'il y a... ?", "do you know if there is...?", "informal"],
    ]],
    ["Accepting and proposing", [
        ["Je confirme ma présence. / Je confirme ma participation.", "I confirm I'll come", "both"],
        ["Est-ce que jeudi à 14 heures vous conviendrait ?", "would Thursday at 2 pm suit you?", "formal"],
        ["Avec plaisir ! / Je viens avec plaisir.", "with pleasure", "informal"],
        ["On peut se voir la semaine prochaine ?", "can we meet next week?", "informal"],
    ]],
    ["Contact and availability", [
        ["Vous pouvez me joindre au 079 123 45 67.", "you can reach me on...", "formal"],
        ["Vous pouvez me contacter directement par téléphone au 079 123 45 67 ou par e-mail à cette adresse.", "you can contact me by phone or e-mail", "formal"],
        ["Je reste à votre disposition pour toute information complémentaire.", "I remain available for any further information", "formal"],
        ["Je reste à votre disposition pour toute précision complémentaire.", "I remain available for any further details", "formal"],
        ["Veuillez trouver ci-joint mon CV.", "please find my CV attached", "formal"],
        ["Dis-moi ! / Tiens-moi au courant !", "let me know", "informal"],
        ["Dis-moi ce que tu en penses !", "tell me what you think", "informal"],
    ]],
    ["Wishes", [
        ["Je vous souhaite une bonne journée.", "have a nice day (formal)", "formal"],
        ["Bonne journée ! / Bonne soirée ! / Bon week-end !", "have a nice day / evening / weekend", "both"],
        ["Bonnes vacances ! / Bon voyage !", "happy holidays / have a good trip", "both"],
        ["Bonne chance pour ton inscription !", "good luck with...", "informal"],
        ["Encore toutes mes félicitations !", "congratulations again", "both"],
        ["Joyeux anniversaire ! / Toutes mes félicitations !", "happy birthday / congratulations", "both"],
    ]],
    ["Closing", [
        ["Dans l'attente de votre réponse, ...", "looking forward to your reply", "formal"],
        ["Dans l'attente d'un retour de votre part, ...", "looking forward to hearing from you", "formal"],
        ["En vous remerciant par avance, ...", "thanking you in advance", "formal"],
        ["En vous remerciant par avance pour votre compréhension, je vous prie d'agréer, Madame, Monsieur, mes salutations distinguées.", "thanking you for your understanding, yours faithfully", "formal"],
        ["Meilleures salutations, / Cordiales salutations,", "best regards (Swiss standard)", "formal"],
        ["Je vous prie d'agréer, Madame, Monsieur, mes salutations distinguées.", "yours faithfully (very formal)", "formal"],
        ["Veuillez agréer, Madame, Monsieur, l'expression de mes salutations distinguées.", "yours faithfully (very formal)", "formal"],
        ["Cordialement,", "regards (short, neutral)", "formal"],
        ["À bientôt ! / À samedi !", "see you soon / on Saturday", "informal"],
        ["Bises, / Je t'embrasse,", "kisses", "informal"],
        ["J'ai hâte de te voir !", "can't wait to see you", "informal"],
        ["J'espère que mes conseils t'aideront.", "I hope my advice will help you", "informal"],
    ]],
    ["Signature", [
        ["Andrea Madrigali", "formal: first name and surname", "formal"],
        ["Andrea", "informal: first name only", "informal"],
    ]],
]
