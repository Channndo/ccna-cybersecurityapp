"""Rebalance chapter-quiz answer letters: permute options so answers are evenly spread,
remap letters in the answer explanations, and put each option on its own line."""
import re, random, pathlib, collections
SRC = pathlib.Path(__file__).resolve().parent.parent / "src"
rng = random.Random(201)
dist = collections.Counter()
for f in sorted(SRC.glob("*_ch*.md")):
    text = f.read_text()
    m = re.search(r'<div class="quiz">\n(.*?)<div class="answers">(.*?)</div>\n</div>', text, re.S)
    if not m:
        continue
    body, ans = m.group(1), m.group(2)
    items = re.findall(r'^(\d)\. (.*?)\n   (A\. .*?)$', body, re.M)
    ansparts = re.split(r'(?:^|\s)(?=[1-5] [A-D](?:[\s.]|$))', ans.strip())
    ansparts = [a for a in ansparts if a.strip()]
    assert len(items) == len(ansparts) == 5, (f, len(items), len(ansparts))
    targets = list("ABCD"); rng.shuffle(targets); targets.append(rng.choice("ABCD"))
    new_body, new_ans = [], []
    for (num, stem, optline), part, tgt in zip(items, ansparts, targets):
        opts = re.split(r'\s{2,}(?=[B-D]\. )', optline.strip())
        opts = [o[3:] for o in opts]
        old_correct = "ABCD".index(part.split()[1][0])
        order = list(range(4))
        rng.shuffle(order)
        # move correct option to target position
        cur = order.index(old_correct); t = "ABCD".index(tgt)
        order[cur], order[t] = order[t], order[cur]
        mapping = {"ABCD"[old]: "ABCD"[new] for new, old in enumerate(order)}
        lines = " \\\n   ".join(f"**{'ABCD'[i]}.** {opts[o]}" for i, o in enumerate(order))
        new_body.append(f"{num}. {stem}\\\n   {lines}")
        head, rest = part[:3], part[3:]
        newpart = f"{num} {mapping[part.split()[1][0]]}" + re.sub(r'\b([A-D])\b', lambda mm: mapping[mm.group(1)], rest)
        new_ans.append(newpart.strip())
        dist[mapping[part.split()[1][0]]] += 1
    new_block = '<div class="quiz">\n\n' + "\n\n".join(new_body) + '\n\n<div class="answers">' + " ".join(new_ans) + '</div>\n</div>'
    text = text[:m.start()] + new_block + text[m.end():]
    f.write_text(text)
print("answer distribution:", dist)
