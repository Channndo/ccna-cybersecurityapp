"""Cisco NetAcad CyberOps Associate 1.0 Final Exam — personal answer bank (source of truth).

Run:  python3 data-src/cyberops_bank.py   ->  writes cyberops.json beside index.html

RULES FOR EDITING
- `recorded` is Chan's answer exactly as he logged it. Never change it to match another source.
- `original` holds the real exam wording and choices. It stays None until recovered from his own
  screenshots/records. No entry has its original wording yet.
- `needs_recovery` is True where the recorded answer itself can't be used without the source
  (option numbers only, letter orders, or missing). Set it False once recovered.
- `practice` items are written for this study guide FROM the recorded answer. They are labeled in the
  app as "practice item, not original exam wording". Their distractors are authored, not recovered.
- answer_source: screenshot-confirmed | previously-recorded | third-party-reference | inferred | unverified
- verification: concept-verified (the recorded answer is technically correct per authoritative refs)
                verified-with-caveat (correct for the exam, but see note)
                cannot-verify (question unknown; answer cannot be checked)
"""
import json, pathlib

TOPICS = ["Networking fundamentals", "TCP/IP and OSI", "IPv4 and IPv6", "Network protocols", "DNS, DHCP and ARP",
          "Linux administration", "Windows administration", "Network security monitoring", "SIEM and Security Onion",
          "Threat intelligence", "Malware and attack vectors", "Firewalls and IDS/IPS", "Cryptography and digital signatures",
          "Incident response", "NIST frameworks", "Vulnerability management", "Risk management",
          "Access control and authentication"]

REF = {
 "rfc826": "RFC 826 (ARP)", "rfc5424": "RFC 5424 (Syslog)", "rfc8200": "RFC 8200 (IPv6)", "rfc791": "RFC 791 (IPv4)",
 "rfc792": "RFC 792 (ICMP)", "rfc9293": "RFC 9293 (TCP)", "rfc2131": "RFC 2131 (DHCP)", "rfc1035": "RFC 1035 (DNS)",
 "rfc9051": "RFC 9051 (IMAP4rev2)", "rfc8907": "RFC 8907 (TACACS+)", "rfc2865": "RFC 2865 (RADIUS)",
 "rfc4301": "RFC 4301 (IPsec architecture)", "rfc3022": "RFC 3022 (NAT)", "rfc5905": "RFC 5905 (NTP)",
 "fips186": "NIST FIPS 186-5 (Digital Signature Standard, 2023)", "fips198": "NIST FIPS 198-1 (HMAC)",
 "sp80061": "NIST SP 800-61", "csf": "NIST Cybersecurity Framework 2.0", "sp800122": "NIST SP 800-122 (PII)",
 "sp800115": "NIST SP 800-115 (security testing)", "attack": "MITRE ATT&CK", "talos": "Cisco Talos",
 "ieee80211": "IEEE 802.11 (CSMA/CA)", "netacad": "Cisco NetAcad CyberOps Associate 1.0 curriculum terminology",
 "wireshark": "Wireshark documentation", "nft": "netfilter.org (nftables/iptables) documentation",
 "msdocs": "Microsoft Learn: Task Manager", "book": "This study guide (textbook chapter noted)",
}

Q = []
def add(n, title, topic, fmt, recorded, answers, expl, why_not, diff, refs, conf, verification, vnote="",
        option_numbers=None, matching=None, needs_recovery=None, practice=None, related=None, discrepancy=None, label=None):
    Q.append(dict(n=n, label=label or str(n), title=title, topic=topic, format=fmt,
                  original=dict(stem=None, choices=None, complete=False),
                  recorded=recorded, option_numbers=option_numbers, answers=answers, matching=matching,
                  explanation=expl, why_others=why_not, difficulty=diff, sources=[REF[r] for r in refs],
                  confidence=conf, answer_source="previously-recorded",
                  verification=dict(status=verification, note=vnote), needs_recovery=(n <= 16 or n in (20, 24, 26)) if needs_recovery is None else needs_recovery,
                  discrepancy=discrepancy, related=related or [], practice=practice))

def P1(s, o, a, why):  # single/multi-select practice item; a = list of correct indices
    return dict(type="multi" if len(a) > 1 else "single", s=s, o=o, a=a, why=why)
def PM(s, pairs, extra=None):  # matching practice item: pairs [(left, right)]; extra = decoy right-hand items
    return dict(type="match", s=s, pairs=[dict(l=l, r=r) for l, r in pairs], decoys=extra or [])

NO_CHOICES = "Original answer choices were not recorded, so the specific distractors can't be explained. Typical wrong answers for this concept are covered in the practice item."

# ---------------------------------------------------------------- Questions 1–16 (option numbers only)
add(1, "Subnet for a /26 host", "IPv4 and IPv6", "single",
    "Option 1 — 192.168.1.64 /26, subnet mask 255.255.255.192.", ["192.168.1.64/26 (mask 255.255.255.192)"],
    "A /26 has 26 network bits: mask 255.255.255.192, block size 64, so subnets start at .0, .64, .128, .192. A host from .65 to .126 belongs to 192.168.1.64/26 (broadcast .127, 62 usable hosts).",
    NO_CHOICES, "Intermediate", ["rfc791", "book"], "high", "concept-verified",
    "The recorded network/mask pair is internally consistent. Whether it matches the question's host address can't be checked without the stem.",
    option_numbers=[1],
    practice=P1("A host has address 192.168.1.100 with a /26 prefix. Which subnet does it belong to?",
                ["192.168.1.64/26, mask 255.255.255.192", "192.168.1.96/26, mask 255.255.255.224", "192.168.1.0/26, mask 255.255.255.192", "192.168.1.64/27, mask 255.255.255.224"], [0],
                ["Correct: /26 blocks of 64 → .64–.127 contains .100.", "/26 cannot start at .96 (not a multiple of 64), and .224 is a /27 mask.", ".0/26 spans only .0–.63.", "A /27 would be .96/27 for .100; mask and prefix here don't fit the question."]))
add(2, "ARP", "DNS, DHCP and ARP", "multi", "Options 3 and 4 — ARP.", ["Option 3", "Option 4"],
    "ARP resolves a known IPv4 address to an unknown MAC address on the local segment: the requester broadcasts, the owner of the IP replies by unicast. Hosts cache results in the ARP table. ARP has no authentication, which enables ARP spoofing.",
    NO_CHOICES, "Foundational", ["rfc826", "book"], "medium", "cannot-verify",
    "Only option numbers were recorded. Q17 and Q51 record ARP statements that may correspond to these two options.", option_numbers=[3, 4],
    related=[17, 51],
    practice=P1("Which TWO statements about ARP are true? (Choose two.)",
                ["A host sends an ARP request as a broadcast when it knows the destination IPv4 address but not its MAC address.", "The device that owns the requested IPv4 address sends an ARP reply.", "ARP resolves domain names to IPv4 addresses.", "ARP requests are routed to remote networks so the remote host can reply.", "ARP replies are authenticated, which prevents spoofing."], [0, 1],
                ["Correct.", "Correct.", "That is DNS.", "ARP stays on the local segment; for remote hosts you ARP for the default gateway.", "ARP has no authentication; that's why ARP poisoning works."]))
add(3, "Virus characteristics", "Malware and attack vectors", "multi", "Options 2 and 3 — Virus characteristics.", ["Option 2", "Option 3"],
    "A virus attaches itself to a host file or program and needs a user or host action (running the program, opening the file) to execute and spread. Contrast: a worm self-propagates across the network; a trojan masquerades as legitimate software.",
    NO_CHOICES, "Foundational", ["netacad", "book"], "medium", "cannot-verify", "Only option numbers were recorded.", option_numbers=[2, 3],
    practice=P1("Which TWO characteristics describe a computer virus? (Choose two.)",
                ["It attaches to a host file or program.", "It requires a user or host action to activate.", "It replicates across networks on its own by exploiting vulnerabilities.", "It disguises itself as a legitimate application to trick users.", "It only runs in memory and never touches disk."], [0, 1],
                ["Correct.", "Correct.", "That describes a worm.", "That describes a trojan horse.", "That describes fileless malware, not viruses as a class."]))
add(4, "IPv6", "IPv4 and IPv6", "multi", "Options 1 and 2 — IPv6.", ["Option 1", "Option 2"],
    "IPv6 uses 128-bit addresses, a fixed 40-byte header, no header checksum, no broadcast (multicast instead), Neighbor Discovery instead of ARP, and only the source host fragments.",
    NO_CHOICES, "Intermediate", ["rfc8200", "book"], "medium", "cannot-verify", "Only option numbers were recorded.", option_numbers=[1, 2],
    practice=P1("Which TWO statements about IPv6 are true? (Choose two.)",
                ["IPv6 addresses are 128 bits long.", "IPv6 uses Neighbor Discovery (ICMPv6) instead of ARP.", "IPv6 uses broadcast to reach all hosts on a link.", "Routers fragment IPv6 packets that exceed the link MTU.", "The IPv6 header includes a header checksum."], [0, 1],
                ["Correct.", "Correct.", "IPv6 has no broadcast; it uses multicast.", "Only the source fragments in IPv6.", "IPv6 removed the header checksum."]))
add(5, "Syslog", "Network security monitoring", "multi", "Options 1, 3 and 6 — Syslog.", ["Option 1", "Option 3", "Option 6"],
    "Syslog (RFC 5424) is the standard for sending device and system log messages to a central server, traditionally over UDP 514. Each message carries a facility and a severity level from 0 (emergency) to 7 (debug). Cisco devices send syslog to collectors and SIEMs.",
    NO_CHOICES, "Intermediate", ["rfc5424", "book"], "medium", "cannot-verify", "Only option numbers were recorded. Q42 records 'Syslog → uses UDP port 514'.", option_numbers=[1, 3, 6],
    related=[42],
    practice=P1("Which THREE statements about syslog are true? (Choose three.)",
                ["It commonly sends messages to a server on UDP port 514.", "Each message has a severity level from 0 to 7.", "It lets devices send event messages to a central collector.", "Severity level 7 is the most critical.", "It encrypts all messages by default.", "It is used to synchronize device clocks."], [0, 1, 2],
                ["Correct.", "Correct.", "Correct.", "0 (emergency) is most critical; 7 is debug.", "Classic syslog is cleartext; TLS (port 6514) must be configured.", "That is NTP."]))
add(6, "IPsec tunnel", "Networking fundamentals", "single", "Option 1 — IPsec tunnel.", ["Option 1: IPsec tunnel"],
    "IPsec in tunnel mode encrypts and authenticates the entire original IP packet and adds a new IP header, creating a secure tunnel between sites or between a client and a VPN gateway. ESP (IP protocol 50) provides confidentiality; IKE (UDP 500) negotiates keys.",
    NO_CHOICES, "Intermediate", ["rfc4301", "book"], "medium", "cannot-verify", "Only the option number and its label were recorded.", option_numbers=[1],
    practice=P1("A company needs to securely connect a branch office network to headquarters over the internet, encrypting all traffic between the sites. What should it use?",
                ["A site-to-site IPsec VPN tunnel", "A GRE tunnel without encryption", "SNMPv2c", "A VLAN trunk"], [0],
                ["Correct.", "GRE encapsulates but does not encrypt.", "SNMP is device management, not site connectivity.", "VLAN trunks don't cross the internet or encrypt."]))
add(7, "TACACS+ / RADIUS", "Access control and authentication", "multi", "Options 2 and 5 — TACACS+/RADIUS.", ["Option 2", "Option 5"],
    "TACACS+ uses TCP 49, encrypts the entire payload, and separates authentication, authorization, and accounting. RADIUS uses UDP 1812/1813, encrypts only the password, and combines authentication and authorization.",
    NO_CHOICES, "Intermediate", ["rfc8907", "rfc2865", "book"], "medium", "cannot-verify", "Only option numbers were recorded. Q40 records TACACS+ features.", option_numbers=[2, 5],
    related=[9, 40],
    practice=P1("Which TWO statements correctly compare TACACS+ and RADIUS? (Choose two.)",
                ["TACACS+ encrypts the entire body of the packet; RADIUS encrypts only the password.", "RADIUS combines authentication and authorization; TACACS+ separates them.", "RADIUS uses TCP port 49.", "TACACS+ uses UDP ports 1812 and 1813.", "Both protocols send passwords in cleartext."], [0, 1],
                ["Correct.", "Correct.", "TCP 49 is TACACS+.", "UDP 1812/1813 are RADIUS.", "Both protect the password at minimum."]))
add(8, "Digital signatures", "Cryptography and digital signatures", "multi", "Options 2 and 4 — Digital signatures.", ["Option 2", "Option 4"],
    "A digital signature is created with the signer's private key over a hash of the message and verified with the signer's public key. It provides data integrity, source authentication, and nonrepudiation.",
    NO_CHOICES, "Intermediate", ["fips186", "book"], "medium", "cannot-verify", "Only option numbers were recorded. Q57 records the three properties.", option_numbers=[2, 4],
    related=[26, 41, 57],
    practice=P1("Which TWO statements about digital signatures are true? (Choose two.)",
                ["The sender signs with their own private key.", "The recipient verifies with the sender's public key.", "The sender signs with the recipient's public key.", "Digital signatures encrypt the message for confidentiality.", "A shared symmetric key is used to sign."], [0, 1],
                ["Correct.", "Correct.", "Encrypting with the recipient's public key is for confidentiality, not signing.", "Signatures don't provide confidentiality by themselves.", "That describes an HMAC, which can't provide nonrepudiation."]))
add(9, "RADIUS", "Access control and authentication", "multi", "Options 3 and 4 — RADIUS.", ["Option 3", "Option 4"],
    "RADIUS is an open-standard AAA protocol (RFC 2865/2866) using UDP 1812 (authentication) and 1813 (accounting). It combines authentication and authorization and encrypts only the user password. It is widely used for 802.1X, VPN, and wireless network access.",
    NO_CHOICES, "Intermediate", ["rfc2865", "book"], "medium", "cannot-verify", "Only option numbers were recorded.", option_numbers=[3, 4],
    related=[7, 40],
    practice=P1("Which TWO are characteristics of RADIUS? (Choose two.)",
                ["It uses UDP ports 1812 and 1813.", "It combines authentication and authorization.", "It uses TCP port 49.", "It encrypts the entire packet body.", "It is a Cisco-proprietary protocol."], [0, 1],
                ["Correct.", "Correct.", "That's TACACS+.", "RADIUS encrypts only the password.", "RADIUS is an open IETF standard."]))
add(10, "Peer-to-peer", "Networking fundamentals", "single", "Option 3 — Peer-to-peer.", ["Option 3: Peer-to-peer"],
    "In a peer-to-peer network, each device can act as both client and server, sharing resources without a dedicated server. It's simple and cheap for small networks but hard to secure, scale, and administer centrally.",
    NO_CHOICES, "Foundational", ["netacad"], "medium", "cannot-verify", "Only the option number and label were recorded.", option_numbers=[3],
    practice=P1("In which network model can every device act as both a client and a server, with no dedicated server?",
                ["Peer-to-peer", "Client/server", "Three-tier", "Spine-leaf"], [0],
                ["Correct.", "Client/server uses dedicated servers.", "Three-tier is a campus design model.", "Spine-leaf is a data-center topology."]))
add(11, "DNS / DHCP", "DNS, DHCP and ARP", "multi", "Options 1 and 5 — DNS/DHCP.", ["Option 1", "Option 5"],
    "DNS resolves names to IP addresses (UDP/TCP 53). DHCP automatically assigns IP address, mask, gateway, and DNS server settings using DORA (Discover, Offer, Request, Acknowledge) on UDP 67/68.",
    NO_CHOICES, "Foundational", ["rfc1035", "rfc2131"], "medium", "cannot-verify", "Only option numbers were recorded.", option_numbers=[1, 5],
    related=[22],
    practice=P1("Which TWO statements are correct? (Choose two.)",
                ["DNS resolves host names to IP addresses.", "DHCP dynamically assigns IP configuration to hosts.", "DHCP resolves MAC addresses from IP addresses.", "DNS assigns default gateways to clients.", "DNS uses only TCP port 80."], [0, 1],
                ["Correct.", "Correct.", "That is ARP.", "DHCP delivers gateway settings.", "DNS uses port 53 (UDP and TCP)."]))
add(12, "Trojan horse", "Malware and attack vectors", "single", "Option 4 — Trojan horse.", ["Option 4: Trojan horse"],
    "A trojan horse is malware disguised as legitimate or desirable software. It relies on the user to install or run it and does not self-replicate.",
    NO_CHOICES, "Foundational", ["netacad", "book"], "medium", "cannot-verify", "Only the option number and label were recorded.", option_numbers=[4],
    practice=P1("A user downloads a free game that also secretly installs a backdoor. Which type of malware is this?",
                ["Trojan horse", "Worm", "Virus", "Ransomware"], [0],
                ["Correct: malicious code hidden inside legitimate-looking software.", "Worms self-propagate across networks.", "Viruses attach to host files and spread when they run.", "Ransomware encrypts data for payment."]))
add(13, "/20 subnet mask", "IPv4 and IPv6", "single", "Option 3 — 255.255.240.0 (/20).", ["255.255.240.0 (/20)"],
    "/20 = 8 + 8 + 4 network bits, so the third octet is 11110000 = 240. A /20 holds 2^12 − 2 = 4,094 usable hosts.",
    NO_CHOICES, "Intermediate", ["rfc791", "book"], "high", "concept-verified", "The mask and prefix length are equivalent; the question it answered can't be checked.", option_numbers=[3],
    practice=P1("Which subnet mask is equivalent to a /20 prefix?", ["255.255.240.0", "255.255.248.0", "255.255.224.0", "255.255.255.240"], [0],
                ["Correct.", "That is /21.", "That is /19.", "That is /28."]))
add(14, "TTL reaches zero", "TCP/IP and OSI", "single", "Option 3 — TTL reaches zero.", ["TTL reaches zero"],
    "Each router decrements the IPv4 TTL by 1. When it reaches zero, the router discards the packet and sends ICMP Time Exceeded (type 11) to the source. This prevents routing loops from circulating packets forever and is how traceroute maps paths.",
    NO_CHOICES, "Foundational", ["rfc791", "rfc792"], "high", "concept-verified", "", option_numbers=[3],
    practice=P1("When does a router discard an IPv4 packet and send an ICMP Time Exceeded message to the source?",
                ["When the TTL reaches zero", "When the destination port is closed", "When the packet is larger than 64 bytes", "When the checksum is correct"], [0],
                ["Correct.", "A closed UDP port triggers ICMP Port Unreachable (type 3, code 3).", "Size alone doesn't trigger Time Exceeded.", "A correct checksum means the packet is valid."]))
add(15, "Destination port", "TCP/IP and OSI", "single", "Option 1 — Destination port.", ["Destination port"],
    "The destination port in the TCP or UDP header tells the receiving host which application or service should receive the segment (for example 443 for HTTPS). Together with IP addresses and protocol it forms the 5-tuple.",
    NO_CHOICES, "Foundational", ["rfc9293", "book"], "high", "concept-verified", "", option_numbers=[1],
    practice=P1("Which transport-layer header field identifies the application service on the receiving host?",
                ["Destination port", "Source port", "Sequence number", "Window size"], [0],
                ["Correct.", "The source port identifies the sending application's session.", "Sequence numbers order bytes.", "Window size controls flow."]))
add(16, "Missing", "Networking fundamentals", "unknown", None, [],
    "", "", "Unknown", [], "none", "cannot-verify", "No answer was recorded for this question. Nothing has been filled in.", option_numbers=None)

# ---------------------------------------------------------------- Questions 17–41
add(17, "ARP request and reply", "DNS, DHCP and ARP", "multi",
    "ARP broadcasts when the destination IP is known but the MAC address is unknown; the destination device responds with an ARP reply.",
    ["A host sends an ARP broadcast when it knows the destination IP but not the MAC address.", "The device with the destination IPv4 address responds with an ARP reply."],
    "Matches RFC 826 behavior: requests are Layer 2 broadcasts (ff:ff:ff:ff:ff:ff); the reply is unicast from the owner of the IP.",
    NO_CHOICES, "Foundational", ["rfc826"], "high", "concept-verified", "", related=[2, 51],
    discrepancy="Q51 records the same two statements. Either the exam repeated the question or the record duplicates one entry. Both are kept; practice uses Q51's item only once.",
    practice=None)
add(18, "Wireshark: packet capture", "Network security monitoring", "single", "Wireshark — packet capture and PCAP files.", ["Wireshark"],
    "Wireshark is a packet analyzer that captures live traffic and opens/saves PCAP/PCAPNG files, decoding protocols layer by layer for analysis.",
    NO_CHOICES, "Foundational", ["wireshark"], "high", "concept-verified", "",
    related=[31],
    practice=P1("Which tool captures network traffic and saves it as PCAP files for protocol analysis?", ["Wireshark", "Nmap", "Snort in alert-only mode", "Netstat"], [0],
                ["Correct.", "Nmap scans for hosts and ports.", "Snort can log packets but is primarily an IDS; Wireshark is the capture-and-analysis tool.", "Netstat lists local connections, not packet contents."]))
add(19, "Sliding window", "TCP/IP and OSI", "single", "Sliding window — TCP flow control.", ["Sliding window (TCP flow control)"],
    "TCP flow control uses the receiver's advertised window size: the sender may have only that many unacknowledged bytes in flight, and the window 'slides' forward as acknowledgments arrive. This prevents a fast sender from overwhelming a slow receiver.",
    NO_CHOICES, "Intermediate", ["rfc9293"], "high", "concept-verified",
    "Don't confuse with sliding-window anomaly detection (a SIEM technique) from the 200-201 blueprint.",
    practice=P1("Which TCP mechanism lets the receiver control how much data the sender transmits before waiting for an acknowledgment?",
                ["Sliding window", "Three-way handshake", "Sequence number randomization", "Urgent pointer"], [0],
                ["Correct.", "The handshake establishes the session.", "Randomization defends against hijacking.", "The urgent pointer marks priority data."]))
add(20, "Dynamic NAT matching", "Networking fundamentals", "match", "Dynamic NAT matching order: C, A, E, B, D.", ["C, A, E, B, D"],
    "Dynamic NAT maps inside local addresses to a pool of inside global addresses. The recorded sequence is a letter order for a matching/ordering item whose items weren't recorded.",
    "Items unknown.", "Intermediate", ["rfc3022"], "low", "cannot-verify",
    "The letter order can't be interpreted or checked without the original items.", matching=None,
    practice=PM("Match each NAT term to its meaning.", [("Inside local", "The private address of the internal host"), ("Inside global", "The public address the internal host appears as"), ("Outside global", "The real public address of the external host"), ("Dynamic NAT", "Maps inside addresses to a pool of public addresses")], ["Maps many hosts to one address using ports"]))
add(21, "IMAP", "Network protocols", "single", "IMAP — maintains email on the server and synchronizes across devices.", ["IMAP"],
    "IMAP (TCP 143, 993 with TLS) keeps mail on the server and synchronizes folders and read state across devices. POP3 typically downloads and deletes; SMTP sends.",
    NO_CHOICES, "Foundational", ["rfc9051", "book"], "high", "concept-verified", "",
    practice=P1("Which protocol keeps email on the server and synchronizes it across multiple devices?", ["IMAP", "POP3", "SMTP", "SNMP"], [0],
                ["Correct.", "POP3 usually downloads mail and removes it from the server.", "SMTP sends mail.", "SNMP manages network devices."]))
add(22, "DHCP efficiency", "DNS, DHCP and ARP", "single", "DHCP — more efficient than manually assigning IP addresses.", ["DHCP"],
    "DHCP automates IP configuration (address, mask, gateway, DNS, lease), reducing errors and administrative work compared with static assignment. Security relevance: DHCP logs map IPs to MACs over time; rogue DHCP servers are an attack (mitigated by DHCP snooping).",
    NO_CHOICES, "Foundational", ["rfc2131"], "high", "concept-verified", "", related=[11],
    practice=P1("Why do most networks use DHCP rather than static addressing for end devices?",
                ["It automatically assigns IP configuration, which is more efficient and less error-prone.", "It encrypts IP addresses.", "It prevents ARP spoofing.", "It translates private addresses to public ones."], [0],
                ["Correct.", "DHCP doesn't encrypt anything.", "Dynamic ARP Inspection (with DHCP snooping) does that.", "That's NAT."]))
add(23, "CSMA/CA", "Networking fundamentals", "single", "CSMA/CA — helps prevent collisions.", ["CSMA/CA"],
    "Wi-Fi (802.11) uses Carrier Sense Multiple Access with Collision Avoidance: a station listens before transmitting and waits a random backoff, avoiding collisions it cannot detect on radio. Wired half-duplex Ethernet used CSMA/CD (collision detection).",
    NO_CHOICES, "Foundational", ["ieee80211"], "high", "concept-verified", "",
    practice=P1("Which access method do wireless LANs use to help avoid collisions?", ["CSMA/CA", "CSMA/CD", "Token passing", "Full-duplex switching"], [0],
                ["Correct.", "CSMA/CD detects collisions on legacy half-duplex Ethernet.", "Token passing is used by legacy Token Ring.", "Full-duplex wired links have no collisions at all."]))
add(24, "Matching (descriptions missing)", "Networking fundamentals", "match", "Matching: A→2, B→1, C→3. Original descriptions need recovery.", ["A→2", "B→1", "C→3"],
    "", "Items unknown.", "Unknown", [], "low", "cannot-verify", "Mapping recorded without the items it refers to.", matching=None)
add(25, "DMZ traffic", "Firewalls and IDS/IPS", "single", "Option 4 — DMZ-origin traffic selectively permitted outside.", ["Traffic from the DMZ can be selectively permitted to the outside network"],
    "In a three-interface firewall design: inside→DMZ and inside→outside are generally permitted; outside→DMZ is selectively permitted (e.g., to public web servers); DMZ→outside is selectively permitted; DMZ→inside and outside→inside are generally blocked.",
    NO_CHOICES, "Intermediate", ["netacad", "book"], "high", "concept-verified", "Consistent with Cisco's NetAcad description of DMZ traffic flow.", option_numbers=[4],
    practice=P1("In a firewall design with inside, DMZ, and outside interfaces, which traffic flow is typically selectively permitted?",
                ["Traffic originating from the DMZ going to the outside network", "Traffic originating from the outside going to the inside network", "Traffic originating from the DMZ going to the inside network", "All traffic between all zones"], [0],
                ["Correct.", "Outside-to-inside is generally blocked.", "DMZ-to-inside is generally blocked; a compromised DMZ server must not reach internal hosts.", "That defeats the purpose of zones."]))
add(26, "Digital signatures and sensors", "Cryptography and digital signatures", "unknown", "Digital signatures and sensors. Original question wording needs recovery.", ["Digital signatures and sensors"],
    "", "Items unknown.", "Unknown", [], "low", "cannot-verify", "The recorded phrase can't be mapped to a question without the original wording.", related=[8, 57])
add(27, "Indicators of compromise", "Threat intelligence", "multi", "Indicators of compromise: malware-file features; IP addresses of attack servers; changes to end-system software.",
    ["Features of malware files", "IP addresses of servers used in attacks", "Changes made to end-system software"],
    "IOCs are forensic evidence that a system was compromised: file hashes and features, attacker IPs and domains, registry or software changes. Contrast with indicators of attack (IOAs), which describe attacker behavior in progress.",
    NO_CHOICES, "Intermediate", ["attack", "book"], "high", "concept-verified", "",
    practice=P1("Which THREE are examples of indicators of compromise? (Choose three.)",
                ["Features of malware files, such as hashes", "IP addresses of servers used in attacks", "Unauthorized changes to end-system software", "The organization's patch schedule", "The number of employees in IT", "A vendor's product roadmap"], [0, 1, 2],
                ["Correct.", "Correct.", "Correct.", "A schedule is a process, not evidence of compromise.", "Irrelevant to compromise.", "Irrelevant to compromise."]))
add(28, "Testing types (matching)", "Vulnerability management", "match", "Penetration testing → evaluates possible consequences; vulnerability scanning → identifies weaknesses and misconfigurations; network scanning → identifies available resources.",
    ["Penetration testing → evaluates possible consequences", "Vulnerability scanning → identifies weaknesses and misconfigurations", "Network scanning → identifies available resources"],
    "A network scan discovers hosts and services; a vulnerability scan checks them for known weaknesses; a penetration test exploits weaknesses (with authorization) to show real impact.",
    "N/A (matching).", "Intermediate", ["sp800115", "book"], "high", "concept-verified", "",
    matching=[dict(l="Penetration testing", r="Evaluates possible consequences of an attack"), dict(l="Vulnerability scanning", r="Identifies weaknesses and misconfigurations"), dict(l="Network scanning", r="Identifies available network resources")],
    needs_recovery=False,
    practice=PM("Match each security testing type to what it does.", [("Penetration testing", "Evaluates the possible consequences of an attack"), ("Vulnerability scanning", "Identifies weaknesses and misconfigurations"), ("Network scanning", "Identifies available network resources")], ["Records every packet for later analysis"]))
add(29, "Port scanning / buffer overflow", "Malware and attack vectors", "match", "Port scanning identifies listening services. Buffer overflow writes beyond allocated memory.",
    ["Port scanning → identifies listening services", "Buffer overflow → writes beyond allocated memory"],
    "Port scanning (reconnaissance) probes ports to find listening services. A buffer overflow writes more data than a buffer holds, overwriting adjacent memory and potentially hijacking execution.",
    "Remaining items of this matching question were not recorded.", "Intermediate", ["attack", "book"], "medium", "concept-verified",
    "Both recorded pairs are correct. The question likely had more items, which were not recorded.",
    matching=[dict(l="Port scanning", r="Identifies listening services"), dict(l="Buffer overflow", r="Writes data beyond allocated memory")],
    practice=PM("Match each attack technique to its description.", [("Port scanning", "Identifies services listening on a host"), ("Buffer overflow", "Writes data beyond the memory allocated to a buffer"), ("Phishing", "Tricks users with fraudulent messages"), ("SYN flood", "Exhausts connection resources with half-open sessions")]))
add(30, "DDoS", "Malware and attack vectors", "single", "DDoS — distributed denial-of-service attack.", ["DDoS"],
    "A distributed denial-of-service attack uses many sources, usually a botnet, to overwhelm a target's bandwidth, connection tables, or application resources.",
    NO_CHOICES, "Foundational", ["book"], "high", "concept-verified", "",
    practice=P1("Thousands of compromised IoT devices flood a website with traffic until it is unreachable. What type of attack is this?", ["DDoS", "DoS from a single host", "Man-in-the-middle", "SQL injection"], [0],
                ["Correct.", "Many sources make it distributed.", "MITM intercepts traffic rather than flooding.", "SQL injection targets a database."]))
add(31, "Wireshark", "Network security monitoring", "single", "Wireshark.", ["Wireshark"], "See Q18. The recorded answer is the tool name only.",
    NO_CHOICES, "Foundational", ["wireshark"], "medium", "concept-verified", "Tool name only; the specific question isn't recorded.", related=[18])
add(32, "Network TAP and SPAN", "Network security monitoring", "multi", "Network TAP and SPAN — traffic monitoring.", ["Network TAP", "SPAN (port mirroring)"],
    "A network TAP is a passive device that copies all traffic on a link; SPAN is a switch feature that mirrors ports or VLANs to a monitoring port. Both feed IDS sensors and packet capture without being inline.",
    NO_CHOICES, "Intermediate", ["book"], "high", "concept-verified", "",
    practice=P1("Which TWO methods copy network traffic to a monitoring device without placing it inline? (Choose two.)",
                ["Network TAP", "SPAN port mirroring", "Inline IPS", "NAT overload", "Port security"], [0, 1],
                ["Correct.", "Correct.", "An IPS is inline by definition.", "NAT translates addresses.", "Port security limits MAC addresses."]))
add(33, "TCP SYN flood", "Malware and attack vectors", "single", "TCP SYN flood.", ["TCP SYN flood"],
    "A SYN flood sends many SYNs (often with spoofed sources) and never completes the handshake, exhausting the server's half-open connection table. Mitigations: SYN cookies, rate limiting, firewall SYN protection.",
    NO_CHOICES, "Foundational", ["rfc9293", "book"], "high", "concept-verified", "",
    practice=P1("A server's connection table fills with half-open TCP sessions from many spoofed addresses. Which attack is this?", ["TCP SYN flood", "TCP reset attack", "Session hijacking", "Smurf attack"], [0],
                ["Correct.", "A reset attack tears down existing sessions.", "Hijacking takes over an established session.", "Smurf uses ICMP echo to broadcast addresses."]))
add(34, "ICMP mask reply", "Network protocols", "single", "ICMP mask reply.", ["ICMP mask reply"],
    "ICMP address mask request/reply (types 17/18, now deprecated) can reveal a network's subnet mask, helping an attacker map the network. Cisco's curriculum lists it among ICMP messages abused for reconnaissance; modern systems usually don't answer it.",
    NO_CHOICES, "Advanced", ["rfc792", "netacad"], "medium", "verified-with-caveat",
    "Consistent with Cisco's CyberOps terminology. Address mask messages are obsolete in practice (RFC 6918 formally deprecated them), so real-world relevance is low.",
    practice=P1("Which ICMP message type can an attacker use to learn a network's subnet mask during reconnaissance?", ["ICMP address mask reply", "ICMP echo reply", "ICMP time exceeded", "ICMP redirect"], [0],
                ["Correct.", "Echo replies show a host is up, not the mask.", "Time exceeded reveals hops (traceroute), not masks.", "Redirects alter routing; they don't reveal masks."]))
add(35, "SEO poisoning", "Malware and attack vectors", "single", "SEO poisoning — increases traffic to malicious websites.", ["SEO poisoning"],
    "SEO poisoning manipulates search engine rankings so malicious sites appear at the top of results for popular searches, driving victims to malware or phishing pages.",
    NO_CHOICES, "Foundational", ["attack"], "high", "concept-verified", "",
    practice=P1("Attackers manipulate search rankings so a malicious site appears first for trending searches. What is this called?", ["SEO poisoning", "Pharming", "Typosquatting", "Spear phishing"], [0],
                ["Correct.", "Pharming redirects users via DNS or hosts-file manipulation.", "Typosquatting registers misspelled domains.", "Spear phishing targets individuals with tailored messages."]))
add(36, "ARP cache poisoning", "DNS, DHCP and ARP", "single", "ARP cache poisoning.", ["ARP cache poisoning"],
    "An attacker sends forged ARP replies so victims map another host's IP (often the gateway) to the attacker's MAC, enabling man-in-the-middle interception. Mitigation: Dynamic ARP Inspection with DHCP snooping.",
    NO_CHOICES, "Intermediate", ["rfc826", "book"], "high", "concept-verified", "",
    practice=P1("An attacker sends unsolicited ARP replies so hosts send gateway-bound traffic to the attacker's MAC. Which attack is this?", ["ARP cache poisoning", "MAC flooding", "DNS spoofing", "DHCP starvation"], [0],
                ["Correct.", "MAC flooding overflows the switch CAM table.", "DNS spoofing forges name resolution answers.", "DHCP starvation exhausts the address pool."]))
add(37, "Identification and authentication policy", "Access control and authentication", "single", "Identification and authentication policy.", ["Identification and authentication policy"],
    "A company security policy component that specifies who may access network resources and how they are verified (account requirements, authentication methods, password rules).",
    NO_CHOICES, "Intermediate", ["netacad"], "medium", "verified-with-caveat", "Matches NetAcad's list of security policy components; the specific question isn't recorded.",
    practice=P1("Which security policy component specifies the authorized persons who can access network resources and how their identity is verified?",
                ["Identification and authentication policy", "Acceptable use policy", "Incident handling procedures", "Remote access policy"], [0],
                ["Correct.", "The AUP defines acceptable behavior.", "Incident procedures define response steps.", "A remote access policy covers how remote users connect."]))
add(38, "Exploit, risk, vulnerability, threat", "Risk management", "match", "Exploit → mechanism used to compromise an asset; risk → likelihood of undesirable consequences; vulnerability → system weakness; threat → potential danger.",
    ["Exploit → mechanism to compromise an asset", "Risk → likelihood of undesirable consequences", "Vulnerability → weakness in a system", "Threat → potential danger to an asset"],
    "A threat (potential danger) exploits a vulnerability (weakness) using an exploit (mechanism) to harm an asset; risk is the likelihood and impact of that happening.",
    "N/A (matching).", "Foundational", ["book"], "high", "concept-verified", "",
    matching=[dict(l="Exploit", r="Mechanism used to compromise an asset"), dict(l="Risk", r="Likelihood of undesirable consequences"), dict(l="Vulnerability", r="Weakness in a system or design"), dict(l="Threat", r="Potential danger to an asset")],
    needs_recovery=False,
    practice=PM("Match each term to its definition.", [("Exploit", "Mechanism used to compromise an asset"), ("Risk", "Likelihood of undesirable consequences"), ("Vulnerability", "Weakness in a system or design"), ("Threat", "Potential danger to an asset")]))
add(39, "Data integrity", "Cryptography and digital signatures", "single", "Data integrity.", ["Data integrity"],
    "Integrity means data hasn't been altered in an unauthorized or undetected way; hashes, HMACs, and digital signatures provide it.",
    NO_CHOICES, "Foundational", ["book"], "medium", "concept-verified", "Concept only; the specific question isn't recorded.")
add(40, "TACACS+", "Access control and authentication", "multi", "TACACS+: separate authentication and authorization; encrypts communications.",
    ["Separates authentication and authorization", "Encrypts all communication (entire payload)"],
    "TACACS+ (TCP 49) encrypts the entire body of each packet and separates authentication, authorization, and accounting, which enables per-command authorization for device administration.",
    NO_CHOICES, "Intermediate", ["rfc8907", "book"], "high", "concept-verified", "", related=[7, 9],
    practice=P1("Which TWO are features of TACACS+? (Choose two.)", ["Separates authentication and authorization", "Encrypts the entire packet body", "Uses UDP ports 1812/1813", "Encrypts only the password", "Is defined only for wireless networks"], [0, 1],
                ["Correct.", "Correct.", "Those are RADIUS ports.", "That's RADIUS.", "TACACS+ is used for device administration on any network."]))
add(41, "Digital signature algorithms", "Cryptography and digital signatures", "multi", "ECDSA, RSA and DSA — digital signature algorithms.", ["ECDSA", "RSA", "DSA"],
    "RSA, DSA, and ECDSA are digital signature algorithms; RSA can also encrypt. They sign a hash of the message with a private key.",
    NO_CHOICES, "Intermediate", ["fips186"], "high", "verified-with-caveat",
    "Correct for the exam. Since FIPS 186-5 (2023), NIST no longer approves DSA for generating new signatures (verification of old ones only) and added EdDSA. Use RSA, ECDSA, or EdDSA in practice.",
    discrepancy="Currency, not conflict: the exam lists DSA as a current signature algorithm, but NIST FIPS 186-5 (2023) withdrew approval of DSA for new signatures.",
    practice=P1("Which THREE algorithms are used to create digital signatures? (Choose three.)", ["ECDSA", "RSA", "DSA", "AES", "SHA-256", "3DES"], [0, 1, 2],
                ["Correct.", "Correct.", "Correct (legacy; NIST now disallows it for new signatures).", "AES is a symmetric cipher.", "SHA-256 is a hash used within signatures, not a signature algorithm.", "3DES is a deprecated symmetric cipher."]))

# ---------------------------------------------------------------- Questions 42–60
add(42, "Protocol abuse (matching)", "Network protocols", "match", "Syslog → uses UDP port 514 for logging messages; NTP → hierarchical authoritative time sources; DNS → data exfiltration disguised as normal queries; ICMP → network and host discovery.",
    ["Syslog → UDP 514 logging", "NTP → hierarchy of authoritative time sources", "DNS → exfiltration disguised as normal queries", "ICMP → network and host discovery"],
    "Each protocol's security relevance: syslog centralizes logs (UDP 514, spoofable), NTP's stratum hierarchy keeps timestamps correlatable, DNS can be abused for tunneling/exfiltration, and ICMP supports reconnaissance (ping sweeps).",
    "N/A (matching).", "Intermediate", ["rfc5424", "rfc5905", "rfc1035", "rfc792"], "high", "concept-verified", "",
    matching=[dict(l="Syslog", r="Uses UDP port 514 for logging messages"), dict(l="NTP", r="Uses a hierarchy of authoritative time sources"), dict(l="DNS", r="Data exfiltration disguised as normal queries"), dict(l="ICMP", r="Network and host discovery")],
    needs_recovery=False, related=[5],
    practice=PM("Match each protocol to its security-relevant description.", [("Syslog", "Uses UDP port 514 for logging messages"), ("NTP", "Uses a hierarchy of authoritative time sources"), ("DNS", "Can hide data exfiltration in ordinary-looking queries"), ("ICMP", "Used for network and host discovery")], ["Encrypts web sessions on port 443"]))
add(43, "HTTPS port", "Network protocols", "single", "HTTPS → port 443.", ["TCP 443"], "HTTPS (HTTP over TLS) uses TCP 443; HTTP/3 uses QUIC over UDP 443.",
    NO_CHOICES, "Foundational", ["book"], "high", "concept-verified", "",
    practice=P1("Which port does HTTPS use by default?", ["443", "80", "22", "8080"], [0], ["Correct.", "80 is HTTP.", "22 is SSH.", "8080 is a common alternate HTTP port."]))
add(44, "Probabilistic analysis", "Network security monitoring", "multi", "Probabilistic security analysis: random variables create uncertainty about event outcomes; analyzing applications designed to circumvent firewalls.",
    ["Random variables make it difficult to know the outcome of any given event with certainty", "Analyzing applications designed to circumvent firewalls"],
    "Cisco contrasts deterministic analysis (each step of an exploit is known and checked) with probabilistic analysis (statistical techniques estimate the likelihood that an event is malicious, because random variables such as dynamic ports make certainty impossible). Cisco's example of probabilistic analysis is detecting applications that evade firewalls by using dynamic ports.",
    NO_CHOICES, "Advanced", ["netacad"], "medium", "verified-with-caveat",
    "Matches Cisco's NetAcad wording. The 'circumvent firewalls' item is a Cisco-specific example rather than a general definition, so learn it as the course phrases it.",
    practice=P1("Which TWO statements describe probabilistic security analysis? (Choose two.)",
                ["Random variables make it difficult to know the outcome of an event with certainty.", "It is used to analyze applications that evade firewalls with dynamic ports.", "Every step of an attack must be known for detection to succeed.", "It relies only on exact signature matches.", "It produces no false positives."], [0, 1],
                ["Correct.", "Correct (Cisco's example).", "That describes deterministic analysis.", "That's signature-based detection.", "Statistical methods always carry some false positives."]))
add(45, "ICMP threats", "Network protocols", "multi", "ICMP security threats: collecting information about a network; providing a conduit for DoS attacks.",
    ["Information gathering/reconnaissance about a network", "A conduit for DoS attacks"],
    "ICMP enables reconnaissance (ping sweeps, traceroute, mask replies) and DoS (ping floods, Smurf amplification), and can carry covert tunnels. That's why ICMP is filtered selectively rather than blocked wholesale.",
    NO_CHOICES, "Intermediate", ["rfc792", "book"], "high", "concept-verified", "", related=[34, 47],
    practice=P1("Which TWO security threats does ICMP present? (Choose two.)", ["Gathering information about a network", "Serving as a conduit for DoS attacks", "Encrypting malware traffic", "Assigning rogue IP addresses", "Cracking password hashes"], [0, 1],
                ["Correct.", "Correct.", "ICMP doesn't encrypt.", "That's rogue DHCP.", "ICMP has nothing to do with hash cracking."]))
add(46, "PII examples", "Risk management", "multi", "Personally identifiable information: vehicle identification number; Facebook photographs.",
    ["Vehicle identification number (VIN)", "Facebook photographs"],
    "PII is any information that can identify a specific person, alone or combined with other data (NIST SP 800-122). Photos of a person identify them directly; a VIN links to a registered owner through vehicle records.",
    NO_CHOICES, "Intermediate", ["sp800122", "netacad"], "medium", "verified-with-caveat",
    "Matches Cisco's course answer. Whether a VIN is PII depends on context (it's linkable to an owner, so many privacy frameworks treat it as PII).",
    practice=P1("Which TWO items are examples of personally identifiable information? (Choose two.)", ["A vehicle identification number linked to a registered owner", "Photos of a person posted on social media", "A company's public stock ticker", "The default gateway address of a LAN", "An anonymized, aggregated sales total"], [0, 1],
                ["Correct.", "Correct.", "Identifies a company, not a person.", "Network configuration, not personal data.", "Aggregated and anonymized data can't identify a person."]))
add(47, "Smurf attack", "Malware and attack vectors", "multi", "Smurf attack: reflection; amplification.", ["Reflection", "Amplification"],
    "A Smurf attack sends ICMP echo requests with the victim's spoofed source address to a network's broadcast address; every host replies to the victim (reflection), multiplying traffic (amplification). Modern routers block directed broadcasts by default.",
    NO_CHOICES, "Intermediate", ["rfc792", "book"], "high", "concept-verified", "",
    practice=P1("Which TWO techniques does a Smurf attack use? (Choose two.)", ["Reflection", "Amplification", "SQL injection", "ARP poisoning", "Privilege escalation"], [0, 1],
                ["Correct.", "Correct.", "Web attack.", "Layer 2 MITM.", "Post-compromise technique."]))
add(48, "Five nines", "Risk management", "single", "99.999% uptime → approximately 5 minutes of downtime per year.", ["About 5 minutes per year"],
    "0.001% of a year: 525,600 min × 0.00001 ≈ 5.26 minutes of downtime per year.",
    NO_CHOICES, "Intermediate", ["book"], "high", "concept-verified", "",
    practice=P1("A system with 99.999% availability may be down for roughly how long per year?", ["About 5 minutes", "About 53 minutes", "About 8.8 hours", "About 3.7 days"], [0],
                ["Correct (≈5.26 min).", "That's 99.99%.", "That's 99.9%.", "That's 99%."]))
add(49, "Domain shadowing sequence", "Malware and attack vectors", "order", "Step 1 website compromised; step 2 HTTP 302 cushioning; step 3 domain shadowing; step 4 exploit-kit landing page created; step 5 malware spread through its payload.",
    ["1 Website compromised", "2 HTTP 302 cushioning", "3 Domain shadowing", "4 Exploit-kit landing page", "5 Malware spread via payload"],
    "This sequence comes from Cisco Talos research on exploit kits such as Angler: a legitimate site is compromised, HTTP 302 redirects ('cushioning') chain the victim through hops, attackers use subdomains of hijacked legitimate domains (domain shadowing) to host the exploit-kit landing page, which then delivers the payload.",
    "N/A (ordering).", "Advanced", ["talos", "netacad"], "high", "concept-verified", "",
    matching=[dict(l="Website is compromised", r="Step 1"), dict(l="HTTP 302 cushioning is used", r="Step 2"), dict(l="Domain shadowing is used", r="Step 3"), dict(l="Exploit-kit landing page is created", r="Step 4"), dict(l="Malware is spread through its payload", r="Step 5")],
    needs_recovery=False,
    practice=PM("Put the exploit-kit attack steps in order.", [("Website is compromised", "Step 1"), ("HTTP 302 cushioning is used", "Step 2"), ("Domain shadowing is used", "Step 3"), ("Exploit-kit landing page is created", "Step 4"), ("Malware is spread through its payload", "Step 5")]))
add(50, "Threat actor", "Threat intelligence", "single", "A threat actor attempts to cause harm to an individual or organization.", ["A threat actor"],
    "A threat actor is the person or group responsible for an incident or attempting harm: nation-states, criminals, hacktivists, insiders, script kiddies.",
    NO_CHOICES, "Foundational", ["book"], "high", "concept-verified", "",
    practice=P1("What term describes an individual or group that attempts to cause harm to an organization?", ["Threat actor", "Vulnerability", "Exploit", "Asset"], [0],
                ["Correct.", "A vulnerability is a weakness.", "An exploit is the mechanism.", "An asset is what's being protected."]))
add(51, "ARP request and reply (repeat)", "DNS, DHCP and ARP", "multi", "ARP: a host generates an ARP broadcast when it knows the destination IP but not the MAC address; a device with the requested destination IPv4 address responds with an ARP reply.",
    ["Host sends an ARP broadcast when it knows the destination IP but not the MAC", "Device with the requested IPv4 address responds with an ARP reply"],
    "Same content as Q17 (see there).", NO_CHOICES, "Foundational", ["rfc826"], "high", "concept-verified", "", related=[2, 17],
    discrepancy="Duplicate of Q17's recorded answer.",
    practice=P1("Which TWO statements describe ARP operation? (Choose two.)",
                ["A host broadcasts an ARP request when it knows the destination IPv4 address but not the MAC address.", "The device with the requested IPv4 address sends an ARP reply.", "ARP requests are sent to the DNS server.", "Routers forward ARP broadcasts between subnets.", "ARP replies always go to the broadcast address."], [0, 1],
                ["Correct.", "Correct.", "ARP has no relationship to DNS.", "Routers don't forward broadcasts.", "ARP replies are unicast to the requester."]))
add(52, "Cisco Talos rule sets", "Threat intelligence", "multi", "Cisco Talos maintains rule sets for: Snort; ClamAV; SpamCop.", ["Snort", "ClamAV", "SpamCop"],
    "Cisco Talos maintains the Snort IDS/IPS rule sets, the ClamAV open-source antivirus signatures, and the SpamCop spam-reporting/blocklist service.",
    NO_CHOICES, "Intermediate", ["talos", "netacad"], "high", "concept-verified", "",
    practice=P1("Cisco Talos maintains security rule sets for which THREE open-source or community tools? (Choose three.)", ["Snort", "ClamAV", "SpamCop", "Nmap", "Wireshark", "Metasploit"], [0, 1, 2],
                ["Correct.", "Correct.", "Correct.", "Nmap is maintained by the Nmap Project.", "Wireshark is maintained by the Wireshark Foundation.", "Metasploit is maintained by Rapid7."]))
add(53, "Threat Intelligence Platform", "Threat intelligence", "multi", "TIP: aggregates threat intelligence data in one place; presents it in a comprehensive and usable format.",
    ["Centralizes/aggregates threat intelligence data", "Presents it in a comprehensive, usable format"],
    "A Threat Intelligence Platform collects feeds from many sources (commercial, open-source, ISACs), normalizes and deduplicates them, and presents usable intelligence for SIEM, SOAR, and analysts.",
    NO_CHOICES, "Intermediate", ["netacad"], "high", "concept-verified", "",
    practice=P1("Which TWO describe a Threat Intelligence Platform? (Choose two.)", ["It aggregates threat data from many sources in one place.", "It presents threat intelligence in a comprehensive, usable format.", "It replaces the need for a firewall.", "It only stores packet captures.", "It is a type of malware."], [0, 1],
                ["Correct.", "Correct.", "A TIP informs controls; it doesn't replace them.", "That's a capture appliance.", "No."]))
add(54, "NIST CSF: Protect", "NIST frameworks", "single", "NIST Cybersecurity Framework → Protect.", ["Protect"],
    "Protect covers safeguards that ensure delivery of critical services: identity and access management, awareness training, data security, platform security, technology resilience. CSF 2.0 Functions: Govern, Identify, Protect, Detect, Respond, Recover.",
    NO_CHOICES, "Intermediate", ["csf"], "medium", "cannot-verify",
    "The Function name is recorded but not the activity it answered. Note: the course used CSF 1.1 (five Functions); CSF 2.0 (2024) added Govern.",
    practice=P1("Which NIST CSF Function covers safeguards such as access control, awareness training, and data security?", ["Protect", "Identify", "Detect", "Recover"], [0],
                ["Correct.", "Identify covers asset and risk understanding.", "Detect covers monitoring and discovery of events.", "Recover covers restoring capabilities after an incident."]))
add(55, "Linux firewalls (matching)", "Linux administration", "match", "nftables → simple VM in the Linux kernel executes rules and inspects packets; TCP Wrappers → rule-based access control and logging by IP and service; iptables → configures access rules via Linux Netfilter modules.",
    ["nftables → in-kernel VM executes rules", "TCP Wrappers → IP/service-based access control and logging", "iptables → rules via Netfilter modules"],
    "iptables configures Netfilter tables; nftables (its successor) compiles rules to bytecode run by a small in-kernel virtual machine; TCP Wrappers (hosts.allow/hosts.deny) controls access to services by client address. TCP Wrappers is deprecated and removed from many current distributions.",
    "N/A (matching).", "Intermediate", ["nft", "netacad"], "high", "concept-verified", "TCP Wrappers is legacy on modern Linux.",
    matching=[dict(l="nftables", r="Uses a simple virtual machine in the Linux kernel to execute rules and inspect packets"), dict(l="TCP Wrappers", r="Rule-based access control and logging based on IP addresses and network services"), dict(l="iptables", r="Configures network access rules through Linux Netfilter modules")],
    needs_recovery=False,
    practice=PM("Match each Linux firewall technology to its description.", [("nftables", "Runs rules in a small virtual machine inside the Linux kernel"), ("TCP Wrappers", "Controls access to services by client IP address, with logging"), ("iptables", "Configures access rules through Netfilter modules")], ["Mirrors switch ports to a sensor"]))
add(56, "BYOD policy", "Risk management", "multi", "BYOD policy objectives: safeguards for compromised personal devices; defined employee access levels; defined rights and activities permitted on the corporate network.",
    ["Safeguards if a personal device is compromised", "Defined levels of employee access", "Defined rights and activities permitted on the corporate network"],
    "A BYOD policy sets who may connect which personal devices, what they may access and do, and what happens if a device is lost or compromised (e.g., selective wipe via MDM).",
    NO_CHOICES, "Intermediate", ["netacad", "book"], "high", "concept-verified", "",
    practice=P1("Which THREE belong in a BYOD security policy? (Choose three.)", ["Safeguards to apply if a personal device is compromised", "The levels of access employees have", "Rights and activities permitted on the corporate network", "The brand of phone each employee must buy", "Employees' home Wi-Fi passwords", "The CEO's travel schedule"], [0, 1, 2],
                ["Correct.", "Correct.", "Correct.", "Policies set requirements, not brands.", "Collecting personal passwords is inappropriate.", "Irrelevant."]))
add(57, "Digital signature properties", "Cryptography and digital signatures", "multi", "Digital signatures: data integrity; source authentication; nonrepudiation.",
    ["Data integrity", "Source authentication", "Nonrepudiation"],
    "Signing a hash with a private key proves the data is unchanged (integrity), that it came from the key holder (authentication), and the signer cannot credibly deny it (nonrepudiation), because only they hold the private key.",
    "HMAC distinction: an HMAC uses a shared secret key. It provides integrity and authenticity between the parties sharing the key, but NOT nonrepudiation, because either party could have produced it.",
    "Intermediate", ["fips186", "fips198"], "high", "verified-with-caveat",
    "Per your note, the original exam option mentioned 'nonrepudiation using HMAC'. HMAC can't provide nonrepudiation; only asymmetric digital signatures can. The study guide teaches the correct distinction.",
    discrepancy="Exam option wording ('nonrepudiation using HMAC') conflicts with cryptographic fact (FIPS 198-1: HMAC is a shared-key MAC). The recorded answer is kept; the explanation corrects the terminology.",
    related=[8, 41],
    practice=P1("Which THREE properties does a digital signature provide? (Choose three.)", ["Data integrity", "Source authentication", "Nonrepudiation", "Confidentiality", "Availability", "Nonrepudiation using a shared HMAC key"], [0, 1, 2],
                ["Correct.", "Correct.", "Correct: only the signer holds the private key.", "Signatures don't encrypt the content.", "Unrelated.", "HMAC keys are shared, so either party could create the MAC: no nonrepudiation."]))
add(58, "Task Manager tabs (matching)", "Windows administration", "match", "Details → process affinity; Performance → CPU, memory, network and disk utilization; Startup → disable programs that run during startup; Services → start, stop or restart services.",
    ["Details → set process affinity", "Performance → CPU/memory/network/disk utilization", "Startup → disable startup programs", "Services → start, stop, restart services"],
    "Windows 10 Task Manager tabs: Details (per-process info, set affinity and priority), Performance (resource graphs), Startup (enable/disable autostart programs, a persistence check), Services (control services).",
    "N/A (matching).", "Foundational", ["msdocs"], "high", "concept-verified", "",
    matching=[dict(l="Details", r="Set process affinity"), dict(l="Performance", r="View CPU, memory, network and disk utilization"), dict(l="Startup", r="Disable programs that run at startup"), dict(l="Services", r="Start, stop or restart services")],
    needs_recovery=False,
    practice=PM("Match each Windows 10 Task Manager tab to its function.", [("Details", "Set a process's CPU affinity"), ("Performance", "View CPU, memory, network and disk utilization"), ("Startup", "Disable programs that run at startup"), ("Services", "Start, stop or restart services")], ["Edit Group Policy objects"]))
add(59, "Attack tools (matching)", "Malware and attack vectors", "match", "RainbowCrack → password cracking using rainbow tables; Yersinia → packet crafting and network protocol testing; Nmap → network scanning and open-port discovery.",
    ["RainbowCrack → rainbow-table password cracking", "Yersinia → packet crafting / protocol attacks", "Nmap → network scanning and open-port discovery"],
    "RainbowCrack cracks hashes with precomputed rainbow tables (defeated by salting). Yersinia crafts Layer 2 protocol attacks (STP, CDP, DHCP, VTP, DTP). Nmap discovers hosts, ports, services, and OS versions.",
    "N/A (matching).", "Intermediate", ["attack", "netacad"], "high", "concept-verified",
    "Recorded as 'Questions 59–60' together. It's unclear whether this is one two-part item or two questions; it's stored once here.",
    matching=[dict(l="RainbowCrack", r="Password cracking using rainbow tables"), dict(l="Yersinia", r="Packet crafting and network protocol testing"), dict(l="Nmap", r="Network scanning and open-port discovery")],
    needs_recovery=False, label="59–60",
    discrepancy="Numbering: two question numbers (59 and 60) share one recorded answer. Source material is needed to tell whether Q60 was a separate question.",
    practice=PM("Match each tool to what attackers (and testers) use it for.", [("RainbowCrack", "Cracking password hashes with rainbow tables"), ("Yersinia", "Crafting packets to attack network protocols"), ("Nmap", "Scanning for hosts and open ports")], ["Capturing traffic into PCAP files"]))

# ---------------------------------------------------------------- Third-party reference recovery (Dec 10, 2026)
# Source: itexamanswers.net "CyberOps Associate (Version 1.0) – Course Final Exam Answers" (unofficial, community-run).
# Summaries below are paraphrased; the site's question pool is larger than any one exam form.
# KEY FINDING: option order on that page differs from the order on Chan's exam. Q13, Q14 and Q15 have recorded answer
# TEXT that agrees with the site's answer, but at different option numbers. So recorded option numbers cannot be
# translated using the site's order, and a numeric mismatch alone is NOT evidence of a wrong answer.
TP_SRC = "itexamanswers.net — CyberOps Associate 1.0 Course Final Exam Answers (unofficial third-party)"
TP = {
 1: ("resolved", "Which subnet is the second usable one when 192.168.1.0/24 is divided into four subnets?", ["192.168.1.64, mask 255.255.255.192"],
     "Agrees with the recorded answer text."),
 2: ("identified", "Which two statements describe how ARP works?", ["A host broadcasts an ARP request when it lacks the MAC for a local destination", "The device with the destination IPv4 address replies"],
     "Same substance as recorded Q17 and Q51. Which option numbers these were on your exam can't be confirmed."),
 3: ("identified", "Which two statements are characteristics of a virus?", ["A virus typically requires end-user activation", "A virus can lie dormant and activate at a specific time or date"],
     "The reference's second answer (dormancy) differs from this guide's practice item (attaches to a host file). Both are true of viruses; on the exam, choose the options matching the reference. Your option numbers can't be confirmed."),
 4: ("unresolved", "Several IPv6 choose-two questions exist in the pool (for example SLAAC characteristics; ICMPv6 messages used for address resolution).", [],
     "Can't tell which IPv6 question you had."),
 5: ("identified", "Which three functions does syslog provide?", ["Selecting the type of logging information captured", "Gathering logging information for monitoring and troubleshooting", "Specifying where captured messages are sent"],
     "Your option numbers can't be confirmed against these."),
 6: ("conflict-possible", "Possibly: which solution between sites can encapsulate any Layer 3 protocol (including multicast)?", ["A GRE tunnel"],
     "If your question asked about carrying any Layer 3 protocol or multicast between sites, the reference answer is GRE, not IPsec: IPsec alone carries only unicast IP, so GRE is often run inside IPsec when encryption is also needed. If your question asked about encrypting site-to-site traffic, IPsec is correct. Recorded answer kept until the original wording is recovered."),
 7: ("identified", "Which two features do TACACS+ and RADIUS both include?", ["Password encryption", "Use of transport-layer protocols"],
     "This asks what the two protocols have in common, not how they differ. Separate authentication/authorization (TACACS+ only) and 802.1X (RADIUS) are the traps. Your option numbers can't be confirmed."),
 8: ("identified", "Which two assurances does digital signing give for downloaded code?", ["The code hasn't been modified since it left the publisher", "The code is authentic and actually comes from the publisher"],
     "Your option numbers can't be confirmed."),
 9: ("identified", "Which two features are included in RADIUS authentication?", ["A single process for authentication and authorization", "Passwords hidden during transmission"],
     "Your option numbers can't be confirmed."),
 10: ("identified", "What is a difference between the peer-to-peer and client-server models?", ["Every device in a peer-to-peer network can function as a client or a server"],
     "Agrees with this guide's explanation. Your option number can't be confirmed."),
 11: ("unresolved", "No DNS-and-DHCP choose-two question was found. Nearest: which two tasks a local DNS server performs.", ["Forwarding name-resolution requests between servers", "Mapping names to IP addresses for internal hosts"],
     "Possibly a different question; treat as unconfirmed."),
 12: ("resolved", "What is a characteristic of a Trojan horse?", ["Malware is contained in a seemingly legitimate executable program"],
     "Agrees with the recorded answer (also option 4 on the reference page)."),
 13: ("resolved", "Which subnet mask is equivalent to /20?", ["255.255.240.0"],
     "Agrees with the recorded answer text. You recorded it as option 3; the reference lists it 4th, which shows option order differs between your exam and the reference."),
 14: ("resolved", "When does a router stop forwarding a traceroute packet?", ["When the TTL field reaches zero"],
     "Agrees with the recorded answer text (your option 3; the reference lists it 4th)."),
 15: ("resolved", "Which information lets a PC deliver a reply to the correct browser application?", ["The destination port number"],
     "Agrees with the recorded answer text (your option 1; the reference lists it 2nd)."),
 16: ("unresolved", None, [], "Nothing was recorded, so there is nothing to look up."),
 20: ("unresolved", "No five-item dynamic NAT ordering question was found. The pool has a three-item NAT address-type matching question (inside local, inside global, outside global) for a PAT scenario.", [],
     "Your C, A, E, B, D order can't be checked."),
 24: ("unresolved", "Several three-item matching questions exist (attack types; attack surfaces; Linux firewalls; attack categories).", [],
     "Can't tell which one A→2, B→1, C→3 belongs to."),
 26: ("unresolved", "No question pairing digital signatures with sensors was found.", [], "Possibly a signature-based IDS/IPS question; can't confirm."),
 57: ("resolved", "Which three services do digital signatures provide?", ["Nonrepudiation", "Guarantees data has not changed in transit", "Authenticates the source"],
     "The reference's nonrepudiation option is worded 'using HMAC functions', matching your note. The answer is right; the HMAC wording is technically wrong (see explanation)."),
}
for q in Q:
    if q["n"] in TP:
        st, summ, ans, note = TP[q["n"]]
        q["third_party"] = dict(status=st, source=TP_SRC, retrieved="2026-12-10", question_summary=summ, reference_answer=ans, note=note)
        if st == "resolved" and q["n"] <= 16:
            q["needs_recovery"] = False
            q["verification"] = dict(status="concept-verified", note="Recorded answer text agrees with the third-party reference answer and is technically correct.")
        if st == "conflict-possible":
            q["verification"] = dict(status="cannot-verify", note="Can't verify until the original wording is recovered: the answer depends on what the question asked (see third-party reference).")
            q["discrepancy"] = "Possible conflict with a third-party reference (GRE vs. IPsec). Recorded answer kept; see third-party reference."
    else:
        q["third_party"] = None

out = {"title": "Cisco CyberOps Associate 1.0 — Final Exam Review", "version": "cyberops-20261210b",
       "notice": "Personal study record of a Cisco Networking Academy course final. Not an official Cisco answer key. Practice items are written for this guide from the recorded answers. Third-party references are unofficial and paraphrased.",
       "topics": TOPICS, "questions": Q}
for q in Q:
    assert q["topic"] in TOPICS, q["n"]
    if q["practice"] and q["practice"]["type"] != "match":
        p = q["practice"]; assert len(p["o"]) == len(p["why"]), q["n"]
path = pathlib.Path(__file__).resolve().parent.parent / "cyberops.json"
path.write_text(json.dumps(out, ensure_ascii=False, indent=1))
print("entries", len(Q), "practice items", sum(1 for q in Q if q["practice"]),
      "needs recovery", sum(1 for q in Q if q["needs_recovery"]), "->", path)
