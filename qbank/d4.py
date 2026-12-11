from core import Q

Q(4, "4.1", "E", "Log interpretation",
  "Which technology generated the event in the exhibit?",
  ("IDS/IPS", "The [gid:sid:rev] identifier, signature message, classification, and priority are Snort/Suricata alert fields."),
  [("Stateful firewall", "Firewall logs reference ACLs/rules and connection builds, not signature IDs."),
   ("NetFlow collector", "Flow records have no signature or classification."),
   ("Web proxy", "Proxy logs show URLs, users, and categories.")],
  "Recognize sources by their fields.",
  "Mapping events to source technologies",
  code="[**] [1:2024897:3] ET EXPLOIT Apache Struts RCE attempt [**]\n[Classification: Attempted Administrator Privilege Gain] [Priority: 1]\n06/03-10:14:22.118 {TCP} 198.51.100.4:51110 -> 10.0.5.10:8080")

Q(4, "4.1", "E", "Log interpretation",
  "Which technology generated the event in the exhibit?",
  ("Firewall", "An ASA message denying a flow by access-group is a firewall event."),
  [("Antivirus", "AV events name threats and files."),
   ("Network application control", "AVC events name applications."),
   ("Proxy", "Proxy events include URLs.")],
  "%ASA-severity-ID messages come from Cisco Secure Firewall ASA.",
  "Firewall events",
  code="%ASA-4-106023: Deny tcp src outside:198.51.100.4/51110 dst inside:10.0.5.20/3389 by access-group \"OUTSIDE_IN\" [0x0, 0x0]")

Q(4, "4.1", "M", "Matching",
  "Match each event to its source.  1. 'app=BitTorrent category=P2P action=block'  2. 'GET https://x.example.top/a.zip 200 category=Newly-Seen-Domains user=jdoe'  3. 'Threat=Trojan:Win32/Emotet Action=Quarantined Path=C:\\...\\u.exe'  4. '10.1.1.5:51544 -> 203.0.113.80:443 TCP 1.9 GB 5681 s'",
  ("1-network application control, 2-proxy, 3-antivirus, 4-NetFlow", "Application name → AVC; URL + user + category → proxy; threat name + path → AV; bytes + duration only → flow data."),
  [("1-IPS, 2-firewall, 3-antivirus, 4-proxy", "IPS events cite signatures; a firewall does not log full URLs with categories; the last line has no URL."),
   ("1-network application control, 2-NetFlow, 3-IDS, 4-proxy", "NetFlow lacks URLs; IDS events cite signatures, not quarantine actions."),
   ("1-proxy, 2-network application control, 3-HIDS, 4-firewall", "Application category and URL sources are reversed.")],
  "Memory aid: SID → IDS, ACL → firewall, app → AVC, URL + UA → proxy, threat + path → AV, bytes + duration → NetFlow.",
  "Mapping events to source technologies")

Q(4, "4.2", "E", "Multiple choice",
  "An IPS blocks an exploit attempt targeting an unpatched web server. How is the alert classified?",
  ("True positive", "Real malicious activity was correctly detected."),
  [("False positive", "The activity was actually malicious."),
   ("True negative", "An alert fired, so it cannot be a negative."),
   ("False negative", "The attack was detected.")],
  "Positive/negative = did the tool alert; true/false = was the tool right.",
  "Alert outcomes")

Q(4, "4.2", "M", "Multiple choice",
  "Ransomware encrypted a file server, and investigation finds no security tool generated an alert during the intrusion. How is this classified?",
  ("False negative", "A real attack occurred and was not detected."),
  [("True negative", "True negative means no attack and no alert."),
   ("False positive", "False positive means an alert on benign activity."),
   ("Benign", "Benign describes authorized or harmless matching activity.")],
  "False negatives are the most dangerous outcome: undetected dwell time.",
  "False negatives")

Q(4, "4.2", "M", "Scenario",
  "The security team's scheduled, authorized vulnerability scan triggers 400 IDS alerts. The signatures matched exactly as designed. How should these alerts be classified?",
  ("Benign", "The detections are accurate, but the activity is authorized and not malicious."),
  [("False positive", "The signatures did not misfire; they matched real scan behavior."),
   ("False negative", "Alerts fired."),
   ("True positive requiring incident response", "The activity is authorized; no incident exists.")],
  "Objective 4.2.e: benign = matched correctly, but harmless or authorized. Tune with scanner exceptions or suppression windows.",
  "Benign events")

Q(4, "4.2", "M", "Multiple choice",
  "An IDS signature for SQL injection fires on a legitimate search for the book title \"O'Reilly SELECT Edition\". What is this, and what should be done?",
  ("A false positive; tune the signature or add context rather than repeatedly closing the alert", "Benign input matched a pattern the rule should not have flagged."),
  [("A true positive; block the user", "No malicious activity occurred."),
   ("A false negative; add more signatures", "An alert fired, so it is not a negative."),
   ("Benign; no change needed", "Benign applies to authorized activity that the rule should match; here the rule's logic is too broad.")],
  "Persistent false positives cause alert fatigue; fix the rule.",
  "False positives")

Q(4, "4.3", "M", "Multiple choice",
  "Which device can block an unsolicited inbound TCP SYN-ACK that has no matching outbound SYN, while a stateless ACL cannot?",
  ("A stateful firewall", "It tracks connection state and drops packets that do not belong to a known session."),
  [("A router with a standard ACL", "Standard ACLs filter on source IP only and keep no state."),
   ("A network tap", "Taps copy traffic; they do not filter."),
   ("A NetFlow exporter", "NetFlow records flows; it does not enforce policy.")],
  "Stateless filters judge packets in isolation; stateful firewalls judge them in the context of sessions.",
  "Stateful vs. packet filtering")

Q(4, "4.3", "M", "Multiple choice",
  "Which capability requires deep packet inspection rather than stateful inspection?",
  ("Identifying and blocking a specific application tunneled over TCP 443", "Application identification inspects payload and behavior beyond L4."),
  [("Allowing return traffic for established sessions", "Stateful inspection does this."),
   ("Denying traffic from a specific source IP", "A packet filter does this."),
   ("Tracking TCP sequence numbers", "Stateful firewalls track sequence and state.")],
  "Packet filter: headers. Stateful: headers + state. DPI: payload and application.",
  "DPI")

Q(4, "4.3", "H", "Multiple choice",
  "A router ACL entry 'permit tcp any any established' is used to allow return traffic. Why is this weaker than stateful inspection?",
  ("It permits any TCP packet with the ACK or RST bit set, which an attacker can craft without a real session", "The keyword checks flags only; it has no state table."),
  [("It blocks all return traffic", "It permits packets with ACK/RST set."),
   ("It only applies to UDP", "It applies to TCP."),
   ("It requires DPI licensing", "It is a basic ACL feature.")],
  "ACK scans exploit this weakness to map filtering rules.",
  "Packet filtering limitations")

Q(4, "4.4", "E", "Multiple choice",
  "Which deployment can drop a malicious packet before it reaches the target server?",
  ("An inline IPS", "Traffic passes through it, so it can block in real time."),
  [("An IDS connected to a SPAN port", "It sees only copies."),
   ("An IDS connected to a passive tap", "It sees only copies."),
   ("A NetFlow collector", "It receives flow summaries after the fact.")],
  "Inline = can prevent; passive = can only detect.",
  "Inline vs. passive monitoring")

Q(4, "4.4", "M", "Multiple choice",
  "Why might an organization prefer a hardware network tap over a SPAN port for its IDS on a heavily used 10 Gbps link?",
  ("SPAN may drop mirrored packets when the switch is busy or the monitor port is oversubscribed, while a tap copies all traffic", "Full-duplex 10 Gbps can exceed what one SPAN port can output."),
  [("Taps allow the IDS to block traffic", "A tap is passive; the IDS still cannot block."),
   ("SPAN encrypts mirrored traffic", "SPAN does not encrypt."),
   ("Taps add an IP address to the monitored link", "Passive taps are invisible at Layer 3.")],
  "Taps also pass malformed frames and physical errors that SPAN may discard.",
  "Taps vs. SPAN")

Q(4, "4.4", "H", "Scenario",
  "A hospital deploys an IPS inline in front of its patient records system. Leadership insists clinical access must never be interrupted by device failure. Which configuration choice reflects this requirement, and what is the trade-off?",
  ("Fail-open (hardware bypass); traffic continues uninspected if the IPS fails", "Fail-open prioritizes availability over security during failures."),
  [("Fail-closed; traffic continues uninspected if the IPS fails", "Fail-closed blocks traffic when the device fails."),
   ("Passive SPAN mode; the IPS still blocks attacks", "In passive mode it cannot block at all."),
   ("Fail-open; all traffic is blocked if the IPS fails", "This describes fail-closed behavior.")],
  "Inline devices force an explicit availability vs. security decision.",
  "Inline deployment trade-offs")

Q(4, "4.5", "M", "Multiple choice",
  "Which statement correctly compares tap-based full packet capture with NetFlow?",
  ("Packet capture contains payloads but is costly to store; NetFlow contains only flow metadata but can be retained for months", "Each answers different questions; analysts use both."),
  [("NetFlow contains payloads; packet capture contains only headers", "Reversed."),
   ("Both are unaffected by encryption in the same way", "Encryption hides capture payloads; NetFlow never had payloads."),
   ("Packet capture is exported by routers by default; NetFlow requires a tap", "NetFlow is exported by routers and switches; capture requires sensors.")],
  "NetFlow to find and scope; packet capture to confirm and explain.",
  "Tap data vs. transactional data")

Q(4, "4.6", "E", "Multiple choice",
  "Which Wireshark feature saves files transferred over HTTP in a capture to disk?",
  ("File → Export Objects → HTTP", "Wireshark reassembles each HTTP object and lets you save it."),
  [("Statistics → Protocol Hierarchy", "Shows protocol proportions."),
   ("Analyze → Expert Information", "Shows warnings and anomalies."),
   ("View → Time Display Format", "Changes how times are shown.")],
  "Export Objects supports HTTP, SMB, TFTP, IMF, and DICOM.",
  "Extracting files with Wireshark")

Q(4, "4.6", "M", "Multiple choice",
  "Export Objects does not support the protocol carrying a transferred file. How can the file be extracted from the TCP stream in Wireshark?",
  ("Follow → TCP Stream, show the relevant direction as Raw, save it, then remove any protocol headers before the file's magic bytes", "Follow Stream reassembles segments; Raw preserves the bytes."),
  [("Use Statistics → Conversations → Save", "Conversations summarizes flows; it does not save payloads."),
   ("Apply the filter tcp.payload and print to PDF", "Printing does not reconstruct the binary file."),
   ("Change the capture filter and re-open the file", "Capture filters apply only during capture.")],
  "Verify the result by hash and magic number before submitting to a sandbox.",
  "Extracting files from TCP streams")

Q(4, "4.6", "M", "Log interpretation",
  "The followed TCP stream in the exhibit shows a response to a request for /invoice.txt. What has been delivered?",
  ("A Windows executable disguised as a text file", "The body begins with MZ and contains the DOS stub and PE header."),
  [("A plain text invoice", "Text files do not begin with an MZ header and PE structures."),
   ("A ZIP archive", "ZIP files begin with PK (50 4B 03 04)."),
   ("A PDF document", "PDFs begin with %PDF.")],
  "Trust magic bytes, not file names or Content-Type headers.",
  "File identification in PCAPs",
  code="HTTP/1.1 200 OK\nContent-Type: text/plain\nContent-Length: 524288\n\nMZ\\x90\\x00\\x03...This program cannot be run in DOS mode....PE\\x00\\x00L\\x01...")

Q(4, "4.7", "M", "Log interpretation",
  "In the exhibit, identify the destination port and the likely service under attack.",
  ("Destination port 445; SMB", "The attacker's packets are addressed to 10.0.9.14:445, the SMB service."),
  [("Destination port 49233; RPC", "49233 is the attacker's ephemeral source port."),
   ("Destination port 445; HTTPS", "HTTPS uses 443."),
   ("Destination port 139; NetBIOS session", "The packets target 445, not 139.")],
  "Read direction carefully: the source port is usually ephemeral; the destination port identifies the service.",
  "Key PCAP elements: ports",
  code="No.  Source           Destination     Protocol  Info\n101  192.0.2.200      10.0.9.14       TCP       49233 > 445 [SYN]\n102  10.0.9.14        192.0.2.200     TCP       445 > 49233 [SYN, ACK]\n103  192.0.2.200      10.0.9.14       TCP       49233 > 445 [ACK]\n104  192.0.2.200      10.0.9.14       SMB       Negotiate Protocol Request (SMB1 dialect only)")

Q(4, "4.7", "M", "Multiple choice",
  "Traffic on TCP 443 in a capture does not contain a TLS handshake; instead the payload shows cleartext shell commands and output. What does this indicate?",
  ("A non-TLS protocol (likely a reverse shell) using port 443 to evade port-based controls", "The protocol does not match the port's expected service."),
  [("Normal HTTPS traffic", "HTTPS begins with a TLS ClientHello."),
   ("A TLS 1.3 handshake with encrypted SNI", "That would still be TLS, not cleartext commands."),
   ("An HTTP/2 session", "Browsers use HTTP/2 over TLS on 443; this is not HTTP.")],
  "Objective 4.7.e: verify that the protocol matches the port.",
  "Key PCAP elements: protocol vs. port")

Q(4, "4.8", "E", "Multiple choice",
  "Which IPv4 header field indicates the encapsulated protocol, with value 6 for TCP?",
  ("Protocol", "1 = ICMP, 6 = TCP, 17 = UDP, 50 = ESP, 51 = AH."),
  [("TTL", "Hop limit counter."),
   ("Identification", "Used for fragment reassembly."),
   ("Type of Service", "QoS marking.")],
  "IPv6 uses the Next Header field for the same purpose.",
  "IPv4 header fields")

Q(4, "4.8", "M", "Multiple choice",
  "A capture shows TCP packets with the FIN, PSH, and URG flags set and no others, sent to many ports on one host. What is this?",
  ("An XMAS scan", "FIN+PSH+URG 'lights up' the header; legitimate traffic never uses this combination."),
  [("A NULL scan", "A NULL scan has no flags set."),
   ("A normal graceful close", "A graceful close uses FIN/ACK."),
   ("A SYN flood", "A SYN flood uses SYN packets.")],
  "Abnormal flag combinations indicate crafted reconnaissance packets.",
  "TCP header flags")

Q(4, "4.8", "M", "Multiple choice",
  "Which ICMP type and code does a host return when a UDP packet reaches a closed port?",
  ("Type 3, code 3 (destination port unreachable)", "UDP scanners infer closed ports from this message."),
  [("Type 0, code 0", "Echo reply."),
   ("Type 11, code 0", "TTL exceeded (traceroute)."),
   ("Type 8, code 0", "Echo request.")],
  "Type 3 code 13 means administratively prohibited (filtered).",
  "ICMP")

Q(4, "4.8", "M", "Multiple choice",
  "Which IPv6 header characteristic is different from IPv4?",
  ("There is no header checksum, and routers do not fragment packets", "IPv6 relies on upper layers for checksums; only the source fragments, using an extension header."),
  [("IPv6 adds a broadcast address type", "IPv6 has no broadcast; it uses multicast."),
   ("IPv6 addresses are 64 bits", "IPv6 addresses are 128 bits."),
   ("IPv6 removes the hop limit", "Hop Limit replaces TTL.")],
  "IPv6 has a fixed 40-byte header plus chained extension headers.",
  "IPv6 header fields")

Q(4, "4.8", "M", "Log interpretation",
  "What does the DNS activity in the exhibit most likely indicate?",
  ("Malware using a domain generation algorithm (DGA) to locate its C2 server", "Many random-looking domains with mostly NXDOMAIN responses until one resolves is the DGA pattern."),
  [("DNS tunneling", "Tunneling uses many subdomains of one domain with encoded data."),
   ("A DNS zone transfer", "AXFR is a single TCP transfer of a zone."),
   ("Normal browsing", "Users do not query dozens of random .top/.xyz names.")],
  "RCODE 3 (NXDOMAIN) spikes are a strong DGA signal.",
  "DNS header analysis",
  code="10.6.1.88  A? qxjvtpzrwk.top      -> NXDOMAIN\n10.6.1.88  A? lmbrhzqeoa.xyz      -> NXDOMAIN\n10.6.1.88  A? vtyghnqwpd.top      -> NXDOMAIN\n... 214 more NXDOMAIN in 3 minutes ...\n10.6.1.88  A? kzpwrmtqxe.top      -> 203.0.113.61")

Q(4, "4.8", "M", "Multiple choice",
  "Which statement about email protocols is correct?",
  ("SMTP sends and relays mail; IMAP accesses mail stored on the server and keeps folders synchronized", "POP3 typically downloads and removes mail from the server."),
  [("POP3 is used for server-to-server relay on port 25", "SMTP relays on port 25."),
   ("IMAP uses UDP 143", "IMAP uses TCP 143 (993 with TLS)."),
   ("SMTP retrieves mail from the user's mailbox", "SMTP sends; POP3/IMAP retrieve.")],
  "Ports: SMTP 25/587/465, POP3 110/995, IMAP 143/993.",
  "SMTP/POP3/IMAP")

Q(4, "4.8", "H", "Multiple choice",
  "How does HTTP/2 affect signature-based inspection compared with HTTP/1.1?",
  ("HTTP/2 is binary with compressed headers and multiplexed streams, so text-pattern signatures written for HTTP/1.1 do not apply directly", "Sensors must decode HTTP/2 frames (usually after TLS decryption)."),
  [("HTTP/2 is plain text and easier to inspect", "HTTP/2 is binary."),
   ("HTTP/2 uses UDP 443 by default", "HTTP/3 uses QUIC over UDP; HTTP/2 uses TCP."),
   ("HTTP/2 removes status codes", "HTTP/2 retains status codes via the :status pseudo-header.")],
  "Browsers use HTTP/2 only over TLS, so decryption is usually a prerequisite for inspection.",
  "HTTP/2")

Q(4, "4.8", "E", "Multiple choice",
  "Which protocol resolves an IPv4 address to a MAC address on the local segment and has no built-in authentication?",
  ("ARP", "Any host can send ARP replies, enabling poisoning."),
  [("DNS", "DNS resolves names to IPs."),
   ("DHCP", "DHCP assigns IP configuration."),
   ("ICMP", "ICMP carries control messages.")],
  "IPv6 replaces ARP with Neighbor Discovery.",
  "ARP")

Q(4, "4.9", "M", "Multiple choice",
  "EDR reports the API sequence VirtualAllocEx, WriteProcessMemory, and CreateRemoteThread targeting explorer.exe. What does this indicate?",
  ("Process injection", "Allocating memory in another process, writing code, and starting a remote thread is classic injection."),
  [("Credential dumping", "Credential dumping typically opens LSASS and reads its memory."),
   ("Keylogging", "Keylogging commonly uses keyboard hooks or polling."),
   ("Ransomware encryption", "Encryption shows mass file read/write and crypto API use.")],
  "API calls (4.9.d) reveal behavior even when files are unknown.",
  "Alert artifacts: API calls")

Q(4, "4.9", "E", "Multiple select",
  "Which TWO artifact elements most precisely tie a specific network session to the process that created it on a host? (Choose two.)",
  [("The client (source) port at the time of the connection", "Ephemeral source ports distinguish one session among many from the same host."),
   ("The process name and PID recorded by EDR for that connection", "EDR maps connections to processes directly.")],
  [("The destination's ASN", "Identifies the network owner, not the local process."),
   ("The server's TLS certificate issuer", "Describes the server, not the local process."),
   ("The SIEM rule name", "Describes detection logic, not the session.")],
  "Combine 5-tuple and time with endpoint telemetry to bridge network and host evidence.",
  "Alert artifacts: ports and processes")

Q(4, "4.10", "E", "Multiple choice",
  "Which regular expression matches lines that begin with the word 'Accepted'?",
  ("^Accepted", "The caret anchors the match to the start of a line."),
  [("Accepted$", "The dollar sign anchors to the end of a line."),
   ("[^Accepted]", "Inside brackets, ^ negates: this matches one character not in the set."),
   ("Accepted*", "This matches 'Accepte' followed by zero or more 'd' anywhere in the line.")],
  "^ outside brackets = start anchor; ^ inside brackets = negation.",
  "Regex anchors")

Q(4, "4.10", "M", "Multiple choice",
  "Which regular expression matches a 64-character hexadecimal string such as a SHA-256 hash?",
  ("[a-fA-F0-9]{64}", "A hex character class repeated exactly 64 times."),
  [("[0-9]{64}", "Digits only; misses a–f."),
   ("[a-z]+{64}", "Invalid quantifier stacking and the wrong character set."),
   ("\\w{32}", "\\w includes letters beyond f and underscore, and 32 is the MD5 length.")],
  "MD5 = 32 hex, SHA-1 = 40, SHA-256 = 64.",
  "Regex quantifiers and classes")

Q(4, "4.10", "M", "Multiple choice",
  "An analyst uses the regex example.com to find a domain in proxy logs but gets unexpected matches such as exampleXcom. How should the expression be corrected?",
  ("example\\.com", "An unescaped dot matches any character; escaping makes it literal."),
  [("example*com", "* applies to the previous character; this matches unintended strings."),
   ("example|com", "Alternation matches either word anywhere."),
   ("[example.com]", "A character class matches a single character from the set.")],
  "Escape metacharacters such as . * + ? ( ) [ ] { } | ^ $ \\ when you mean them literally.",
  "Regex escaping")
