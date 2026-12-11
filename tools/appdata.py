"""Build app/data.json for the study app from the book sources."""
import json, re, sys, pathlib, html
from bs4 import BeautifulSoup
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "qbank"))
sys.path.insert(0, str(ROOT / "tools"))
import render, core
ordered = render.prep()
block_of = {id(q): (0 if q['n']<=53 else 1 if q['n']<=107 else 2) for q in ordered}
from flashcards import CARDS

APP = ROOT / "app"
(APP / "img").mkdir(parents=True, exist_ok=True)
for f in (ROOT / "diagrams").glob("*.svg"):
    (APP / "img" / f.name).write_text(f.read_text())

# ---------- chapters from the built textbook HTML ----------
soup = BeautifulSoup((ROOT / "build" / "Cisco Cybersecurity Associate Master Textbook.html").read_text(), "html.parser")
for img in soup.find_all("img"):
    img["src"] = "img/" + pathlib.Path(img["src"]).name
    img["alt"] = img.find_next("figcaption").get_text() if img.find_next("figcaption") else "Diagram"
for rh in soup.select(".rh, .chnum, .booktitle"):
    rh.decompose()
PART = {"ch1": 1, "ch6": 2, "ch10": 3, "ch14": 4, "ch18": 5, "ch22": 6, "appA": 7}
chapters, cur, part = [], None, 0
front = soup.find(class_="front")
chapters.append({"id": "start", "num": "Start here", "title": "How to use this guide", "part": 0,
                 "html": front.decode_contents()})
for h in soup.find_all("h1", class_="chapter"):
    cid = h["id"]
    part = PART.get(cid, part)
    parts_html = []
    for sib in h.next_siblings:
        if getattr(sib, "name", None) == "h1" and "chapter" in (sib.get("class") or []):
            break
        if getattr(sib, "name", None) == "div" and "divider" in (sib.get("class") or []):
            break
        if getattr(sib, "name", None) == "div" and "quiz" in (sib.get("class") or []):
            continue
        parts_html.append(str(sib))
    chapters.append({"id": cid, "num": h.get("data-num", ""), "title": h.get_text().strip(), "part": part,
                     "html": "".join(parts_html)})

# ---------- chapter quizzes from markdown ----------
DOM_OF_CH = {**{i: 1 for i in range(1, 6)}, **{i: 2 for i in range(6, 10)}, **{i: 3 for i in range(10, 14)},
             **{i: 4 for i in range(14, 18)}, **{i: 5 for i in range(18, 22)}}
def md_inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"(?<![\w*])\*([^*]+)\*(?![\w*])", r"<i>\1</i>", s)
    return s
quizzes = []
for f in sorted((ROOT / "src").glob("*_ch*.md")):
    text = f.read_text()
    m = re.search(r'@@CH\|Chapter (\d+)\|', text)
    q = re.search(r'<div class="quiz">\n(.*?)<div class="answers">(.*?)</div>\n</div>', text, re.S)
    if not (m and q):
        continue
    ch = int(m.group(1))
    items = re.findall(r'^(\d)\. (.*?)\\\n((?:   \*\*[A-D]\.\*\* .*(?:\n|$))+)', q.group(1), re.M)
    ans = [a for a in re.split(r'(?:^|\s)(?=[1-5] [A-D](?:[\s.]|$))', q.group(2).strip()) if a.strip()]
    qs = []
    for (num, stem, opts), a in zip(items, ans):
        opts = [re.sub(r'\s*\\$', '', o.strip())[7:].strip() for o in opts.strip().split("\n")]
        letter = a.split()[1][0]
        expl = a[3:].lstrip(" .—").strip()
        qs.append({"id": f"c{ch}-{num}", "s": md_inline(stem), "o": [md_inline(o) for o in opts],
                   "a": ["ABCD".index(letter)], "x": md_inline(expl) if expl else "", "d": DOM_OF_CH[ch]})
    assert len(qs) == 5, f
    quizzes.append({"ch": ch, "id": f"ch{ch}", "qs": qs})

# ---------- practice bank ----------
bank = []
for i, q in enumerate(core.BANK):
    opts = [(t, True, w) for t, w in q["c"]] + [(t, False, w) for t, w in q["w"]]
    bank.append({"id": f"b{i+1}", "d": q["d"], "obj": q["o"], "lv": q["lv"], "t": q["t"],
                 "s": html.escape(q["s"]), "code": q["code"],
                 "o": [html.escape(t) for t, _, _ in opts], "a": [j for j, (_, ok, _) in enumerate(opts) if ok],
                 "why": [html.escape(w) for _, _, w in opts], "x": html.escape(q["x"]), "k": html.escape(q["k"]), "blk": block_of[id(q)]})

# ---------- flashcards ----------
cards, n = [], 0
for sec, items in CARDS.items():
    d = int(sec.split()[1])
    for front, back in items:
        n += 1
        cards.append({"id": f"f{n}", "d": d, "f": front, "b": back})

plan = []
for row in re.findall(r"<tr><td>(\d+)</td><td>(.*?)</td><td>(.*?)</td><td>(.*?)</td>", (ROOT/"src"/"92_plan.md").read_text()):
    plan.append({"day": int(row[0]), "read": re.sub("<[^>]+>", "", row[1]), "review": row[2], "lab": row[3]})
data = {"plan": plan, "build": "cbr-20261210a", "chapters": chapters, "quizzes": quizzes, "bank": bank, "cards": cards}
(APP / "data.json").write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")))
print("chapters", len(chapters), "quizzes", len(quizzes), "bank", len(bank), "cards", len(cards),
      "bytes", (APP / "data.json").stat().st_size)
