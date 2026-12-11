#!/usr/bin/env python3
"""Generate all SVG diagrams in the house style (navy / white / mint)."""
import pathlib
OUT = pathlib.Path(__file__).resolve().parent.parent / "diagrams"
OUT.mkdir(exist_ok=True)
NAVY, NAVY2, MINT, MINTD, MINTL, MIST, INK, GREY, WARN = "#0B1F3A", "#13325B", "#3CCFA0", "#1F9E78", "#E6F8F1", "#F3F6FA", "#1B2433", "#6B7A90", "#C8553D"
F = 'font-family="Inter, sans-serif"'

def svg(name, w, h, body):
    (OUT / f"{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
        f'<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
        f'<path d="M0,0 L10,5 L0,10 z" fill="{NAVY2}"/></marker>'
        f'<marker id="arm" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
        f'<path d="M0,0 L10,5 L0,10 z" fill="{MINTD}"/></marker>'
        f'<marker id="arw" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
        f'<path d="M0,0 L10,5 L0,10 z" fill="{WARN}"/></marker></defs>{body}</svg>')

def box(x, y, w, h, text, fill=NAVY, color="#fff", size=12, weight=700, rx=6, stroke=None, sub=None, subsize=9.5):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"' + (f' stroke="{stroke}" stroke-width="1.4"' if stroke else "") + "/>"
    lines = text.split("\n")
    total = len(lines) * size * 1.2 + (len(sub.split("\n")) * subsize * 1.25 + 3 if sub else 0)
    ty = y + h / 2 - total / 2 + size * 0.92
    for i, ln in enumerate(lines):
        s += f'<text x="{x + w/2}" y="{ty + i*size*1.2}" text-anchor="middle" {F} font-size="{size}" font-weight="{weight}" fill="{color}">{ln}</text>'
    if sub:
        sy = ty + len(lines) * size * 1.2 + 2
        for j, sl in enumerate(sub.split("\n")):
            s += f'<text x="{x + w/2}" y="{sy + j*subsize*1.25}" text-anchor="middle" {F} font-size="{subsize}" font-weight="500" fill="{color}" opacity=".85">{sl}</text>'
    return s

def t(x, y, text, size=11, weight=500, fill=INK, anchor="middle", italic=False):
    st = ' font-style="italic"' if italic else ""
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" {F} font-size="{size}" font-weight="{weight}" fill="{fill}"{st}>{text}</text>'

def line(x1, y1, x2, y2, color=NAVY2, w=1.6, marker="ar", dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    m = f' marker-end="url(#{marker})"' if marker else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{w}"{d}{m}/>'

# 1 CIA triad
b = f'<polygon points="300,30 520,340 80,340" fill="{MINTL}" stroke="{MINTD}" stroke-width="2"/>'
b += box(225, 8, 150, 52, "Confidentiality", sub="encryption · MFA")
b += box(20, 318, 160, 52, "Integrity", sub="hashing · FIM")
b += box(420, 318, 160, 52, "Availability", sub="redundancy · backups")
b += t(300, 215, "Information", 15, 800, NAVY) + t(300, 234, "and systems", 12, 500, GREY)
b += t(300, 392, "Every control protects at least one property; every attack violates at least one.", 11, 500, GREY, italic=True)
svg("cia", 600, 405, b)

# 2 Defense in depth (concentric)
layers = [("Policies, procedures, awareness", "#D7E3F2"), ("Physical security", "#C3D5EA"), ("Perimeter: firewall, IPS, email & web gateways", "#A9C3E0"),
          ("Internal network: segmentation, NAC, NetFlow", "#8CB0D4"), ("Host: EDR, host firewall, patching, allowlisting", "#5F8DC0"),
          ("Application: input validation, WAF, authN/Z", "#3B6EA8"), ("Data", NAVY)]
b = ""
for i, (lbl, col) in enumerate(layers):
    r = 210 - i * 28
    b += f'<circle cx="320" cy="225" r="{r}" fill="{col}" stroke="#fff" stroke-width="2"/>'
for i, (lbl, col) in enumerate(layers):
    y = 225 - (210 - i * 28) + 18
    fill = INK if i < 4 else "#fff"
    if i == 6:
        b += t(320, 230, "DATA", 13, 800, MINT)
    else:
        b += t(320, y, lbl, 9.6, 650, fill)
b += box(560, 150, 150, 150, "Assume any\nsingle layer\nwill fail", fill=MINTL, color=NAVY, size=12, stroke=MINTD,
         sub="Overlap controls so\nan attacker must defeat\nseveral, raising cost and\nchance of detection", subsize=9)
svg("did", 720, 450, b)

# 3 Zero trust (NIST SP 800-207 logical components)
b = box(260, 20, 220, 70, "Policy Decision Point", sub="Policy Engine + Policy Administrator", fill=NAVY)
b += box(40, 175, 150, 60, "Subject\n(user + device)", fill=MINTL, color=NAVY, stroke=MINTD)
b += box(295, 175, 150, 60, "Policy Enforcement\nPoint", fill=NAVY2)
b += box(550, 175, 150, 60, "Enterprise\nresource", fill=MINTL, color=NAVY, stroke=MINTD)
b += line(190, 205, 293, 205) + line(445, 205, 548, 205, MINTD, 2.2, "arm")
b += line(370, 173, 370, 92, NAVY2, 1.4, "ar", "4 3") + line(380, 92, 380, 173, NAVY2, 1.4, "ar", "4 3")
b += t(240, 198, "request", 9.5, 600, GREY) + t(497, 198, "session", 9.5, 600, MINTD)
b += t(445, 140, "control plane", 9.5, 600, GREY, "start")
srcs = ["CDM / device posture", "Threat intelligence", "Activity logs / SIEM", "ID management / PKI", "Data access policy"]
for i, s in enumerate(srcs):
    b += box(560, 10 + i * 27, 160, 22, s, fill=MIST, color=NAVY, size=9, weight=600, rx=4)
    b += line(558, 21 + i * 27, 482, 55, GREY, 1, None, "2 2")
b += t(370, 275, "Never trust by network location; authenticate, authorize, and evaluate every session.", 10.5, 500, GREY, italic=True)
svg("zt", 740, 290, b)

# 4 SIEM / SOAR pipeline
stages = [("Collect", "syslog, WEF, NetFlow,\nAPI, agents"), ("Normalize", "parse fields, map\nto a schema"), ("Enrich", "asset, user, GeoIP,\nthreat intel"),
          ("Correlate", "rules across sources\n& time windows"), ("Alert", "prioritized\noffense / case"), ("SOAR", "playbook: enrich,\ncontain, ticket")]
b = ""
for i, (s, d) in enumerate(stages):
    x = 15 + i * 125
    fill = NAVY if i < 5 else MINTD
    b += box(x, 40, 110, 70, s, fill=fill, size=12.5, sub=d, subsize=8.6)
    if i < 5:
        b += line(x + 110, 75, x + 123, 75)
b += t(390, 22, "SIEM", 11, 800, NAVY) + line(15, 28, 615, 28, NAVY, 1, None)
b += t(700, 22, "SOAR", 11, 800, MINTD) + line(640, 28, 760, 28, MINTD, 1, None)
ex = ["09:01:12  VPN  login fail  user=jdoe  src=203.0.113.45   (x14)", "09:03:40  VPN  login OK    user=jdoe  src=203.0.113.45",
      "09:05:02  AD   4728 added jdoe to 'Domain Admins'", "→ rule: brute force + success + privilege change within 10 min = HIGH"]
for i, e in enumerate(ex):
    b += f'<text x="20" y="{148 + i*17}" font-family="DejaVu Sans Mono, monospace" font-size="9.5" fill="{NAVY if i<3 else MINTD}" font-weight="{400 if i<3 else 700}">{e}</text>'
b += f'<rect x="12" y="132" width="750" height="80" rx="5" fill="none" stroke="{GREY}" stroke-dasharray="3 3"/>'
svg("siem", 775, 222, b)

# 5 OSI vs TCP/IP
osi = ["7 Application", "6 Presentation", "5 Session", "4 Transport", "3 Network", "2 Data Link", "1 Physical"]
pdu = ["data", "data", "data", "segment / datagram", "packet", "frame", "bits"]
ex = ["HTTP, DNS, SMTP, SSH", "TLS*, encoding, compression", "session setup (RPC, NetBIOS)", "TCP, UDP — ports", "IPv4, IPv6, ICMP — IP addr", "Ethernet, 802.11, ARP† — MAC", "copper, fiber, radio"]
b = t(95, 18, "OSI model", 11, 800, NAVY) + t(310, 18, "TCP/IP model", 11, 800, MINTD) + t(470, 18, "PDU", 11, 800, GREY) + t(625, 18, "Examples", 11, 800, GREY)
for i, o in enumerate(osi):
    b += box(20, 28 + i * 40, 150, 34, o, fill=NAVY if i % 2 == 0 else NAVY2, size=11)
    b += t(470, 50 + i * 40, pdu[i], 10, 600, GREY)
    b += t(540, 50 + i * 40, ex[i], 10, 500, INK, "start")
b += box(225, 28, 170, 114, "Application", fill=MINTD, size=12)
b += box(225, 148, 170, 34, "Transport", fill=MINTD, size=11)
b += box(225, 188, 170, 34, "Internet", fill=MINTD, size=11)
b += box(225, 228, 170, 74, "Network Access\n(Link)", fill=MINTD, size=11)
b += t(20, 325, "* TLS is usually placed between L4 and L7; exams typically map it to L6 or treat it as 'above transport'.   † ARP links L3 addresses to L2; most texts place it at L2.", 8.6, 500, GREY, "start")
b += t(20, 342, "Mnemonic (7→1): All People Seem To Need Data Processing.", 9.5, 700, MINTD, "start")
svg("osi", 760, 350, b)

# 6 TCP handshake + teardown
b = box(40, 10, 130, 36, "Client", fill=NAVY) + box(470, 10, 130, 36, "Server", fill=NAVY)
b += line(105, 46, 105, 410, GREY, 1.2, None, "4 3") + line(535, 46, 535, 410, GREY, 1.2, None, "4 3")
msgs = [(70, "SYN  seq=1000", True, NAVY2), (115, "SYN-ACK  seq=5000  ack=1001", False, NAVY2), (160, "ACK  seq=1001  ack=5001", True, NAVY2),
        (215, "data (PSH,ACK)  … application payload …", True, MINTD), (280, "FIN,ACK", True, GREY), (315, "ACK", False, GREY), (350, "FIN,ACK", False, GREY), (385, "ACK", True, GREY)]
for y, lbl, right, col in msgs:
    mk = "arm" if col == MINTD else "ar"
    if right:
        b += line(107, y, 532, y + 18, col, 1.7, mk)
    else:
        b += line(533, y, 108, y + 18, col, 1.7, mk)
    b += t(320, y + 4, lbl, 10.5, 650, col)
b += t(20, 92, "SYN_SENT", 8.5, 700, GREY, "start") + t(560, 138, "SYN_RCVD", 8.5, 700, GREY, "start") + t(20, 200, "ESTABLISHED", 8.5, 700, MINTD, "start") + t(560, 200, "ESTABLISHED", 8.5, 700, MINTD, "start")
b += t(20, 405, "TIME_WAIT", 8.5, 700, GREY, "start")
b += t(320, 260, "— graceful close (4-way) —", 9.5, 600, GREY, italic=True)
b += t(320, 432, "RST aborts a connection immediately. Many SYNs with no final ACK = SYN flood or half-open scan.", 9.8, 500, WARN, italic=True)
svg("tcp", 640, 442, b)

# 7 Packet anatomy (encapsulation)
segs = [("Ethernet header", 14, "dst MAC · src MAC · EtherType 0x0800", NAVY), ("IPv4 header", 20, "ver · IHL · DSCP · total len · ID · flags · frag off · TTL · proto(6) · checksum · src IP · dst IP", NAVY2),
        ("TCP header", 20, "src port · dst port · seq · ack · offset · flags · window · checksum · urgent", MINTD), ("Payload", 30, "application data, e.g., GET /index.html HTTP/1.1", "#5F8DC0"), ("FCS", 4, "CRC-32", GREY)]
x = 20; b = ""
for name, size, desc, col in segs:
    w = size * 7.5
    b += box(x, 40, w, 50, name, fill=col, size=10.5 if w > 60 else 9)
    b += t(x + w / 2, 108, f"{size} B" + ("+" if name in ("IPv4 header", "TCP header") else "" ) if name != "Payload" else "variable", 9, 700, GREY)
    x += w + 2
b += t(20, 25, "One Ethernet frame carrying an IPv4/TCP segment (minimum header sizes shown)", 11, 700, NAVY, "start")
y = 140
for name, size, desc, col in segs[:4]:
    b += f'<rect x="20" y="{y-11}" width="10" height="10" fill="{col}" rx="2"/>' + t(38, y - 2, f"{name}: {desc}", 9.4, 500, INK, "start")
    y += 20
b += t(20, y + 8, "Encapsulation: data → segment (L4) → packet (L3) → frame (L2) → bits (L1). Decapsulation reverses it at the receiver.", 9.5, 600, MINTD, "start")
svg("packet", 760, 232, b)

# 8 Firewall types
b = t(20, 20, "What each device can see and decide on", 11.5, 800, NAVY, "start")
rows = [("Packet filter (ACL)", "L3/L4 headers per packet", "src/dst IP, ports, protocol; no memory of prior packets; return traffic needs its own rule", NAVY),
        ("Stateful firewall", "+ connection state table", "tracks 5-tuple + TCP state; return traffic for established sessions allowed automatically", NAVY2),
        ("NGFW / DPI", "+ application, user, content", "identifies apps regardless of port (AVC), users, URLs, files, IPS signatures, malware verdicts", MINTD)]
for i, (n, s, d, c) in enumerate(rows):
    y = 35 + i * 72
    b += box(20, y, 175, 60, n, fill=c, size=12)
    b += box(205, y, 180, 60, s, fill=MIST, color=NAVY, size=10.5, weight=650, stroke="#D5DEE9")
    words = d.split(" "); lines = []; cur = ""
    for w_ in words:
        if len(cur + " " + w_) > 52:
            lines.append(cur); cur = w_
        else:
            cur = (cur + " " + w_).strip()
    lines.append(cur)
    for j, ln in enumerate(lines):
        b += t(398, y + 22 + j * 15, ln, 9.8, 500, INK, "start")
b += line(745, 40, 745, 245, MINTD, 2, "arm") + t(735, 150, "visibility ↑ cost ↑", 9, 700, MINTD, "end")
svg("firewall", 760, 255, b)

# 9 IDS vs IPS
b = t(185, 18, "IDS — passive (tap / SPAN)", 11.5, 800, NAVY) + t(560, 18, "IPS — inline", 11.5, 800, MINTD)
b += box(20, 40, 90, 40, "Internet", fill=MIST, color=NAVY, stroke="#D5DEE9", size=10.5) + box(150, 40, 80, 40, "Switch", fill=NAVY2, size=10.5) + box(270, 40, 90, 40, "Servers", fill=MIST, color=NAVY, stroke="#D5DEE9", size=10.5)
b += line(110, 60, 148, 60) + line(230, 60, 268, 60)
b += box(140, 125, 100, 40, "IDS sensor", fill=NAVY, size=10.5) + line(190, 82, 190, 123, GREY, 1.4, "ar", "4 3") + t(200, 108, "copy", 9, 600, GREY, "start")
b += t(190, 190, "sees copies · cannot drop the original", 9.6, 600, INK) + t(190, 205, "no latency added · fails open by design", 9.6, 500, GREY) + t(190, 220, "response: alert, possibly TCP reset/shun", 9.6, 500, GREY)
b += box(395, 40, 90, 40, "Internet", fill=MIST, color=NAVY, stroke="#D5DEE9", size=10.5) + box(515, 40, 90, 40, "IPS", fill=MINTD, size=11) + box(640, 40, 90, 40, "Servers", fill=MIST, color=NAVY, stroke="#D5DEE9", size=10.5)
b += line(485, 60, 513, 60, MINTD, 2, "arm") + line(605, 60, 638, 60, MINTD, 2, "arm")
b += t(560, 115, "every packet passes through", 9.6, 600, INK) + t(560, 130, "can drop / block in real time", 9.6, 600, MINTD)
b += t(560, 145, "adds latency · false positive = outage", 9.6, 500, WARN) + t(560, 160, "must choose fail-open or fail-closed", 9.6, 500, GREY)
svg("idsips", 750, 230, b)

# 10 NIST 800-61r2 lifecycle
b = box(20, 70, 140, 70, "Preparation", fill=NAVY, size=13)
b += box(200, 70, 150, 70, "Detection &\nAnalysis", fill=NAVY2, size=13)
b += box(390, 70, 170, 70, "Containment,\nEradication &\nRecovery", fill=MINTD, size=12.5)
b += box(600, 70, 140, 70, "Post-Incident\nActivity", fill="#3B6EA8", size=12.5)
b += line(160, 105, 198, 105) + line(350, 98, 388, 98) + line(560, 105, 598, 105)
b += f'<path d="M 470 142 C 470 185, 275 185, 275 145" fill="none" stroke="{NAVY2}" stroke-width="1.6" marker-end="url(#ar)"/>'
b += f'<path d="M 670 68 C 670 15, 90 15, 90 66" fill="none" stroke="{GREY}" stroke-width="1.6" stroke-dasharray="5 4" marker-end="url(#ar)"/>'
b += t(372, 196, "new evidence loops back to analysis", 9.6, 600, NAVY2) + t(380, 16, "lessons learned feed preparation", 9.6, 600, GREY)
b += t(380, 222, "SP 800-61 Rev. 2 (2012) four-phase model — the model the 200-201 v1.2 blueprint names", 9.6, 500, GREY, italic=True)
svg("nistir", 760, 232, b)

# 11 Kill chain
ph = ["Recon", "Weaponization", "Delivery", "Exploitation", "Installation", "C2", "Actions on\nObjectives"]
ex = ["OSINT, scans", "build payload", "phish, USB, web", "code runs", "persistence", "beaconing", "exfil, encrypt"]
b = ""
for i, p in enumerate(ph):
    x = 10 + i * 107
    c = NAVY if i < 3 else (NAVY2 if i < 5 else MINTD)
    b += f'<polygon points="{x},30 {x+92},30 {x+104},62 {x+92},94 {x},94 {x+12},62" fill="{c}"/>'
    lines = p.split("\n")
    for j, ln in enumerate(lines):
        b += t(x + 53, 60 + j * 13 - (len(lines) - 1) * 6, ln, 10.2, 700, "#fff")
    b += t(x + 53, 114, ex[i], 9, 500, GREY)
b += t(10, 18, "Lockheed Martin Cyber Kill Chain — break any link to stop the intrusion", 11, 800, NAVY, "start")
b += line(10, 135, 330, 135, NAVY, 1.4, None) + t(170, 150, "before compromise: detect & deny early", 9.2, 600, NAVY)
b += line(332, 135, 750, 135, MINTD, 1.4, None) + t(540, 150, "after compromise: contain, disrupt, degrade", 9.2, 600, MINTD)
svg("killchain", 760, 158, b)

# 12 Diamond model
b = f'<polygon points="300,30 470,170 300,310 130,170" fill="{MINTL}" stroke="{MINTD}" stroke-width="2"/>'
b += line(300, 30, 300, 310, MINTD, 1.2, None, "4 3") + line(130, 170, 470, 170, MINTD, 1.2, None, "4 3")
b += box(230, 4, 140, 46, "Adversary", fill=NAVY, sub="who / persona")
b += box(40, 148, 140, 46, "Infrastructure", fill=NAVY2, sub="IPs, domains, C2")
b += box(420, 148, 140, 46, "Capability", fill=NAVY2, sub="malware, exploits, TTPs")
b += box(230, 290, 140, 46, "Victim", fill=NAVY, sub="person, org, asset")
b += t(300, 165, "Event", 13, 800, MINTD) + t(300, 182, "meta-features: timestamp, phase,", 8.6, 500, GREY) + t(300, 194, "result, direction, methodology", 8.6, 500, GREY)
b += t(300, 358, "Analytic pivoting: from one known vertex, discover the others (e.g., C2 IP → other victims).", 10, 500, GREY, italic=True)
svg("diamond", 600, 368, b)

# 13 PKI chain
b = box(250, 15, 220, 62, "Root CA", sub="self-signed · offline · in trust store", fill=NAVY)
b += box(250, 115, 220, 62, "Intermediate CA", sub="signed by root · issues leaf certs", fill=NAVY2)
b += box(250, 215, 220, 62, "Leaf (end-entity) cert", sub="CN/SAN: www.example.com", fill=MINTD)
b += line(360, 77, 360, 113) + line(360, 177, 360, 213)
b += t(375, 100, "signs", 9.5, 600, GREY, "start") + t(375, 200, "signs", 9.5, 600, GREY, "start")
b += box(510, 205, 200, 82, "Browser validates:", fill=MIST, color=NAVY, size=10.5, stroke="#D5DEE9",
         sub="signature chain to trusted root\nname matches SAN · within validity\nnot revoked (CRL / OCSP)\nkey usage / EKU permit TLS server", subsize=8.6)
b += box(20, 205, 200, 82, "Leaf contains:", fill=MIST, color=NAVY, size=10.5, stroke="#D5DEE9",
         sub="subject · issuer · serial · validity\nsubject PUBLIC key · extensions\nissuer's digital signature\n(never the private key)", subsize=8.6)
svg("pki", 730, 295, b)

# 14 TLS 1.3 handshake
b = box(40, 10, 130, 34, "Client", fill=NAVY) + box(500, 10, 130, 34, "Server", fill=NAVY)
b += line(105, 44, 105, 300, GREY, 1.2, None, "4 3") + line(565, 44, 565, 300, GREY, 1.2, None, "4 3")
m = [(65, "ClientHello: versions, cipher suites, key_share (ECDHE), SNI", True, NAVY2),
     (115, "ServerHello: chosen suite + key_share", False, NAVY2),
     (150, "{EncryptedExtensions, Certificate, CertificateVerify, Finished}", False, MINTD),
     (200, "{Finished}", True, MINTD), (245, "application data — AES-GCM / ChaCha20-Poly1305", True, MINTD)]
for y, lbl, r, col in m:
    mk = "arm" if col == MINTD else "ar"
    b += (line(107, y, 562, y + 14, col, 1.7, mk) if r else line(563, y, 108, y + 14, col, 1.7, mk)) + t(335, y + 2, lbl, 9.8, 650, col)
b += t(335, 290, "{ } = encrypted. Asymmetric crypto authenticates and agrees keys; symmetric crypto protects the data.", 9.5, 500, GREY, italic=True)
b += t(335, 308, "TLS 1.3: 1-RTT, forward secrecy mandatory (ephemeral (EC)DHE), RSA key transport removed.", 9.5, 600, NAVY2)
svg("tls", 670, 318, b)

# 15 Detection workflow
st = [("Alert", "SIEM / IDS / EDR"), ("Triage", "validate, TP/FP?\nseverity, scope"), ("Investigate", "5-tuple, host logs,\nPCAP, timeline"), ("Classify", "incident? category,\nkill-chain phase"), ("Respond", "contain, eradicate,\nrecover"), ("Improve", "tune rules,\nlessons learned")]
b = ""
for i, (s, d) in enumerate(st):
    x = 10 + i * 125
    b += box(x, 20, 112, 78, s, fill=NAVY if i < 4 else MINTD, size=12.5, sub=d, subsize=8.6)
    if i < 5:
        b += line(x + 112, 59, x + 123, 59)
b += f'<path d="M 690 100 C 690 140, 66 140, 66 102" fill="none" stroke="{GREY}" stroke-dasharray="5 4" stroke-width="1.5" marker-end="url(#ar)"/>'
b += t(378, 148, "feedback: tuning reduces false positives and closes detection gaps", 9.5, 600, GREY)
svg("workflow", 760, 156, b)

# 16 Order of volatility
items = [("CPU registers, cache", 1.0), ("Routing / ARP table, process table, kernel stats, RAM", .88), ("Temporary file systems, swap", .74),
         ("Disk (non-volatile storage)", .6), ("Remote logging & monitoring data", .46), ("Physical configuration, network topology", .34), ("Archival media / backups", .22)]
b = t(20, 18, "Collect from most volatile to least volatile (RFC 3227 / NIST SP 800-86)", 11, 800, NAVY, "start")
for i, (n, w) in enumerate(items):
    y = 30 + i * 32
    W = 680 * w
    c = MINTD if i < 3 else (NAVY2 if i < 5 else NAVY)
    b += f'<rect x="20" y="{y}" width="{W}" height="26" rx="4" fill="{c}"/>' + t(32, y + 17, f"{i+1}. {n}", 10.5, 650, "#fff", "start")
b += line(735, 32, 735, 250, GREY, 1.6, "ar") + t(728, 26, "more volatile", 8.5, 700, MINTD, "end") + t(728, 262, "less volatile", 8.5, 700, NAVY, "end")
svg("volatility", 760, 268, b)

# 17 five-tuple
fields = [("Source IP", "10.1.20.57"), ("Source port", "49822"), ("Destination IP", "198.51.100.23"), ("Destination port", "443"), ("Protocol", "TCP (6)")]
b = t(20, 18, "The 5-tuple uniquely identifies a flow (session) at a point in time", 11, 800, NAVY, "start")
for i, (n, v) in enumerate(fields):
    x = 20 + i * 146
    b += box(x, 30, 138, 34, n, fill=NAVY if i % 2 == 0 else NAVY2, size=10.5)
    b += box(x, 66, 138, 30, v, fill=MINTL, color=NAVY, size=11, weight=700, stroke=MINTD)
b += t(20, 120, "Pivot: filter grouped logs (firewall, NetFlow, proxy, DNS) on any element to isolate one host's conversations,", 9.8, 500, INK, "start")
b += t(20, 136, "then correlate by time. NAT changes source IP/port at the boundary — map inside ↔ outside with NAT/translation logs.", 9.8, 500, INK, "start")
svg("fivetuple", 760, 146, b)

# 18 Data types ladder
lv = [("Alert data", "IDS/IPS, AV, SIEM alerts: what fired and why", MINTD), ("Statistical data", "baselines, counts, trends, anomalies", "#3B6EA8"),
      ("Metadata", "data about data: who, when, how much (e.g., email headers, file attributes)", NAVY2),
      ("Transaction data", "request/response records: HTTP, DNS queries/answers, SMTP exchanges", NAVY2),
      ("Session data", "NetFlow/IPFIX: 5-tuple, bytes, packets, start/duration", NAVY), ("Full packet capture", "every byte incl. payload: most detail, most storage", NAVY)]
b = t(20, 16, "Security monitoring data types — from summary to full fidelity", 11, 800, NAVY, "start")
for i, (name, d, c) in enumerate(lv):
    y = 28 + i * 38; w = 170 + i * 30
    b += f'<rect x="20" y="{y}" width="{w}" height="32" rx="4" fill="{c}"/>' + t(32, y + 21, name, 11, 750, "#fff", "start")
    b += t(20 + w + 12, y + 21, d, 9.6, 500, INK, "start")
b += line(745, 30, 745, 250, GREY, 1.5, "ar") + t(738, 262, "more detail, more storage", 8.5, 700, GREY, "end")
svg("datatypes", 760, 268, b)
print("diagrams written:", len(list(OUT.glob('*.svg'))))
