#!/usr/bin/env python3
"""Build a PDF from markdown sources: preprocess -> pandoc -> HTML template -> WeasyPrint."""
import re, subprocess, sys, pathlib, html
from bs4 import BeautifulSoup
from weasyprint import HTML

ROOT = pathlib.Path(__file__).resolve().parent.parent
CALLOUTS = {"definition","why","how","realworld","soc","mistake","exam","confuse","memory","note","update","cissp"}

COVER_GRID = """<svg class="grid" viewBox="0 0 400 400" xmlns="http://www.w3.org/2000/svg">
<g fill="none" stroke="#3CCFA0" stroke-width="1.2">
<circle cx="200" cy="200" r="60"/><circle cx="200" cy="200" r="110"/><circle cx="200" cy="200" r="160"/>
<path d="M200 20 V380 M20 200 H380 M73 73 L327 327 M327 73 L73 327"/>
</g><g fill="#3CCFA0">
<circle cx="200" cy="90" r="6"/><circle cx="310" cy="200" r="6"/><circle cx="122" cy="278" r="6"/>
<circle cx="313" cy="87" r="4"/><circle cx="87" cy="113" r="4"/><circle cx="360" cy="200" r="4"/></g></svg>"""

def preprocess(text):
    out = []
    for line in text.splitlines():
        if line.startswith("@@PART|"):
            _, pno, title, weight, desc = line.split("|", 4)
            out.append(f'\n<div class="divider"><div class="band"></div><div class="inner">'
                       f'<div class="pno">{pno}</div><div class="ptitle">{title}</div>'
                       f'<div class="pdesc">{desc}</div><div class="weight">{weight}</div></div></div>\n')
        elif line.startswith("@@FIG|"):
            _, f, cap = line.split("|", 2)
            out.append(f'\n<figure><img src="{ROOT}/diagrams/{f}"/><figcaption>{cap}</figcaption></figure>\n')
        elif line.startswith("@@CH|"):
            _, num, cid, title = line.split("|", 3)
            out.append(f'\n<h1 class="chapter" id="{cid}" data-num="{num}">{title}</h1>\n')
        else:
            out.append(line)
    return "\n".join(out)

def md_to_html(md):
    p = subprocess.run(["pandoc", "-f", "markdown+pipe_tables+fenced_divs+raw_html+smart+autolink_bare_uris-implicit_figures",
                        "-t", "html5", "--wrap=none"], input=md, capture_output=True, text=True)
    if p.returncode:
        sys.exit(p.stderr)
    return p.stdout

def build(name, title, kicker, subtitle, sources, out_pdf, toc_depth=2, extra_front=""):
    md = "\n\n".join(preprocess((ROOT/"src"/s).read_text()) for s in sources)
    body = md_to_html(md)
    soup = BeautifulSoup(body, "html.parser")
    for div in soup.find_all("div"):
        cls = div.get("class") or []
        if any(c in CALLOUTS for c in cls):
            div["class"] = cls + ["callout"]
    # chapter number spans + TOC
    toc = []
    n = 0
    for el in soup.find_all(["h1", "h2", "div"]):
        if el.name == "div" and "divider" in (el.get("class") or []):
            toc.append(("tpart", el.find(class_="pno").get_text() + " · " + el.find(class_="ptitle").get_text(), None))
            continue
        if el.name not in ("h1", "h2"):
            continue
        if el.find_parent(class_="callout") or el.find_parent(class_="q"):
            continue
        n += 1
        if not el.get("id"):
            el["id"] = f"s{n}"
        text = el.get_text()
        if el.name == "h1":
            num = el.get("data-num")
            label = f"{num} · {text}" if num else text
            if num:
                span = soup.new_tag("span", attrs={"class": "chnum"}); span.string = num
                el.insert(0, span)
            rh = soup.new_tag("div", attrs={"class": "rh"}); rh.string = label
            el.insert(0, rh)
            toc.append(("t1", label, el["id"]))
        elif toc_depth >= 2:
            toc.append(("t2", text, el["id"]))
    toc_html = f'<div class="toc"><div class="booktitle">{html.escape(name)}</div><h1>Contents</h1><ul>' + "".join(
        f'<li class="tpart">{html.escape(t)}</li>' if k == "tpart" else
        f'<li class="{k}"><a href="#{i}">{html.escape(t)}</a></li>' for k, t, i in toc) + "</ul></div>"
    cover = f"""<div class="cover"><div class="band"></div>{COVER_GRID}<div class="inner">
<div class="kicker">{kicker}</div><div class="title">{title}</div><div class="sub">{subtitle}</div>
<div style="margin-top:.35in"><span class="pill">200-201 CCNACBR</span><span class="pill">Blueprint v1.2</span></div></div>
<div class="meta"><b>CCNA Cybersecurity</b> (formerly Cisco Certified Cybersecurity Associate / CyberOps Associate)<br/>
Prepared for Chandler Hill · December 2026 edition<br/>
Independent study material. Not produced, endorsed, or reviewed by Cisco Systems, Inc. Practice questions are original and are not actual exam items.</div></div>"""
    doc = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{html.escape(name)}</title>
<meta name="author" content="Prepared for Chandler Hill"><meta name="description" content="{html.escape(subtitle)}">
<link rel="stylesheet" href="{ROOT}/tools/style.css"></head><body>
{cover}{extra_front}{toc_html if toc_depth else ''}{soup}</body></html>"""
    (ROOT/"build"/(out_pdf.replace(".pdf", ".html"))).write_text(doc)
    HTML(string=doc, base_url=str(ROOT)).write_pdf(ROOT/"out"/out_pdf)
    print("built", out_pdf)

if __name__ == "__main__":
    import json
    cfg = json.loads(pathlib.Path(sys.argv[1]).read_text())
    build(**cfg)
