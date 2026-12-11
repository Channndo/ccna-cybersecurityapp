import random, html, sys, pathlib
from collections import Counter, defaultdict
import core, d1, d2, d3, d4, d5, d6, fixups
fixups.apply()
from core import BANK, DOMAINS, LEVEL
OUT = pathlib.Path(__file__).resolve().parent.parent / "src"
E = html.escape

def prep():
    rng = random.Random(2002010)
    qs = BANK[:]
    rng.shuffle(qs)
    letters = "ABCDE"
    for i, q in enumerate(qs):
        opts = [(t, True, why) for t, why in q["c"]] + [(t, False, why) for t, why in q["w"]]
        rng.shuffle(opts)
        q["n"] = i + 1
        q["opts"] = [(letters[j], t, ok, why) for j, (t, ok, why) in enumerate(opts)]
        q["ans"] = ", ".join(l for l, t, ok, _ in q["opts"] if ok)
    return qs

def stem_html(q):
    import re
    s = re.sub(r"\s{2}(\d)\. ", r"<br/>&nbsp;&nbsp;\1. ", E(q["s"]))
    multi = len(q["c"]) > 1
    return s, multi

def exam_md(qs):
    blocks = [(1, 53), (54, 107), (108, len(qs))]
    out = ["@@CH|Instructions|instr|Practice Exam: Instructions\n",
           f"""This exam contains **{len(qs)} original questions** weighted to the 200-201 v1.2 blueprint (Security Concepts 20%, Security Monitoring 25%, Host-Based Analysis 20%, Network Intrusion Analysis 20%, Security Policies and Procedures 15%). Question types include multiple choice, multiple select, matching, scenario, log interpretation, incident response, and network troubleshooting items.

| Block | Questions | Suggested time |
|---|---|---|
| Block 1 | 1–53 | 60 minutes |
| Block 2 | 54–107 | 60 minutes |
| Block 3 | 108–{len(qs)} | 60 minutes |

**Rules for a realistic attempt.** Take each block in one sitting with no notes. Cisco exams do not let you return to previous questions, so practice committing to an answer before moving on. Record answers on the answer sheet at the end of this booklet, then score yourself with the separate *Answer Key and Explanations*. Multiple-select items state how many answers to choose; all must be correct to earn the point.

**These are not Cisco exam questions.** They were written for this study series to test the same objectives in a similar style. Item formats on the live exam may differ.
"""]
    for bi, (a, b) in enumerate(blocks, 1):
        out.append(f"\n@@CH|Block {bi}|blk{bi}|Questions {a}–{b}\n")
        for q in qs[a - 1:b]:
            s, multi = stem_html(q)
            code = f'<pre><code>{E(q["code"])}</code></pre>' if q["code"] else ""
            opts = "".join(f'<li><b>{l}.</b> {E(t)}</li>' for l, t, ok, _ in q["opts"])
            out.append(f'<div class="q"><div class="qhead"><span class="qn">{q["n"]}</span><span class="tag">{E(q["t"])}</span></div>'
                       f'<div class="stem">{s}</div>{code}<ul class="opts">{opts}</ul></div>\n')
    # answer sheet
    rows = []
    for r in range(0, len(qs), 4):
        cells = "".join(f"<td><b>{i+1}</b></td><td>______</td>" for i in range(r, min(r + 4, len(qs))))
        rows.append(f"<tr>{cells}</tr>")
    out.append('\n@@CH|Answer sheet|sheet|Answer Sheet\n\n<table class="answergrid"><thead><tr>' + "<th>#</th><th>Answer</th>" * 4 + "</tr></thead><tbody>" + "".join(rows) + "</tbody></table>\n")
    return "\n".join(out)

def key_md(qs):
    out = ["@@CH|Quick key|quick|Quick Answer Key\n", "Use this grid to score quickly, then read every explanation, including for questions you answered correctly.\n"]
    rows = []
    for r in range(0, len(qs), 6):
        cells = "".join(f"<td><b>{q['n']}</b></td><td>{q['ans']}</td>" for q in qs[r:r + 6])
        rows.append(f"<tr>{cells}</tr>")
    out.append('<table class="answergrid"><thead><tr>' + "<th>#</th><th>Ans</th>" * 6 + "</tr></thead><tbody>" + "".join(rows) + "</tbody></table>\n")
    # scoring by domain
    cnt = Counter(q["d"] for q in qs)
    nums = defaultdict(list)
    for q in qs:
        nums[q["d"]].append(str(q["n"]))
    out.append("\n## Score by Domain\n\nCircle missed questions, count them by domain, and record your percentage. Below 80% in any domain marks it as a weak area for your tracker.\n")
    out.append("| Domain | Questions | Total | Correct | % |\n|---|---|---|---|---|")
    for d in sorted(cnt):
        out.append(f"| {DOMAINS[d]} | {', '.join(nums[d])} | {cnt[d]} | | |")
    out.append("\n@@CH|Explanations|expl|Detailed Explanations\n")
    for q in qs:
        s, multi = stem_html(q)
        code = f'<pre><code>{E(q["code"])}</code></pre>' if q["code"] else ""
        rows = "".join(
            f'<tr><td><b>{l}</b></td><td>{E(t)}</td><td>{"<b style=\'color:#1F9E78\'>Correct.</b> " if ok else "<b style=\'color:#C8553D\'>Incorrect.</b> "}{E(why)}</td></tr>'
            for l, t, ok, why in q["opts"])
        out.append(f'<div class="akey"><div class="qhead"><span class="qn">{q["n"]}</span><span class="tag">{E(q["t"])}</span>'
                   f'<span class="tag">Domain {E(DOMAINS[q["d"]])} · Objective {q["o"]}</span><span class="tag">{LEVEL[q["lv"]]}</span></div>'
                   f'<div class="stem">{s}</div>{code}<div class="ans">Answer: {q["ans"]}</div>'
                   f'<p>{E(q["x"])}</p><table><thead><tr><th style="width:5%"></th><th style="width:38%">Option</th><th>Why</th></tr></thead><tbody>{rows}</tbody></table>'
                   f'<div class="meta">Concept tested: {E(q["k"])}</div></div>\n')
    return "\n".join(out)

if __name__ == "__main__":
    qs = prep()
    (OUT / "90_exam.md").write_text(exam_md(qs))
    (OUT / "91_key.md").write_text(key_md(qs))
    single = [q for q in qs if len(q["c"]) == 1]
    print(len(qs), "questions; answer letter distribution (single-answer):", Counter(q["ans"] for q in single))
    print("by domain", Counter(q["d"] for q in qs), "levels", Counter(q["lv"] for q in qs))
    # sanity: no explanation cites option letters
    import re
    for q in qs:
        for t in [q["x"]] + [w for _, w in q["c"]] + [w for _, w in q["w"]]:
            if re.search(r"\b(option|answer) [A-E]\b|\b[A-E]\) ", t):
                print("LETTER REF?", q["n"], t[:80])
