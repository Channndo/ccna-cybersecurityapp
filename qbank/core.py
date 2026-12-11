"""Question bank core. Options are written without letters; the renderer shuffles
(deterministically) and assigns letters, so explanations must never cite option letters."""
BANK = []
DOMAINS = {1: "1.0 Security Concepts", 2: "2.0 Security Monitoring", 3: "3.0 Host-Based Analysis",
           4: "4.0 Network Intrusion Analysis", 5: "5.0 Security Policies and Procedures"}
LEVEL = {"E": "Foundational", "M": "Intermediate", "H": "Advanced"}

def Q(d, o, lv, t, s, c, w, x, k, code=None):
    """d domain, o objective, lv E/M/H, t type label, s stem, c list of (correct option, why right),
    w list of (wrong option, why wrong), x overall explanation, k concept tested, code optional exhibit."""
    if isinstance(c, tuple):
        c = [c]
    BANK.append(dict(d=d, o=o, lv=lv, t=t, s=s, c=c, w=w, x=x, k=k, code=code))
