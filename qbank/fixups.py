"""Balance option lengths so the correct answer is not identifiable by length alone.
Each entry: correct-option prefix -> (new correct text or None, {wrong-option prefix: new wrong text})."""
import core

FIX = {
 "Agentless, network-based": ("Agentless monitoring from the network, e.g., NetFlow and an IDS on a tap", {
     "Deploying an EDR agent": "Deploying an EDR agent with tamper protection on each camera and controller"}),
 "Executing playbooks that": ("Orchestrating actions across tools with automated playbooks", {
     "Collecting logs from many": "Collecting and retaining logs from many different sources",
     "Correlating events across": "Correlating events across sources into prioritized alerts"}),
 "Containers share the host kernel": ("Containers share the host's kernel, so one escape can expose every container", {
     "Containers always run with root": "Containers always run as root, so every process already has full privileges",
     "Containers cannot be patched": "Container images cannot be patched once built, so flaws persist indefinitely"}),
 "Automatically executing documented": ("Automatically executing documented response steps, usually via SOAR", {
     "Writing new IDS signatures": "Writing and testing new IDS signatures derived from threat intelligence",
     "Creating a hypothesis": "Creating a hypothesis and searching telemetry for hidden adversaries"}),
 "TACACS+ uses TCP 49": ("TACACS+ uses TCP 49, encrypts the full payload, and separates AAA functions", {
     "RADIUS uses TCP 49": "RADIUS uses TCP 49, encrypts the full payload, and is Cisco proprietary"}),
 "It typically produces more false positives": ("It tends to generate more false positives as normal behavior drifts", {
     "It cannot detect zero-day": "It cannot detect zero-day attacks because it depends on known patterns",
     "It requires a signature update": "It requires a vendor signature update for every newly discovered threat"}),
 "No implicit trust is granted": ("No implicit trust by network location; every session is verified", {
     "All internal traffic is trusted": "Internal traffic is trusted once a user passes the perimeter firewall",
     "Users authenticate once per day": "Users authenticate once per day and are then trusted network-wide",
     "Zero Trust replaces the need": "Strong identity verification replaces the need for logging and monitoring"}),
 "Disabling unused services": ("Disabling unused services and closing unneeded ports", {
     "Raising the CVSS environmental": "Raising the CVSS environmental score of the exposed server",
     "Subscribing to a threat": "Subscribing to a commercial threat intelligence feed"}),
 "The application identity of a session": ("Application identity regardless of port, plus user and URL category", {
     "Source and destination IP": "Source and destination IP addresses and ports for each connection",
     "Whether a connection was": "Whether each connection was permitted or denied, and by which rule",
     "NAT translations for": "NAT translations and connection teardown byte counts for outbound sessions"}),
 "PAT translation logs matching": (None, {
     "A reverse DNS lookup": "A reverse DNS (PTR) lookup of the shared public address 203.0.113.9",
     "The destination MAC address": "The destination MAC address recorded in the partner's packet capture"}),
 "Traffic flows directly among": ("Many-to-many traffic on dynamic ports is hard to identify and control", {
     "P2P always uses TCP port 80": "P2P always uses TCP port 80, so it blends perfectly with normal web traffic",
     "P2P traffic cannot be captured": "P2P traffic cannot be captured by taps or SPAN ports at all",
     "P2P requires a central server": "P2P requires a central server that logs and encrypts all transfers"}),
 "The traffic is VXLAN-encapsulated": ("VXLAN encapsulation; the sensor is not decoding inner frames", {
     "TCP 4789 is reserved": "TCP 4789 is reserved for IPsec, so the payload is encrypted"}),
 "The TLS certificate subject": ("Certificate subject, issuer, and SNI of a TLS session", {
     "The decrypted HTTP body": "The decrypted HTTP body of the same session",
     "An IPS drop event": "An IPS drop event for signature 2024897",
     "Average megabits per second": "Average megabits per second per hour on the WAN link"}),
 "ARP poisoning; mitigate": ("ARP poisoning; Dynamic ARP Inspection with DHCP snooping", {
     "MAC flooding; mitigate": "MAC flooding; mitigate with BPDU guard on access ports",
     "DNS poisoning; mitigate": "DNS cache poisoning; mitigate with DNSSEC validation"}),
 "Command injection; the 200 response": ("Command injection; the 200 and size suggest /etc/passwd was returned", {}),
 "Stored XSS; mark session": ("Stored XSS; HttpOnly cookies and output encoding", {
     "SQL injection; enable": "SQL injection; enable a host-based firewall on the server",
     "CSRF; disable TLS": "CSRF; disable TLS so the WAF can inspect the comment"}),
 "Mandatory out-of-band verification": ("Out-of-band callback to a known number plus dual approval", {
     "Advanced spam filtering": "Advanced spam filtering with attachment sandboxing",
     "Training users to spot poor": "Training clerks to spot poor grammar and unusual phrasing",
     "Endpoint antivirus": "Endpoint antivirus with real-time behavioral monitoring"}),
 "A stack-based buffer overflow": ("A stack buffer overflow that overwrote the return address", {
     "A SQL injection attempt": "A SQL injection attempt against the service's database",
     "A successful XSS payload": "A successful stored XSS payload rendered by the service",
     "A DNS amplification attack": "A DNS amplification attack exhausting the service's sockets"}),
 "DNS tunneling used for": ("DNS tunneling", {}),
 "So endpoints trust the certificates": ("So endpoints trust certificates the proxy issues while intercepting", {
     "So the proxy can read": "So the proxy can retrieve the endpoints' private keys",
     "To disable certificate validation": "To disable certificate validation on the managed endpoints",
     "Because TLS 1.3 requires": "Because TLS 1.3 requires a client certificate from every endpoint"}),
 "Disable SSLv3, TLS 1.0": ("Disable SSLv3 and TLS 1.0/1.1; allow only TLS 1.2 (AEAD) and 1.3", {
     "Replace the RSA certificate": "Replace the RSA certificate with one that has a longer validity period",
     "Enable HTTP/2 while": "Enable HTTP/2 while keeping all existing protocol versions available"}),
 "It can observe activity on the host": ("It sees host activity after decryption and its actual effect", {
     "It monitors traffic for every": "It monitors traffic for every host on the network segment",
     "It cannot be disabled": "It cannot be disabled, even by an attacker with administrator rights",
     "It requires no software": "It requires no software or configuration on the endpoint"}),
 "A successful RDP logon": ("A successful RDP logon by Administrator from an external IP", {
     "A failed network logon": "A failed network logon to the administrator account over SMB",
     "A scheduled task running": "A scheduled task running under the administrator account",
     "The Security log being": "The Security audit log being cleared by the administrator"}),
 "Treat it as possible anti-forensics": ("Treat it as possible anti-forensics: the Security log was cleared", {
     "Ignore it; 1102": "Ignore it; 1102 is logged whenever a service starts normally",
     "It indicates a successful": "It indicates a successful interactive logon to the controller",
     "It indicates a new user": "It indicates a new user account was created in the domain"}),
 "The SUID bit makes it": ("SUID: it runs with root's privileges whoever executes it", {
     "The sticky bit prevents": "The sticky bit prevents other users from deleting the file",
     "It can only be executed": "It can only be executed by the root user or the root group"}),
 "To record every person who": ("To document every handler and transfer of evidence, preserving integrity", {
     "To list all indicators": "To list all indicators of compromise found during the investigation",
     "To determine the threat actor": "To determine the threat actor's identity and likely motivation",
     "To encrypt evidence for": "To encrypt evidence so only authorized examiners can open it"}),
 "Such artifacts are easily planted": ("These artifacts are easily faked; attribution needs independent evidence", {
     "Attribution is never useful": "Attribution is never useful to defenders, so it should not be attempted",
     "Compile times are encrypted": "Compile times are encrypted in the binary and cannot be read reliably",
     "Only law enforcement": "Only law enforcement agencies may record attribution conclusions"}),
 "Identifying which systems, accounts": ("Identifying affected systems, accounts, and data defines scope and impact", {
     "Assets identify the threat actor": "Assets reveal the threat actor's nationality and sponsoring government",
     "Assets are only relevant": "Assets matter only for insurance claims after the incident closes",
     "Assets replace the need": "Asset records replace the need for chain of custody documentation"}),
 "A successful SSH brute force": ("A successful SSH brute force followed by sudo; contain the host", {
     "A failed brute force with no": "A failed brute force with no success; no further action is needed",
     "An authorized administrator": "An authorized administrator performing late-night maintenance",
     "A SYN flood against SSH": "A SYN flood exhausting connection slots on the SSH daemon"}),
 "Review and approve or reject": ("Decide on the pending conditional-access block of the source IP", {
     "Manually revoke tokens": "Manually revoke refresh tokens for the three compromised users",
     "Re-run enrichment because": "Re-run enrichment because the reputation lookup failed",
     "Close the case as a false": "Close the case as a false positive caused by expired passwords"}),
 "A living-off-the-land download": ("Excel launching certutil to download an executable (LOLBin abuse)", {
     "A routine certificate renewal": "A routine certificate renewal initiated by IT through Office",
     "A Windows Update process": "A Windows Update component fetching a cumulative update",
     "A failed logon": "A failed logon attempt recorded for the user mlee"}),
 "A directory traversal attempt": ("Directory traversal; the second request may have succeeded", {
     "SQL injection that dumped": "SQL injection that dumped the user table on the second request",
     "Reflected XSS": "Reflected XSS delivered through the encoded path segments",
     "A legitimate health check": "A legitimate load-balancer health check from a monitoring tool"}),
 "Creation of the HKCU Run value": ("The HKCU Run value 'Updater' pointing to svch0st.exe", {
     "HTTP POST to gate.php": "The HTTP POST to gate.php repeated every 60 seconds",
     "Word spawning PowerShell": "Word spawning PowerShell with an encoded command"}),
 "The malware detected the sandbox": ("It detected the sandbox or waited out the analysis window", {
     "Sandboxes cannot analyze": "Sandboxes cannot analyze Windows executables",
     "The hash changed while": "The file's hash changed while it was in the sandbox",
     "EDR cannot see network": "EDR misattributed another process's network connections"}),
 "MD5 is vulnerable to practical": ("MD5 has practical collisions; SHA-256 does not", {
     "SHA-256 hashes are shorter": "SHA-256 hashes are shorter and easier to share",
     "MD5 cannot be computed": "MD5 cannot be computed on modern Windows systems",
     "SHA-256 encrypts the file": "SHA-256 also encrypts the file for safe sharing"}),
 "Block the domain at DNS and proxy": ("Block it at DNS/proxy and search logs for other hosts' contact", {
     "Add the URL to the email": "Add the URL to the email gateway allowlist to reduce false positives",
     "Ignore it because the domain": "Ignore it, because domains containing 'cdn' belong to content networks",
     "Submit it as a hash": "Submit it to antivirus as a file hash for signature creation"}),
 "Lateral movement: one workstation": ("Lateral movement via network logons from one host to many servers", {
     "A user unlocking": "A user repeatedly unlocking their own workstation after screen lock",
     "Normal RDP sessions": "Normal RDP sessions launched from the IT jump server",
     "Scheduled tasks on each": "Scheduled tasks running on each server under a service account"}),
 "A false positive; tune the signature": ("A false positive; tune the rule instead of repeatedly closing it", {
     "A true positive; block the user": "A true positive; block the user and reset their password",
     "A false negative; add more": "A false negative; add more SQL injection signatures",
     "Benign; no change needed": "Benign; the activity is authorized, so no change is needed"}),
 "Identifying and blocking a specific": (None, {
     "Allowing return traffic for": "Allowing return traffic for sessions initiated from inside",
     "Denying traffic from a specific": "Denying all traffic from a specific source IP address",
     "Tracking TCP sequence numbers": "Tracking TCP sequence numbers and connection state"}),
 "It permits any TCP packet with": ("It passes any TCP packet with ACK or RST set, which is easily forged", {
     "It blocks all return traffic": "It blocks all return traffic for outbound sessions",
     "It only applies to UDP": "It only applies to UDP traffic, not TCP sessions",
     "It requires DPI licensing": "It requires a DPI license and adds significant latency"}),
 "SPAN may drop mirrored packets": ("SPAN can drop mirrored packets under load; a tap copies everything", {
     "Taps allow the IDS to block": "Taps let the IDS block malicious traffic in real time",
     "SPAN encrypts mirrored": "SPAN encrypts mirrored traffic, so the IDS cannot read it",
     "Taps add an IP address": "Taps add an IP address so the IDS can be managed in-band"}),
 "Packet capture contains payloads but": ("Capture holds payloads but costs storage; NetFlow is metadata kept for months", {
     "NetFlow contains payloads": "NetFlow contains payloads, while packet capture keeps only headers",
     "Both are unaffected": "Encryption affects both data sources in exactly the same way",
     "Packet capture is exported": "Routers export packet capture by default; NetFlow requires a tap"}),
 "Follow → TCP Stream, show": ("Follow TCP Stream, save one direction as Raw, then trim leading headers", {
     "Use Statistics → Conversations": "Use Statistics → Conversations and save the selected flow",
     "Apply the filter tcp.payload": "Apply the filter tcp.payload and print the packets to PDF",
     "Change the capture filter": "Change the capture filter to the file type and reopen the capture"}),
 "A Windows executable disguised": (None, {
     "A plain text invoice": "A plain-text invoice, as the Content-Type states",
     "A ZIP archive": "A ZIP archive containing the invoice document",
     "A PDF document": "A PDF document mislabeled by the server"}),
 "A non-TLS protocol (likely": ("A non-TLS protocol, likely a reverse shell, abusing port 443", {
     "Normal HTTPS traffic": "Normal HTTPS traffic after the handshake completed",
     "A TLS 1.3 handshake": "A TLS 1.3 handshake with Encrypted Client Hello",
     "An HTTP/2 session": "An HTTP/2 session using binary framing on 443"}),
 "There is no header checksum": ("No header checksum, and routers do not fragment", {
     "IPv6 adds a broadcast": "IPv6 adds a broadcast address type for discovery",
     "IPv6 addresses are 64 bits": "IPv6 addresses are 64 bits long",
     "IPv6 removes the hop limit": "IPv6 removes the hop limit field entirely"}),
 "Malware using a domain generation": ("A domain generation algorithm (DGA) locating C2", {
     "DNS tunneling": "DNS tunneling through encoded subdomains",
     "A DNS zone transfer": "An unauthorized DNS zone transfer (AXFR)",
     "Normal browsing": "Normal browsing to newly launched sites"}),
 "SMTP sends and relays mail; IMAP": ("SMTP sends mail; IMAP keeps mail on the server, synced across devices", {
     "POP3 is used for server-to-server": "POP3 relays mail between servers on TCP port 25",
     "IMAP uses UDP 143": "IMAP uses UDP 143 and downloads then deletes mail",
     "SMTP retrieves mail": "SMTP retrieves mail from the user's mailbox to the client"}),
 "HTTP/2 is binary with compressed": ("It is binary and multiplexed, so HTTP/1.1 text signatures do not apply directly", {
     "HTTP/2 is plain text": "HTTP/2 is plain text, so it is easier to inspect than HTTP/1.1",
     "HTTP/2 uses UDP 443": "HTTP/2 runs over UDP 443 (QUIC), which sensors cannot see",
     "HTTP/2 removes status": "HTTP/2 removes status codes, so outcomes cannot be determined"}),
 "Selective (enterprise) wipe": ("Selective wipe of the corporate container", {
     "Full factory reset": "Full factory reset of the device",
     "Patch deployment": "Pushing the latest OS patch",
     "Certificate pinning": "Enabling certificate pinning"}),
 "Vulnerability management continuously": ("Vulnerability management finds and prioritizes all weaknesses; patching deploys fixes", {
     "They are two names": "They are two names for the same continuous process",
     "Patch management includes risk": "Patch management includes formal risk acceptance for every finding",
     "Vulnerability management only applies": "Vulnerability management applies only to operating systems"}),
 "Definitions of computer security": ("Incident definitions and the IR team's authority", {
     "Step-by-step instructions": "Step-by-step instructions for imaging a disk",
     "The phone number of the on-call": "This week's on-call analyst phone number",
     "A specific Snort signature": "The exact Snort signatures to deploy"}),
 "Loop back to detection and analysis": ("Return to detection and analysis to re-scope, then contain and eradicate", {
     "Proceed to recovery because": "Proceed to recovery because eradication has already started",
     "Begin post-incident activity": "Begin post-incident activity and document the second backdoor",
     "Return to preparation and write": "Return to preparation and write a new policy before acting"}),
 "Report to the DoD within 72 hours": ("Report to DoD within 72 hours and preserve system images", {
     "Report within 30 days to the SEC": "Report within 30 days to the SEC on Form 10-K",
     "No reporting is required if": "No reporting is required if the data was encrypted at rest",
     "Report only after the CMMC": "Report only after the next CMMC Level 3 assessment"}),
 "The 110 security requirements": ("NIST SP 800-171's 110 requirements", {
     "NIST SP 800-53 high baseline": "The NIST SP 800-53 high baseline",
     "ISO 27001 Annex A": "ISO/IEC 27001 Annex A controls",
     "PCI DSS v4.0.1": "PCI DSS v4.0.1 requirements"}),
 "Memory (RAM) contents and network": ("RAM and network connection state", {
     "A full disk image": "A full bitstream disk image",
     "Archived backup tapes": "Archived backup tapes",
     "Remote syslog server data": "Remote syslog server data"}),
 "A hardware write blocker, a bit-for-bit": ("Write blocker, bitstream image, and matching hashes", {
     "Copying user folders": "Copying user folders to an encrypted USB drive",
     "Booting the suspect system": "Booting the system to run a full antivirus scan first",
     "Compressing the drive": "Compressing the drive contents into a ZIP archive"}),
 "Longer intervals give attackers": ("Longer intervals let attackers spread, enlarging the incident", {
     "Faster metrics reduce": "Faster metrics reduce the number of alerts the SIEM generates",
     "Metrics determine the CVSS": "Metrics determine the CVSS score of exploited vulnerabilities",
     "Scope is fixed at initial": "Scope is fixed at the moment of initial compromise"}),
 "The firewall's clock or time zone": ("A time-zone/clock misconfiguration; use NTP and normalize to UTC", {
     "The firewall is dropping half": "The firewall is dropping half of all sessions; replace it again",
     "EDR cannot correlate": "EDR cannot correlate with firewalls; disable the correlation rule",
     "NAT is changing the timestamps": "NAT on the new firewall is rewriting the log timestamps"}),
 "Acting before scope is known": ("Premature action can tip off the attacker and leave unknown footholds", {
     "Password resets never help": "Password resets never help once an attacker has domain admin",
     "NIST requires eradication": "NIST requires eradication to wait until post-incident activity",
     "Scoping is only needed": "Scoping is only needed for compliance and insurance reporting"}),
 "CVE-B, because active exploitation": ("CVE-B: exploited in the wild and internet-facing", {
     "CVE-A, because remediation": "CVE-A: always remediate in descending base score",
     "Neither, because both": "Neither: both scores are below 10.0",
     "CVE-A, because lab systems": "CVE-A: lab systems are easiest to patch"}),
 "The firewall's idle timeout": ("The idle timeout expired the session's state entry, so later packets drop", {
     "The IPS signature for SQL": "The IPS signature for SQL injection is blocking the queries",
     "NetFlow export is overloading": "NetFlow export is overloading the firewall CPU hourly",
     "The database is using UDP": "The database driver switched the sessions to UDP"}),
 "Publishing a SHA-256 hash": ("Publishing the file's SHA-256 hash on the download page", {}),
 "DMARC result of fail": ("A DMARC fail for the header From domain", {
     "SPF pass for the envelope": "An SPF pass for the envelope sender domain",
     "Message size": "An unusually large message size",
     "Number of recipients": "A high number of recipients"}),
 "Web content filtering (secure": ("Web proxy (content filtering) logs", {
     "NetFlow records": "NetFlow records", "SNMP traps": "SNMP traps", "Host firewall logs": "Host firewall logs"}),
 "A reflection/amplification DDoS": ("Reflection/amplification DDoS", {"DNS tunneling": "DNS tunneling exfiltration",
     "DNS cache poisoning": "DNS cache poisoning", "Domain fronting": "Domain fronting via CDN"}),
 "Predictive AI / machine-learning": ("Predictive AI (machine learning)", {}),
 "Configuration and change management": ("Change management records", {}),
 "Type 3, code 3 (destination": ("Type 3, code 3", {}),
 "An unsigned process opening a handle": ("An unsigned process reading lsass.exe memory", {}),
}

FIX.update({
 "Attribute-based access control": (None, {"Discretionary access control": "Discretionary access control (DAC)",
     "Role-based access control": "Role-based access control (RBAC)", "Rule-based access control": "Rule-based access control (ACLs)"}),
 "Web proxy (content filtering)": (None, {"NetFlow records": "NetFlow / IPFIX flow records", "SNMP traps": "SNMP trap messages",
     "Host firewall logs": "Host-based firewall logs"}),
 "Subject Alternative Name": (None, {"Issuer": "Issuer distinguished name", "Serial number": "Certificate serial number",
     "Signature algorithm": "Signature algorithm identifier"}),
 "HKCU\\Software\\Microsoft\\Windows\\CurrentVersion\\Run": (None, {"HKLM\\HARDWARE": "HKLM\\HARDWARE\\DESCRIPTION\\System\\BIOS",
     "HKCR\\.txt": "HKCR\\txtfile\\DefaultIcon", "HKCU\\Control Panel": "HKCU\\Control Panel\\Desktop\\WindowMetrics"}),
 "Public affairs / media": (None, {"Tier 1 SOC": "Tier 1 SOC analysts on shift", "IT support": "IT support / help desk",
     "Physical security": "Physical security / facilities"}),
 "Selective wipe of the corporate": (None, {"Full factory reset": "Full factory reset of the entire device",
     "Pushing the latest": "Pushing the latest OS security patch", "Enabling certificate pinning": "Enabling certificate pinning for mail"}),
 "Use trusted tools from external": ("Use trusted external tools and log every command with its time", {}),
 "Vulnerability management finds": ("Vulnerability management finds and ranks weaknesses; patching deploys fixes", {}),
 "It is binary and multiplexed": ("It is binary and multiplexed, so HTTP/1.1 text signatures fail", {}),
})

def apply():
    used = set()
    for q in core.BANK:
        for key, (newc, wmap) in FIX.items():
            if q["c"][0][0].startswith(key):
                used.add(key)
                if newc:
                    q["c"][0] = (newc, q["c"][0][1])
                nw = []
                for t, why in q["w"]:
                    for wk, wt in wmap.items():
                        if t.startswith(wk):
                            t = wt
                            break
                    nw.append((t, why))
                q["w"] = nw
    missing = set(FIX) - used
    if missing:
        raise SystemExit(f"unmatched fixups: {missing}")
