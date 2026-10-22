import os, re
VOWEL = re.compile(r"^[aeiouhâàéèêîôûœAEIOUH]")
PRON = ["je", "tu", "il", "nous", "vous", "ils"]
END = ["ais", "ais", "ait", "ions", "iez", "aient"]
AVOIR = ["ai", "as", "a", "avons", "avez", "ont"]
ETRE = ["suis", "es", "est", "sommes", "êtes", "sont"]
TENSES = [
    {"id": "pres", "name": "Présent", "it": "presente"},
    {"id": "imp", "name": "Imparfait", "it": "imperfetto"},
    {"id": "pc", "name": "Passé composé", "it": "passato prossimo"},
    {"id": "cond", "name": "Conditionnel", "it": "condizionale"},
]

def load(here):
    verbs = []
    for line in open(os.path.join(here, "verbs.txt"), encoding="utf-8"):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        inf, it, aux, pp, pres, cst = line.split("|")
        pres = pres.split(",")
        assert len(pres) == 6, inf
        if inf == "être":
            st = "ét"; st_ni = "ét"
        else:
            st = pres[3][:-3]           # nous form minus -ons
            st_ni = st[:-1] if st.endswith("ge") else st[:-1] + "c" if st.endswith("ç") else st
        imp = [st + e if e in ("ais", "ait", "aient") else st_ni + e for e in END]
        cond = [cst + e for e in END]
        auxf = ETRE if aux == "être" else AVOIR
        pc = []
        for k, a in enumerate(auxf):
            if aux == "être":
                if k < 3:
                    pc.append([f"{a} {pp}", f"{a} {pp}e"])
                elif k == 4:  # vous can be one person (polite)
                    pc.append([f"{a} {pp}s", f"{a} {pp}es", f"{a} {pp}", f"{a} {pp}e"])
                else:
                    pc.append([f"{a} {pp}s", f"{a} {pp}es"])
            else:
                pc.append([f"{a} {pp}"])
        verbs.append({"v": inf, "it": it, "aux": aux, "pp": pp,
                      "t": {"pres": [[x] for x in pres], "imp": [[x] for x in imp], "pc": pc, "cond": [[x] for x in cond]}})
    return verbs

def pron(k, form):
    if k == 0 and VOWEL.match(form):
        return "j'"
    return PRON[k] + " "

def forms_of(v):
    out = {v["v"], v["pp"]}
    for tn, rows in v["t"].items():
        for r in rows:
            for f in r:
                out.add(f.split(" ")[-1] if tn == "pc" else f)
    return out
