import re

def parse_oral(path):
    text = open(path, encoding="utf-8").read()
    def section(title):
        m = re.search(r"^## " + re.escape(title) + r".*?$(.*?)(?=^## |\Z)", text, re.S | re.M)
        return m.group(1) if m else ""
    sit, theme = [], None
    for line in section("2. Situations").splitlines():
        if line.startswith("### "):
            theme = line[4:].strip()
        elif line.startswith("#### "):
            m = re.match(r"#### (\d+)\. (.*?) \((.*)\)\s*$", line)
            title, label = (m.group(2), m.group(3)) if m else (line[5:], "example")
            sit.append({"theme": theme, "title": title, "official": label.startswith("official"), "label": label,
                        "pic": "", "task": "", "vocab": [], "model": ""})
        elif sit:
            s = sit[-1]
            if line.startswith("- **Picture"):
                s["pic"] = re.sub(r"^- \*\*Picture[^*]*:\*\*\s*", "", line).strip()
            elif line.startswith("- **Task:**"):
                s["task"] = line.split("**Task:**", 1)[1].strip()
            elif line.startswith("- **Model answer"):
                s["model"] = re.sub(r"^- \*\*Model answer[^*]*:\*\*\s*", "", line).strip()
            elif line.startswith("  - ") and " : " in line:
                fr, en = line[4:].split(" : ", 1)
                s["vocab"].append([fr.strip(), en.strip()])
    scripts = []
    sec3 = section("3. Phone call role plays")
    for m in re.finditer(r"^### Script \d+: (.*?)\s*\((.*?)\)\s*$(.*?)(?=^### |\Z)", sec3, re.S | re.M):
        lines = []
        for l in m.group(3).strip().splitlines():
            l = l.strip()
            if not l.startswith("- "):
                continue
            l = l[2:]
            who = "them" if l.startswith("Examiner") else "you"
            l = re.sub(r"^(Examiner|You)[^:]*:\s*", "", l).strip()
            lines.append([who, l.strip("« »").strip()])
        scripts.append({"title": m.group(1), "label": m.group(2), "lines": lines})
    steps = []
    for l in sec3.splitlines():
        m = re.match(r"\| (\d\. [^|]+) \| ([^|]+) \| ([^|]+) \|", l)
        if m:
            steps.append([m.group(1).strip(), m.group(2).strip(), m.group(3).strip()])
    qs = []
    sec4 = section("4. Discussion questions")
    for m in re.finditer(r"^\s*\d+\. \*\*\((.*?)\)\*\* « (.*?) »\s*\n\s*- (.*?)$", sec4, re.M):
        lab = m.group(1)
        qs.append({"label": lab, "official": lab.startswith("official"), "q": m.group(2), "a": m.group(3).strip()})
    return {"situations": sit, "scripts": scripts, "steps": steps, "questions": qs}

if __name__ == "__main__":
    import json, sys
    d = parse_oral(sys.argv[1])
    print(len(d["situations"]), "situations;", len(d["scripts"]), "scripts;", len(d["steps"]), "steps;", len(d["questions"]), "questions")
    print("vocab:", sum(len(s["vocab"]) for s in d["situations"]))
    print("missing:", [s["title"] for s in d["situations"] if not (s["pic"] and s["model"] and s["vocab"])])
    print(json.dumps(d["situations"][0], ensure_ascii=False)[:500])
    print(json.dumps(d["scripts"][0], ensure_ascii=False)[:400])
    print(json.dumps(d["questions"][0], ensure_ascii=False)[:300])
