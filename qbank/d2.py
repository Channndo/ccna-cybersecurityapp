from core import Q

Q(2, "2.1", "E", "Multiple choice",
  "Which action reduces an organization's attack surface rather than remediating a specific vulnerability?",
  ("Disabling unused services and closing ports that no business process requires", "Removing exposure points shrinks the attack surface, including flaws not yet discovered."),
  [("Applying a vendor patch for a known CVE", "Patching fixes a specific vulnerability; the exposed service remains."),
   ("Raising the CVSS environmental score of a server", "Scoring changes prioritization, not exposure."),
   ("Subscribing to a threat intelligence feed", "Intelligence informs decisions but removes no exposure.")],
  "Attack surface = all points of exposure; vulnerability = a specific weakness at one point.",
  "Attack surface vs. vulnerability")

Q(2, "2.2", "E", "Multiple choice",
  "Which technology produces records containing the 5-tuple, start time, duration, and byte and packet counts, but no payload?",
  ("NetFlow", "Flow records summarize conversations without content."),
  [("tcpdump", "tcpdump captures full packets, including payloads."),
   ("Web content filtering proxy", "Proxies log application transactions such as URLs and status codes."),
   ("Email content filter", "Email filters log message metadata and verdicts.")],
  "NetFlow/IPFIX = session data: who, when, how much, not what.",
  "Data types by technology")

Q(2, "2.2", "M", "Multiple choice",
  "Which data is available from a next-generation firewall but NOT from a traditional stateful firewall?",
  ("The application identity of a session regardless of port, plus user identity and URL category", "NGFWs add application, user, URL, file, and IPS context via deep inspection."),
  [("Source and destination IP addresses", "Both firewall types log addresses."),
   ("Whether a connection was permitted or denied", "Both log allow/deny decisions."),
   ("NAT translations for outbound sessions", "Stateful firewalls such as the ASA log translations.")],
  "Stateful = L3/L4 + state. NGFW = stateful + application, user, content, and threat awareness.",
  "NGFW vs. stateful firewall data")

Q(2, "2.2", "M", "Scenario",
  "Users are streaming video over TCP 443 and saturating the WAN. Management wants this traffic rate-limited without affecting other HTTPS. Which technology enables this?",
  ("Application Visibility and Control (AVC)", "AVC identifies applications by DPI (NBAR2), not just port, so it can police one application on 443."),
  [("A stateless ACL matching TCP 443", "This affects all HTTPS equally."),
   ("SNMP polling of interface counters", "SNMP shows utilization but cannot classify or control applications."),
   ("NetFlow v5 export", "v5 records ports, not application identity, and cannot enforce policy.")],
  "AVC = identify and control applications regardless of port.",
  "Application visibility and control")

Q(2, "2.2", "E", "Multiple choice",
  "An analyst needs the exact URL a user requested, the HTTP status returned, and the URL category. Which source provides this?",
  ("Web content filtering (secure web gateway/proxy) logs", "Proxies record full URLs, status, user, category, and action."),
  [("NetFlow records", "NetFlow lacks URLs."),
   ("SNMP traps", "SNMP reports device events, not user transactions."),
   ("Host firewall logs", "Host firewalls log connections, not URLs.")],
  "Proxy logs are transaction data.",
  "Web content filtering data")

Q(2, "2.2", "M", "Multiple choice",
  "Which email gateway log field most directly indicates that the visible From domain is being spoofed?",
  ("DMARC result of fail for the header From domain", "DMARC checks whether SPF or DKIM pass and align with the visible From domain."),
  [("SPF pass for the envelope sender", "SPF may pass for an attacker-controlled envelope domain."),
   ("Message size", "Size does not indicate spoofing."),
   ("Number of recipients", "Recipient count does not indicate domain spoofing.")],
  "Alignment is the key: SPF alone validates only the envelope domain.",
  "Email content filtering data")

Q(2, "2.2", "M", "Multiple choice",
  "Which tcpdump command captures full packets for host 10.1.1.5 on TCP port 22 to a file without resolving names?",
  ("tcpdump -i eth0 -nn -s 0 -w ssh.pcap host 10.1.1.5 and tcp port 22", "-nn disables name/port resolution, -s 0 captures full packets, -w writes a pcap, and the BPF expression filters."),
  [("tcpdump -i eth0 -r ssh.pcap ip.addr == 10.1.1.5", "-r reads a file, and ip.addr == is Wireshark display syntax."),
   ("tcpdump -nn -w ssh.pcap 'ip.src == 10.1.1.5 && tcp.port == 22'", "This uses Wireshark display filter syntax, not BPF."),
   ("tcpdump -A host 10.1.1.5 port 22 > ssh.pcap", "-A prints ASCII text; redirecting stdout does not produce a valid pcap file.")],
  "tcpdump uses BPF capture syntax (host, port, and/or/not); Wireshark display filters use field names.",
  "tcpdump usage")

Q(2, "2.3", "M", "Scenario",
  "An external partner reports that IP 203.0.113.9 scanned them at 14:02:11 UTC from source port 51544. Your entire office uses 203.0.113.9 for outbound traffic. What is required to identify the internal host?",
  ("PAT translation logs matching the timestamp and translated source port", "PAT shares one public IP among many hosts; the port and time identify the session."),
  [("A reverse DNS lookup of 203.0.113.9", "PTR records name the firewall's public address, not internal hosts."),
   ("The destination MAC address in the partner's capture", "MAC addresses do not survive routing."),
   ("WHOIS data for 203.0.113.9", "WHOIS identifies the organization, which you already know.")],
  "NAT/PAT is a visibility obstacle; translation logs with accurate time are the workaround.",
  "NAT/PAT impact on visibility")

Q(2, "2.3", "M", "Multiple choice",
  "Web server logs show every request coming from 10.0.0.5, the address of the load balancer. Which header, if logged, would reveal the original client address?",
  ("X-Forwarded-For", "Reverse proxies and load balancers insert the original client IP into X-Forwarded-For."),
  [("User-Agent", "Identifies client software, not address."),
   ("Referer", "Shows the previous page, not the client IP."),
   ("Host", "Identifies the requested site.")],
  "Load balancing hides client identity from back-end servers unless the forwarding header is logged.",
  "Load balancing impact on visibility")

Q(2, "2.3", "E", "Multiple choice",
  "A server receiving a connection that was routed through Tor will see which source address?",
  ("The Tor exit relay's IP address", "The destination sees only the last relay; the client's address is hidden behind three layers of relays."),
  [("The client's real public IP", "Hiding this is Tor's purpose."),
   ("The Tor guard (entry) node's IP", "Only the client's local network sees the guard node."),
   ("No source address", "Every IP packet has a source address.")],
  "Local network sees connection to a guard; destination sees an exit node; neither sees both ends.",
  "Tor")

Q(2, "2.3", "M", "Multiple choice",
  "Why can peer-to-peer (P2P) applications complicate security monitoring?",
  ("Traffic flows directly among many peers, often on dynamic ports, making it hard to identify, attribute, and control", "Decentralized, many-to-many traffic defeats port-based policy and simple destination blocking."),
  [("P2P always uses TCP port 80", "P2P commonly uses dynamic or random ports."),
   ("P2P traffic cannot be captured by taps", "Taps copy all traffic, including P2P."),
   ("P2P requires a central server that logs all transfers", "Pure P2P has no central server.")],
  "Countermeasures: AVC/NGFW application identification and flow analysis of many-to-many patterns.",
  "P2P impact on visibility")

Q(2, "2.3", "H", "Multiple choice",
  "An IDS monitoring a data center link fails to match known exploit signatures in traffic between two hypervisor hosts. Packets carry an outer UDP 4789 header. What is the most likely cause?",
  ("The traffic is VXLAN-encapsulated and the sensor is not decoding the inner frames", "UDP 4789 is VXLAN; if the sensor inspects only the outer headers, inner payloads go unmatched."),
  [("TCP 4789 is reserved for encrypted IPsec", "The port is UDP 4789 (VXLAN); IPsec uses ESP or UDP 500/4500."),
   ("The IDS cannot process UDP at all", "IDS engines process UDP routinely."),
   ("Encapsulation always encrypts payloads", "Encapsulation adds headers; it does not inherently encrypt.")],
  "Encapsulation can blind sensors that do not decode the inner protocol; tunneling is the attacker's version of the same problem.",
  "Encapsulation impact on visibility")

Q(2, "2.4", "E", "Multiple choice",
  "An analyst must prove exactly what file was downloaded during a suspicious session. Which data type is required?",
  ("Full packet capture", "Only FPC contains the payload needed to reconstruct the file."),
  [("Session data", "Session data has counts and times but no content."),
   ("Statistical data", "Aggregates show trends, not content."),
   ("Alert data", "An alert is a tool's verdict, not the content.")],
  "FPC answers 'what exactly was said'; it is expensive and short-lived.",
  "Uses of data types")

Q(2, "2.4", "M", "Matching",
  "Match each question to the best data type.  1. Did host A ever talk to IP X in the last 90 days?  2. Which URL did the user request?  3. Is outbound volume unusual for this hour?  4. What did the IDS flag?",
  ("1-session, 2-transaction, 3-statistical, 4-alert", "Long-term contact history = flows; URL = application transaction; unusual volume = baseline statistics; IDS output = alert."),
  [("1-full packet capture, 2-session, 3-alert, 4-statistical", "FPC is rarely retained 90 days, and session data has no URL."),
   ("1-transaction, 2-metadata, 3-session, 4-full packet capture", "Statistical data, not raw sessions, answers 'unusual'; IDS output is alert data."),
   ("1-alert, 2-transaction, 3-full packet capture, 4-session", "Alerts do not record all contact; volume baselines are statistical.")],
  "Choose the smallest data type that fully answers the question.",
  "Choosing data types")

Q(2, "2.4", "M", "Multiple choice",
  "Which is the best example of metadata in security monitoring?",
  ("The TLS certificate subject, issuer, and SNI observed for an encrypted session", "These describe the session without exposing its content."),
  [("The decrypted HTTP body of the session", "That is content (full packet capture after decryption)."),
   ("An IPS drop event for signature 2024897", "That is alert data."),
   ("Average megabits per second per hour on the WAN", "That is statistical data.")],
  "Metadata = data about data: headers, file attributes, certificate fields, user agents.",
  "Metadata")

Q(2, "2.5", "M", "Log interpretation",
  "Based on the exhibit, which attack is occurring?",
  ("SYN flood", "Many SYNs from varied sources to one port, SYN-ACKs from the server, and no final ACKs leave half-open connections."),
  [("XMAS scan", "XMAS sets FIN, PSH, URG; these packets carry SYN only."),
   ("ARP poisoning", "ARP is a Layer 2 protocol; this is TCP."),
   ("Slowloris", "Slowloris completes handshakes and holds HTTP requests open.")],
  "State-exhaustion DoS: defend with SYN cookies, rate limiting, and upstream filtering.",
  "Network DoS attacks",
  code="10:01:02.001 IP 45.77.10.4.31337 > 10.0.5.10.80: Flags [S], seq 1103, win 512\n10:01:02.001 IP 172.104.3.9.11021 > 10.0.5.10.80: Flags [S], seq 8812, win 512\n10:01:02.002 IP 10.0.5.10.80 > 45.77.10.4.31337: Flags [S.], seq 552, ack 1104\n10:01:02.002 IP 91.200.1.7.40401 > 10.0.5.10.80: Flags [S], seq 7731, win 512\n... 48,000 similar SYN packets in 10 s; no matching ACKs observed")

Q(2, "2.5", "M", "Multiple choice",
  "Attackers send small DNS queries with a spoofed source address of the victim to thousands of open resolvers, which return large responses to the victim. What is this?",
  ("A reflection/amplification DDoS", "Spoofed requests to open UDP services reflect amplified responses at the victim."),
  [("DNS tunneling", "Tunneling encodes data in DNS for covert communication, not flooding."),
   ("DNS cache poisoning", "Poisoning inserts false records into a resolver cache."),
   ("Domain fronting", "Fronting hides a C2 destination behind a CDN.")],
  "Defenses: BCP 38 anti-spoofing, closing open resolvers, response-rate limiting, upstream scrubbing.",
  "Amplification DDoS")

Q(2, "2.5", "M", "Multiple choice",
  "Several workstations show the default gateway's IP mapped to an unfamiliar MAC address in their ARP caches, and traffic to the internet now flows through one workstation. Which attack and mitigation fit?",
  ("ARP poisoning; mitigate with Dynamic ARP Inspection backed by DHCP snooping", "DAI validates ARP packets against trusted IP-to-MAC bindings."),
  [("MAC flooding; mitigate with BPDU guard", "MAC flooding overflows the CAM table; BPDU guard addresses spanning tree attacks."),
   ("DNS poisoning; mitigate with DNSSEC", "DNS is not involved; the evidence is in ARP caches."),
   ("VLAN hopping; mitigate with disabling DTP", "Nothing indicates trunking abuse.")],
  "ARP has no authentication; DAI is the switch-level control.",
  "Man-in-the-middle via ARP")

Q(2, "2.6", "E", "Log interpretation",
  "Which attack does the decoded request in the exhibit represent?",
  ("SQL injection", "The UNION SELECT appends a query to extract usernames and passwords from the database."),
  [("Cross-site scripting", "XSS injects script for victims' browsers; no script is present."),
   ("Command injection", "No shell metacharacters or OS commands appear."),
   ("Directory traversal", "No ../ sequences appear.")],
  "SQLi indicators: quotes, OR 1=1, UNION SELECT, comment markers. Fix with parameterized queries.",
  "Web attacks: SQL injection",
  code="GET /item.php?id=1%20UNION%20SELECT%20username,password%20FROM%20users-- HTTP/1.1  200  2201\n(decoded: id=1 UNION SELECT username,password FROM users--)")

Q(2, "2.6", "M", "Log interpretation",
  "What does the request in the exhibit attempt, and what does the response suggest?",
  ("Command injection; the 200 response with a large body suggests the server may have returned /etc/passwd", "The semicolon chains a second OS command; a successful response size consistent with file content indicates possible success."),
  [("SQL injection; the 200 response proves the database was dumped", "There is no SQL syntax, and status codes alone never prove a dump."),
   ("Reflected XSS; the 200 response means script ran in a victim browser", "No script content; the payload targets the server's shell."),
   ("CSRF; the 200 response means a forged request succeeded", "CSRF forges a victim's authenticated request; this targets the shell.")],
  "Shell metacharacters (; | && ` $()) in parameters indicate command injection. Avoid passing input to a shell.",
  "Web attacks: command injection",
  code="GET /tools/ping.php?host=8.8.8.8%3Bcat%20%2Fetc%2Fpasswd HTTP/1.1  200  1932\n(decoded: host=8.8.8.8;cat /etc/passwd)")

Q(2, "2.6", "M", "Multiple choice",
  "A forum allows users to post comments. An attacker posts a comment containing a script that sends each viewer's session cookie to an external server. Which type of attack is this, and which control most directly prevents the cookie theft?",
  ("Stored XSS; mark session cookies HttpOnly and apply output encoding", "Stored XSS persists on the server and runs for every viewer; HttpOnly blocks script access to the cookie, and encoding prevents script execution."),
  [("Reflected XSS; use parameterized SQL queries", "The payload is stored, not reflected, and SQL parameterization does not stop XSS."),
   ("SQL injection; enable a host firewall", "The attack targets browsers, not the database."),
   ("CSRF; disable TLS", "Disabling TLS would worsen security and does not address XSS.")],
  "Stored = persistent on server; reflected = in the crafted link; DOM = client-side only.",
  "Web attacks: XSS")

Q(2, "2.6", "E", "Multiple choice",
  "Which is the most effective primary defense against SQL injection?",
  ("Parameterized queries (prepared statements)", "Parameters are passed separately from SQL code, so input cannot change query logic."),
  [("Running the web server over HTTPS", "TLS protects transport; injection payloads arrive encrypted just the same."),
   ("Blocking ICMP at the perimeter", "Unrelated to application-layer injection."),
   ("Increasing password length requirements", "Unrelated to query construction.")],
  "WAFs and input validation help, but parameterization fixes the root cause.",
  "SQLi mitigation")

Q(2, "2.7", "M", "Scenario",
  "A finance clerk receives a phone call that sounds exactly like the CFO, urgently requesting a wire transfer to a new vendor before end of day. Which control would most reliably prevent loss?",
  ("Mandatory out-of-band verification of payment changes using a known phone number, with dual approval", "Process verification defeats deepfake voice regardless of how convincing the audio is."),
  [("Advanced spam filtering", "The attack arrived by phone, not email."),
   ("Training users to spot poor grammar", "Generative AI removes grammatical tells, and this was a voice call."),
   ("Endpoint antivirus", "No malware is involved.")],
  "v1.2 adds generative-AI social engineering: controls shift from spotting flaws to verifying requests.",
  "Social engineering with generative AI")

Q(2, "2.7", "E", "Matching",
  "Match each technique to its description.  1. Targeted email to a specific employee using researched details  2. Phishing by SMS  3. Compromising a website frequently visited by the target group  4. Following an employee through a badge-controlled door",
  ("1-spear phishing, 2-smishing, 3-watering hole, 4-tailgating", "Each description matches the standard definition."),
  [("1-whaling, 2-vishing, 3-pharming, 4-pretexting", "Whaling targets executives specifically; vishing is voice; pretexting is a fabricated scenario."),
   ("1-spear phishing, 2-vishing, 3-baiting, 4-tailgating", "Vishing uses voice calls; baiting uses lures such as infected USB drives."),
   ("1-phishing, 2-smishing, 3-watering hole, 4-quid pro quo", "Generic phishing is untargeted; quid pro quo offers a service in exchange.")],
  "Know the variants: spear, whaling, BEC, vishing, smishing, pretexting, baiting, watering hole, tailgating.",
  "Social engineering techniques")

Q(2, "2.8", "M", "Multiple choice",
  "A crash dump from a network service shows the instruction pointer set to 0x41414141 after a request containing thousands of 'A' characters. What does this indicate?",
  ("A stack-based buffer overflow that overwrote the return address with attacker-controlled data", "0x41 is ASCII 'A'; control of the instruction pointer shows the overflow reached the saved return address."),
  [("A SQL injection attempt", "SQLi alters queries; it does not overwrite CPU registers."),
   ("A successful XSS payload", "XSS runs in browsers, not in a network service's memory."),
   ("A DNS amplification attack", "Unrelated to memory corruption.")],
  "Mitigations: ASLR, DEP/NX, stack canaries, memory-safe languages.",
  "Buffer overflow")

Q(2, "2.8", "M", "Log interpretation",
  "What does the pattern in the exhibit most likely represent?",
  ("Command-and-control beaconing", "Regular intervals with small, consistent sizes to a rare destination are characteristic of malware check-ins."),
  [("A user browsing a news site", "Human browsing is irregular and varied in size."),
   ("A Windows Update download", "Updates are large transfers from known Microsoft endpoints."),
   ("A SYN scan", "These are completed sessions with data, not SYN probes across ports.")],
  "Beaconing detection: periodicity (with jitter), consistent byte counts, rare or young domains.",
  "C2 indicators",
  code="Time      Src          Dst                Port  Bytes out  Bytes in\n09:00:03  10.4.2.19    185.243.115.84     443   412        1320\n09:01:02  10.4.2.19    185.243.115.84     443   409        1320\n09:02:04  10.4.2.19    185.243.115.84     443   415        1320\n09:03:03  10.4.2.19    185.243.115.84     443   411        1320\n(destination first seen today; no other internal hosts contact it)")

Q(2, "2.8", "M", "Multiple select",
  "Which TWO behaviors are strong indicators of ransomware activity on a Windows host? (Choose two.)",
  [("Execution of vssadmin delete shadows /all /quiet", "Deleting Volume Shadow Copies prevents easy recovery and commonly precedes encryption."),
   ("A single process renaming hundreds of files with a new extension within a minute", "Mass rename/encryption is the core ransomware behavior.")],
  [("A user opening a PDF from a network share", "Ordinary activity without other context."),
   ("A scheduled Windows Update installation", "Normal patch activity."),
   ("DNS queries to the corporate domain controller", "Normal domain operations.")],
  "Shadow copy deletion is often the last moment to contain before encryption.",
  "Ransomware indicators")

Q(2, "2.8", "E", "Multiple choice",
  "Which malware type self-propagates across networks without user interaction?",
  ("Worm", "Worms spread autonomously by exploiting network services."),
  [("Virus", "Viruses attach to host files and need user action to spread."),
   ("Trojan", "Trojans masquerade as legitimate software and rely on users to run them."),
   ("Logic bomb", "Logic bombs trigger on conditions; they do not propagate.")],
  "Self-propagation is the worm's defining trait (e.g., WannaCry via SMB).",
  "Malware types")

Q(2, "2.9", "M", "Log interpretation",
  "What technique do the DNS queries in the exhibit most likely represent?",
  ("DNS tunneling used for data exfiltration or C2", "Long, high-entropy subdomain labels and TXT queries to one domain encode data inside DNS."),
  [("DGA domain generation", "DGA produces many different second-level domains, often with NXDOMAIN; here one domain receives encoded subdomains."),
   ("DNS amplification", "Amplification floods a victim with large responses; these are outbound queries from one host."),
   ("Normal CDN resolution", "CDN names are not random, Base32-like strings in TXT queries.")],
  "Detect with query length, entropy, volume per domain, and TXT record ratios.",
  "Evasion: DNS tunneling",
  code="10.3.7.21 TXT? mzxw6ytboi2gk3tfmvzgi4q.dGhpcyBpcyBkYXRh.data.cdn-sync.example.top\n10.3.7.21 TXT? nbswy3dpeb3w64tmmqqgc3tf.aGVsbG8gd29ybGQ.data.cdn-sync.example.top\n10.3.7.21 TXT? orsxg5bamfzwk4tbnfzgi3a.c2VjcmV0cw.data.cdn-sync.example.top\n... 9,412 similar queries in 1 hour")

Q(2, "2.9", "M", "Multiple choice",
  "An attacker routes C2 traffic through a chain of compromised hosts and commercial VPN services. Which evasion category is this?",
  ("Proxies", "Relaying through intermediaries hides the true C2 server and the attacker's origin."),
  [("Encryption", "VPNs encrypt, but the question emphasizes chaining intermediaries to hide origin."),
   ("Encoding", "Encoding transforms data representation."),
   ("Fragmentation", "Fragmentation splits packets to evade reassembly-based inspection.")],
  "Blueprint 2.9 names tunneling, encryption, and proxies as evasion methods.",
  "Evasion: proxies")

Q(2, "2.10", "E", "Multiple choice",
  "Alice wants to send Bob a message only Bob can read and also prove it came from her. Which keys does she use?",
  ("Bob's public key to encrypt and Alice's private key to sign", "Encrypt to the recipient's public key; sign with your own private key."),
  [("Alice's public key to encrypt and Bob's private key to sign", "Alice never has Bob's private key."),
   ("Bob's private key to encrypt and Alice's public key to sign", "Bob's private key is never shared; signing uses a private key."),
   ("A shared AES key for both purposes", "A shared symmetric key cannot provide non-repudiation.")],
  "Public keys are shared; private keys never leave their owner.",
  "Asymmetric cryptography")

Q(2, "2.10", "M", "Multiple choice",
  "Why do enterprises deploying TLS inspection on a proxy install the proxy's CA certificate on managed endpoints?",
  ("So endpoints trust the certificates the proxy generates when it decrypts and re-encrypts sessions", "The proxy acts as a trusted man-in-the-middle; without its CA in the trust store, browsers would show errors."),
  [("So the proxy can read the endpoints' private keys", "Private keys are never transferred; that is not how interception works."),
   ("To disable certificate validation on endpoints", "Validation remains on; the proxy's CA is simply trusted."),
   ("Because TLS 1.3 requires a client certificate", "TLS 1.3 does not require client certificates by default.")],
  "Certificate-pinned applications break under interception and are typically exempted.",
  "Impact of certificates on visibility")

Q(2, "2.11", "M", "Multiple choice",
  "Which TLS 1.2 cipher suite provides perfect forward secrecy with authenticated encryption?",
  ("TLS_ECDHE_RSA_WITH_AES_256_GCM_SHA384", "ECDHE generates ephemeral keys (PFS); AES-GCM is an AEAD cipher; RSA authenticates the server."),
  [("TLS_RSA_WITH_AES_256_CBC_SHA", "RSA key transport has no forward secrecy."),
   ("TLS_RSA_WITH_RC4_128_MD5", "No PFS, and RC4 and MD5 are broken."),
   ("TLS_DH_anon_WITH_AES_128_GCM_SHA256", "Anonymous DH provides no server authentication, allowing MITM.")],
  "Read the suite left to right: key exchange, authentication, bulk cipher and mode, hash.",
  "Cipher suites and key exchange")

Q(2, "2.11", "M", "Multiple choice",
  "In an X.509 v3 server certificate, which field does a modern browser compare to the hostname in the URL?",
  ("Subject Alternative Name (SAN)", "Browsers validate hostnames against the SAN extension; the CN is legacy."),
  [("Issuer", "The issuer identifies the signing CA."),
   ("Serial number", "Uniquely identifies the certificate within the CA."),
   ("Signature algorithm", "Indicates how the CA signed the certificate.")],
  "A name mismatch between URL and SAN is a classic phishing and MITM indicator.",
  "X.509 components")

Q(2, "2.11", "E", "Multiple choice",
  "Which PKCS standard defines the format of a certificate signing request?",
  ("PKCS #10", "PKCS #10 is the CSR format sent to a CA."),
  [("PKCS #12", "PKCS #12 bundles a certificate with its private key (.pfx/.p12)."),
   ("PKCS #7", "PKCS #7 (CMS) carries signed/encrypted data and certificate chains (.p7b)."),
   ("PKCS #1", "PKCS #1 defines RSA cryptography.")],
  "#1 RSA, #7 cert bundles, #8 private keys, #10 CSR, #12 cert + private key.",
  "PKCS")

Q(2, "2.11", "H", "Scenario",
  "During an assessment you find a server accepting TLS 1.0 and SSLv3 with 3DES cipher suites. Which recommendation addresses the protocol-version risk most directly?",
  ("Disable SSLv3, TLS 1.0, and TLS 1.1 and allow only TLS 1.2 with AEAD suites and TLS 1.3", "SSL is prohibited and TLS 1.0/1.1 are deprecated (RFC 8996); TLS 1.2+ with strong suites is the baseline."),
  [("Replace the RSA certificate with a longer validity period", "Validity has nothing to do with protocol versions; long validity is discouraged."),
   ("Enable HTTP/2 while keeping all protocol versions", "HTTP/2 does not remove weak TLS versions."),
   ("Switch the certificate's signature algorithm to MD5 for performance", "MD5 is broken and would worsen security.")],
  "Protocol version (2.11.d) and cipher suite (2.11.a) are separate findings; both matter.",
  "TLS protocol versions")

Q(2, "2.11", "M", "Multiple choice",
  "A server's private key was stolen. Which mechanism tells relying clients to stop trusting the server's certificate before it expires?",
  ("Revocation via CRL or OCSP", "The CA revokes the certificate and publishes its status through CRLs and OCSP responders."),
  [("Issuing a new CSR", "A new CSR starts a new certificate but does not invalidate the compromised one."),
   ("Changing the certificate's SAN", "Certificates cannot be edited after signing."),
   ("Increasing the RSA key length of the root CA", "Unrelated to invalidating the compromised certificate.")],
  "Revoke, reissue with a new key pair, and investigate how the key was stolen.",
  "Certificate revocation")
