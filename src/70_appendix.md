@@PART|Appendices|Technical Reference Tables|Quick reference|Ports, protocols, commands, tools, Cisco technologies, cryptography, access control, incident response and NIST terminology, attack classifications, and acronyms, each with a note on how it tends to appear in questions.

@@CH|Appendix A|appA|Ports and Protocols

| Port | Proto | Service | Security notes | How it may appear in a question |
|---|---|---|---|---|
| 20/21 | TCP | FTP data/control | Cleartext credentials and data | "Which protocol exposes credentials in a PCAP?" |
| 22 | TCP | SSH, SFTP, SCP | Encrypted admin; brute-force target | Secure replacement for Telnet |
| 23 | TCP | Telnet | Cleartext; disable | Cleartext admin protocol |
| 25 | TCP | SMTP (relay) | Spam, spoofing; open relays | Which port sends mail between servers |
| 49 | TCP | TACACS+ | Full payload encryption | RADIUS vs. TACACS+ comparison |
| 53 | UDP/TCP | DNS | Tunneling, amplification; TCP for zone transfers | DNS tunneling detection; zone transfer uses TCP |
| 67/68 | UDP | DHCP server/client | Rogue DHCP, starvation | DORA process; IP-to-MAC attribution |
| 69 | UDP | TFTP | No authentication | Config exfiltration from network devices |
| 80 | TCP | HTTP | Cleartext; web attacks | Reading HTTP requests in logs |
| 88 | TCP/UDP | Kerberos | Kerberoasting, ticket attacks | Domain authentication |
| 110 / 995 | TCP | POP3 / POP3S | Downloads mail | SMTP vs POP3 vs IMAP |
| 123 | UDP | NTP | Time sync (log correlation); amplification | Why timestamps disagree across logs |
| 135 | TCP | MS RPC endpoint mapper | Lateral movement (WMI, DCOM) | Windows remote execution |
| 137–139 | UDP/TCP | NetBIOS | Legacy; info leakage | Legacy Windows name service |
| 143 / 993 | TCP | IMAP / IMAPS | Server-side mailbox | Synced mailbox protocol |
| 161 / 162 | UDP | SNMP / traps | v1/v2c cleartext communities | Which SNMP version is secure (v3) |
| 389 / 636 | TCP | LDAP / LDAPS | Directory queries; enumeration | Secure LDAP port |
| 443 | TCP (UDP for QUIC) | HTTPS / TLS VPN / HTTP/3 | Encryption blinds inspection | Visibility impact of encryption |
| 445 | TCP | SMB | Ransomware/worm spread (EternalBlue), lateral movement | Block SMB at perimeter |
| 465 / 587 | TCP | SMTPS / submission | Authenticated client submission | Client vs. server SMTP |
| 500 / 4500 | UDP | IKE / IPsec NAT-T | VPN negotiation | IPsec with NAT |
| 514 | UDP/TCP | Syslog | Unencrypted, spoofable over UDP | Log transport; secure syslog = 6514 TLS |
| 1433 / 3306 / 5432 | TCP | MS SQL / MySQL / PostgreSQL | Should never face internet | Exposed database |
| 1812 / 1813 | UDP | RADIUS auth / accounting | Password-only encryption | Network access AAA |
| 2055, 9995/9996 / 4739 | UDP | NetFlow (common) / IPFIX | Flow export | Flow collector configuration |
| 3389 | TCP/UDP | RDP | Brute force, ransomware initial access | Logon type 10 |
| 4444 | TCP | Common default for Metasploit handlers | Suspicious listener | Unexpected listening port |
| 5060 / 5061 | UDP/TCP | SIP / SIP-TLS | VoIP fraud | VoIP signaling |
| 5985 / 5986 | TCP | WinRM HTTP / HTTPS | PowerShell remoting lateral movement | Remote management |
| 6514 | TCP | Syslog over TLS | Secure log transport | Encrypted syslog |
| 6667 | TCP | IRC | Legacy botnet C2 | Old-style botnet indicator |
| 8080 / 8443 | TCP | Alternate HTTP / HTTPS, proxies | Admin consoles | Non-standard web ports |
| 853 | TCP | DNS over TLS | Bypasses DNS monitoring | Encrypted DNS visibility |

Port ranges: **well-known 0–1023**, **registered 1024–49151**, **dynamic/ephemeral 49152–65535** (IANA; Linux defaults to 32768–60999).

@@CH|Appendix B|appB|Linux Commands

| Command | Purpose | How it may appear |
|---|---|---|
| `ps aux` / `ps -ef --forest` | List processes / tree | Find a suspicious parent-child pair |
| `top`, `htop` | Live resource use | Cryptominer CPU spike |
| `ss -tulpn` / `netstat -tulpn` | Listening sockets with PIDs | Identify the process on an unexpected port |
| `lsof -i :4444` | Process using a port | Same, alternative tool |
| `who`, `w`, `last`, `lastb` | Current users, login history, failed logins | Which command shows failed logins |
| `id`, `whoami`, `sudo -l` | Identity and sudo rights | Privilege context |
| `cat /etc/passwd`, `sudo cat /etc/shadow` | Accounts / password hashes | Where hashes are stored |
| `find / -perm -4000` | SUID files | Privilege escalation hunting |
| `find / -mtime -1` | Recently modified files | Scope file changes |
| `grep -E`, `awk`, `cut`, `sort`, `uniq -c` | Text/log processing | Count failed logins by IP |
| `tail -f /var/log/auth.log` | Follow a log live | Real-time monitoring |
| `journalctl -u ssh --since today` | systemd journal | Logs on systemd hosts |
| `crontab -l`, `ls /etc/cron.*`, `systemctl list-timers` | Scheduled jobs | Persistence |
| `systemctl status \| enable \| disable <svc>` | Manage services | Malicious service |
| `chmod`, `chown` | Permissions, ownership | Read `rwxr-x---` = 750 |
| `sha256sum`, `md5sum` | Hash files | IOC matching, evidence integrity |
| `file`, `strings`, `xxd`, `hexdump` | Identify and inspect files | Magic bytes, embedded URLs |
| `tcpdump -nn -i eth0 -w f.pcap` | Packet capture | BPF filter syntax |
| `dig`, `nslookup`, `host`, `whois` | DNS and registration lookups | Investigate a domain |
| `ip a`, `ip route`, `ip neigh` | Interfaces, routes, ARP | Network config / ARP cache |
| `iptables -L -n -v`, `nft list ruleset`, `ufw status` | Host firewall | Host-based firewall |
| `ausearch`, `aureport` | auditd queries | Linux auditing |
| `dd`, `dc3dd` | Bitstream imaging | Forensic acquisition |
| `curl -I`, `wget` | Fetch URLs | Attacker download in logs |
| `base64 -d` | Decode Base64 | Deobfuscate payloads |

@@CH|Appendix C|appC|Windows Security Tools and Commands

| Tool / command | Purpose | How it may appear |
|---|---|---|
| Event Viewer (`eventvwr.msc`), `wevtutil`, `Get-WinEvent` | View and query event logs | Interpret 4624/4625/4688 |
| Task Manager, `tasklist /v /svc` | Processes and services | Services inside svchost |
| `netstat -anob` | Connections with PID and binary | Map connection to process |
| `Get-NetTCPConnection` | PowerShell connections | Same |
| `Get-Process`, `Get-CimInstance Win32_Process` | Processes with command lines | Parent PID analysis |
| `services.msc`, `sc query`, `Get-Service` | Services | Malicious service |
| `schtasks /query /v` | Scheduled tasks | Persistence |
| `regedit`, `reg query` | Registry | Run keys |
| `net user`, `net localgroup administrators` | Accounts and groups | Backdoor admin account |
| `whoami /all` | Token, groups, privileges | Privilege context |
| `ipconfig /all`, `/displaydns`, `arp -a`, `route print` | Network config and caches | Volatile data collection |
| `Get-FileHash` / `certutil -hashfile` | Hash a file | IOC matching |
| `certutil -urlcache` (abused) | LOLBin download | Living off the land |
| `gpresult /r` | Applied Group Policy | Configuration verification |
| `auditpol /get /category:*` | Audit policy | Why an event was not logged |
| Windows Defender Firewall (`wf.msc`, `New-NetFirewallRule`) | Host firewall | Per-application rules |
| Microsoft Defender Antivirus (`Get-MpThreatDetection`) | AV detections | Threat name and action |
| AppLocker / App Control for Business | Application allowlisting | Allowlist vs. blocklist |
| BitLocker (`manage-bde -status`) | Full-volume encryption | Data at rest |
| Sysinternals: Process Explorer, Autoruns, TCPView, Procmon, Sigcheck, Sysmon | Deep inspection, persistence, monitoring | Which tool shows all autostart locations (Autoruns) |
| PowerShell logging (4103, 4104, transcription) | Script visibility | Decoded malicious script |

@@CH|Appendix D|appD|Network Monitoring and Analysis Tools

| Tool | Data produced | How it may appear |
|---|---|---|
| Wireshark / TShark | Full packet capture analysis | Follow stream, Export Objects, display filters |
| tcpdump | Full packet capture (CLI) | BPF capture filters |
| NetFlow / IPFIX collectors (Cisco Secure Network Analytics) | Session/flow data, behavioral analytics | Who talked to whom, data loss |
| Snort / Suricata | IDS/IPS alerts (SID, rev, classification) | Map alert format to IDS |
| Zeek (formerly Bro) | Transaction logs (conn, dns, http, ssl, files) | Transaction and metadata examples |
| Security Onion | Integrated NSM distribution (Suricata, Zeek, Elastic) | Lab platform |
| SIEM (Splunk, Elastic, Microsoft Sentinel, QRadar) | Correlated alerts and searches | SIEM vs. SOAR |
| SOAR (Cisco XDR automation, Splunk SOAR, XSOAR) | Playbook execution logs | Runbook automation |
| Nmap | Port and service scan results | Recognize scan traffic and flags |
| Vulnerability scanners (Nessus, Qualys, OpenVAS) | Vulnerability findings with CVSS | Credentialed vs. non-credentialed |
| Sandboxes (Cisco Secure Malware Analytics, Cuckoo-family) | Behavioral reports, threat score | Interpret detonation output |
| Network TAP / SPAN | Copy of traffic for sensors | Tap vs. SPAN reliability |
| SNMP managers | Device health, traps | SNMPv3 security |
| Syslog servers | Centralized logs | Severity levels |

@@CH|Appendix E|appE|Cisco Security Technologies

| Current name (former name) | Function | How it may appear |
|---|---|---|
| **Cisco Secure Firewall ASA** | Stateful firewall, VPN headend; security levels | `%ASA-` syslog messages; stateful inspection |
| **Cisco Secure Firewall Threat Defense / Management Center** (Firepower NGFW / FMC) | NGFW: AVC, IPS (Snort), URL filtering, file/malware, TLS decryption | NGFW data types; intrusion events |
| **Cisco Secure Web Appliance** (WSA) | Web proxy, URL filtering, malware scanning | Proxy/transaction logs |
| **Cisco Secure Email Gateway** (ESA) / **Secure Email Threat Defense** | Email filtering, reputation, SPF/DKIM/DMARC, outbreak filters | Email content filtering |
| **AVC / NBAR2** | Application identification and control by DPI | App visibility regardless of port |
| **Cisco Secure Endpoint** (AMP for Endpoints) | EPP/EDR, retrospective detection, host isolation | Agent-based protection |
| **Cisco Secure Network Analytics** (Stealthwatch) | NetFlow behavioral analytics, Encrypted Traffic Analytics | Flow-based anomaly detection |
| **Cisco Secure Malware Analytics** (Threat Grid) | Sandbox / detonation | Interpret sandbox output |
| **Cisco Umbrella** | DNS-layer security, SIG/SWG, CASB | Block malicious domains at resolution |
| **Cisco ISE** | NAC, 802.1X, posture, RADIUS and TACACS+, TrustSec SGTs | Access control, containment via CoA |
| **Cisco Duo** | MFA, device trust, Zero Trust workforce access | MFA and Zero Trust |
| **Cisco Secure Client** (AnyConnect) | VPN and endpoint modules | Remote access VPN |
| **Cisco XDR** (SecureX, retired) | Correlation and response across Cisco and third-party telemetry | XDR concept |
| **Cisco Talos** | Threat intelligence research | Source of reputation and signatures |
| **Cisco Secure Workload** (Tetration) | Microsegmentation and workload protection | Zero Trust workload |
| **Splunk** (acquired by Cisco, 2024) | SIEM / SOAR / observability | SIEM role |

@@CH|Appendix F|appF|Cryptographic Algorithms

| Algorithm | Type | Key/output size | Status | How it may appear |
|---|---|---|---|---|
| AES | Symmetric block | 128/192/256-bit keys | Strong (GCM preferred) | Bulk encryption; AES-GCM provides integrity too |
| ChaCha20-Poly1305 | Symmetric stream AEAD | 256-bit | Strong (TLS 1.3) | Mobile-friendly cipher suite |
| 3DES | Symmetric block | 168-bit nominal | Deprecated (NIST disallowed after 2023) | Weak cipher suite indicator |
| DES | Symmetric block | 56-bit | Broken | Weak |
| RC4 | Symmetric stream | Variable | Broken (prohibited in TLS) | Weak cipher suite |
| RSA | Asymmetric | ≥2048-bit (3072 for longer term) | Strong at adequate size; vulnerable to future quantum | Key transport (no PFS), signatures, certificates |
| ECC (ECDSA, ECDH, X25519, Ed25519) | Asymmetric | 256-bit ≈ RSA-3072 strength | Strong | Smaller keys, ECDHE for PFS |
| Diffie-Hellman (DHE) | Key agreement | ≥2048-bit groups | Strong if ephemeral | Forward secrecy |
| ML-KEM / ML-DSA (FIPS 203/204, 2024) | Post-quantum KEM / signature | — | New NIST standards | Awareness for CISSP |
| SHA-256 / SHA-384 / SHA-512 | Hash (SHA-2) | 256/384/512-bit | Strong | IOC hashes, signatures |
| SHA-3 | Hash | Variable | Strong | Alternative design to SHA-2 |
| SHA-1 | Hash | 160-bit | Collisions demonstrated (2017) | Deprecated in certificates |
| MD5 | Hash | 128-bit | Broken for collisions | Still used as file IDs; never for signatures |
| HMAC | Keyed hash | Depends on hash | Strong with SHA-2 | Integrity + authenticity with shared key |
| bcrypt / scrypt / Argon2 / PBKDF2 | Password hashing (slow, salted) | — | Recommended for passwords | Why fast hashes are poor for passwords |

@@CH|Appendix G|appG|Access Control Models

| Model | Decision basis | Who controls | Example | Question clue |
|---|---|---|---|---|
| DAC | Owner's choice | Owner | NTFS, `chmod` | "creator/owner grants access" |
| MAC | Labels vs. clearance | System/policy | SELinux, military | "classification", "clearance", "labels" |
| Nondiscretionary | Central administration | Administrator | Centrally assigned access | "centrally controlled, not by owner" |
| RBAC (role) | Job role | Administrator | HR role, nurse role | "job function", "position" |
| Rule-based | Global rules | Administrator | Firewall ACL | "applies to all users", "ACL" |
| Time-based | Time window | Administrator | Shift hours | "during business hours only" |
| ABAC | Attributes + environment | Policy engine | Dept + device + location | "multiple attributes", "context" |

@@CH|Appendix H|appH|Incident Response and NIST Terminology

| Term | Meaning | How it may appear |
|---|---|---|
| Event | Any observable occurrence | Event vs. incident |
| Incident | Violation or imminent threat of violation of security policy | Classification |
| Precursor / indicator | Sign an incident may occur / has occurred | Detection phase |
| Preparation | Build capability, prevent incidents | Jump kit, tabletop |
| Detection & Analysis | Validate, scope, prioritize, document, notify | TP/FP decision |
| Containment | Limit damage (short- and long-term) | Isolate host |
| Eradication | Remove cause and artifacts | Remove malware, patch |
| Recovery | Restore operations, monitor | Restore backups |
| Post-incident activity | Lessons learned, evidence retention, metrics | Lessons-learned meeting |
| Functional / information impact; recoverability | Prioritization factors | Severity decision |
| Jump kit | Portable IR toolkit | Preparation |
| CSIRT / PSIRT / CERT | Incident team / product vulnerability team / national or coordination center | Team identification |
| Chain of custody | Evidence handling record | Admissibility |
| Order of volatility | Collection sequence | RAM before disk |
| Collection, Examination, Analysis, Reporting | SP 800-86 forensic phases | Phase identification |
| TLP | Information sharing markings | RED/AMBER/GREEN/CLEAR |
| Dwell time / TTD / TTC / TTR | Metrics | Scope relationship |
| CSF 2.0 Functions | Govern, Identify, Protect, Detect, Respond, Recover | Framework mapping |
| SP 800-61 / 800-86 / 800-92 / 800-207 / 800-30 / 800-53 / 800-171 / 800-122 | IR / forensics / log management / Zero Trust / risk assessment / controls / CUI / PII | Match publication to topic |
| RMF (SP 800-37) | Prepare, Categorize, Select, Implement, Assess, Authorize, Monitor | CISSP bridge |

@@CH|Appendix I|appI|Attack Classifications

| Attack | Category | Primary property hit | Key indicator | Key defense |
|---|---|---|---|---|
| Phishing / spear / whaling / BEC | Social engineering | C (credentials), I (fraud) | DMARC fail, look-alike domains, urgency | Training, DMARC, out-of-band verification, FIDO2 |
| Deepfake voice/video | Social engineering (AI) | I (fraudulent authorization) | Unusual request via voice/video | Callback procedures, multi-person approval |
| SYN flood | Network DoS (protocol) | A | Half-open connections | SYN cookies, rate limiting |
| DNS/NTP amplification | Network DDoS (volumetric) | A | Large UDP responses from many servers | Upstream scrubbing, BCP 38 |
| ARP poisoning | Network MITM | C, I | Duplicate IP-MAC | DAI + DHCP snooping |
| DNS poisoning | Network MITM | C, I | Wrong answers | DNSSEC |
| SQL injection | Web | C, I | `' OR 1=1`, `UNION SELECT` | Parameterized queries, WAF |
| Command injection | Web | C, I, A | `;`, `\|`, `$()` in parameters | Avoid shell, allowlist input |
| XSS (reflected/stored/DOM) | Web (client) | C (sessions), I | `<script>`, `onerror=` | Output encoding, CSP, HttpOnly |
| Directory traversal | Web | C | `../`, `%2e%2e/` | Canonicalize paths, least privilege |
| Buffer overflow | Endpoint/application | C, I, A | Crashes, long repeated input, NOP sleds | ASLR, DEP, canaries, safe languages |
| Ransomware | Endpoint malware | A (+C with exfil) | Shadow copy deletion, mass renames | Offline backups, EDR, MFA, patching |
| C2 beaconing | Post-exploitation | C | Periodic connections, DGA | Egress filtering, DNS security |
| Credential dumping | Post-exploitation | C | LSASS access | Credential Guard, EDR |
| Pass-the-hash / ticket | Lateral movement | C | NTLM logons type 3 across hosts | Disable NTLM, LAPS, tiering |
| Password spraying | Credential attack | C | Few attempts across many accounts | MFA, smart lockout |
| DNS tunneling | Evasion/exfil | C | Long, high-entropy queries | DNS analytics |

@@CH|Appendix J|appJ|Security Acronyms

| Acronym | Expansion | Acronym | Expansion |
|---|---|---|---|
| AAA | Authentication, Authorization, Accounting | IOA / IOC | Indicator of Attack / Compromise |
| ABAC | Attribute-Based Access Control | IPS / IDS | Intrusion Prevention / Detection System |
| ACL | Access Control List | IPFIX | IP Flow Information Export |
| AES | Advanced Encryption Standard | KEV | Known Exploited Vulnerabilities (CISA) |
| ALE / SLE / ARO | Annualized / Single Loss Expectancy; Annualized Rate of Occurrence | MAC | Mandatory Access Control / Media Access Control |
| APT | Advanced Persistent Threat | MDM | Mobile Device Management |
| ASLR | Address Space Layout Randomization | MFA | Multi-Factor Authentication |
| ATT&CK | Adversarial Tactics, Techniques, and Common Knowledge | MITM / AiTM | Man / Adversary-in-the-Middle |
| AVC | Application Visibility and Control | NAC | Network Access Control |
| BEC | Business Email Compromise | NAT / PAT | Network / Port Address Translation |
| BPF | Berkeley Packet Filter | NGFW | Next-Generation Firewall |
| C2 | Command and Control | NIST | National Institute of Standards and Technology |
| CA / RA | Certificate / Registration Authority | NVD | National Vulnerability Database |
| CASB | Cloud Access Security Broker | OCSP | Online Certificate Status Protocol |
| CMMC | Cybersecurity Maturity Model Certification | PFS | Perfect Forward Secrecy |
| CRL / CSR | Certificate Revocation List / Signing Request | PHI / PII / PSI | Protected Health / Personally Identifiable / Personal Security Information |
| CSF | Cybersecurity Framework | PKI / PKCS | Public Key Infrastructure / Public-Key Cryptography Standards |
| CSIRT / PSIRT | Computer / Product Security Incident Response Team | RBAC | Role-Based (or Rule-Based) Access Control |
| CSPM | Cloud Security Posture Management | SAN | Subject Alternative Name |
| CVE / CWE / CVSS | Common Vulnerabilities and Exposures / Weakness Enumeration / Vulnerability Scoring System | SIEM | Security Information and Event Management |
| DAC | Discretionary Access Control | SOAR | Security Orchestration, Automation, and Response |
| DAI | Dynamic ARP Inspection | SOC | Security Operations Center |
| DDoS | Distributed Denial of Service | SPAN | Switched Port Analyzer |
| DEP | Data Execution Prevention | SPF / DKIM / DMARC | Sender Policy Framework / DomainKeys Identified Mail / Domain-based Message Authentication, Reporting and Conformance |
| DGA | Domain Generation Algorithm | STIX / TAXII | Structured Threat Information eXpression / Trusted Automated eXchange of Intelligence Information |
| DLP | Data Loss Prevention | TACACS+ | Terminal Access Controller Access-Control System Plus |
| DMZ | Demilitarized Zone | TLS | Transport Layer Security |
| DPI | Deep Packet Inspection | TLP | Traffic Light Protocol |
| EDR / XDR | Endpoint / Extended Detection and Response | TTP | Tactics, Techniques, and Procedures |
| EPSS | Exploit Prediction Scoring System | UEBA | User and Entity Behavior Analytics |
| FIM | File Integrity Monitoring | WAF | Web Application Firewall |
| FPC | Full Packet Capture | ZTNA | Zero Trust Network Access |
| HIDS / NIDS | Host / Network Intrusion Detection System | 5-tuple | src IP, src port, dst IP, dst port, protocol |
