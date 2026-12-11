from core import Q

Q(4, "4.8", "H", "Network troubleshooting",
  "A SIEM correlation rule that joins firewall and EDR events by time window stopped matching after a firewall replacement, although both sources still send logs. EDR timestamps are UTC; the new firewall logs show times exactly five hours behind EDR for the same sessions. What is the most likely cause and fix?",
  ("The firewall's clock or time zone is misconfigured; configure NTP and log in UTC (or normalize time zones at ingestion)", "A constant offset equal to a time-zone difference indicates local-time logging without normalization."),
  [("The firewall is dropping half of all sessions; replace it again", "A constant time offset does not indicate packet loss."),
   ("EDR cannot correlate with firewalls; disable the rule", "Correlation worked before the replacement."),
   ("NAT is changing the timestamps", "NAT translates addresses and ports, not log times.")],
  "Time synchronization is a preparation item in SP 800-61 because correlation depends on it.",
  "Log correlation and time synchronization")

Q(4, "4.7", "H", "Multiple select",
  "An analyst reviews a PCAP of a suspected web shell. Which TWO observations most strongly support that the web server was compromised rather than merely probed? (Choose two.)",
  [("A POST to /uploads/img.php returns 200 with output of the 'id' command (uid=33(www-data))", "Command output in a response proves server-side execution."),
   ("The server then initiates an outbound TCP connection to the attacker's IP on port 4444", "Server-initiated outbound connections to an attacker suggest a reverse shell.")],
  [("Many GET requests returning 404 for /admin, /backup, /wp-login.php", "404s show enumeration attempts that failed."),
   ("The attacker's user agent is sqlmap/1.7", "A tool user agent shows intent, not success."),
   ("TLS 1.2 is used on port 443", "Normal for a web server.")],
  "Distinguish attempts (requests) from outcomes (responses and subsequent behavior).",
  "Key PCAP intrusion elements: payloads and outcomes")

Q(2, "2.3", "H", "Multiple select",
  "Which TWO measures restore network-layer visibility lost because internal clients now use DNS over HTTPS to public resolvers? (Choose two.)",
  [("Configure managed endpoints and browsers to use the enterprise resolver and disable DoH to external providers by policy", "Centralized resolution restores DNS logging."),
   ("Block or alert on connections to known public DoH resolver endpoints at the proxy/NGFW", "Prevents bypass of enterprise DNS controls.")],
  [("Increase NetFlow sampling to 1:1000", "Sampling more coarsely reduces visibility, and flows do not reveal DNS queries inside HTTPS."),
   ("Enable SNMPv3 on switches", "SNMP reports device health, not DNS queries."),
   ("Disable TLS 1.3 on internal web servers", "Unrelated to clients' outbound DoH.")],
  "Encryption-based evasion is countered by policy, endpoint control, and metadata analysis.",
  "Encryption impact on visibility (DoH)")

Q(5, "5.3", "H", "Incident response scenario",
  "A SOC confirms that an attacker has domain admin credentials and is active on multiple servers. The CISO wants to reset the krbtgt account and all admin passwords immediately, while the IR lead wants a few hours to finish scoping. Which reasoning best supports the IR lead?",
  ("Acting before scope is known may tip off the attacker, who could deploy additional persistence or destructive actions, and missed footholds would allow reentry", "Coordinated, scoped eradication prevents the attacker from adapting; containment can limit damage meanwhile."),
  [("Password resets never help against domain compromise", "Credential resets (including krbtgt twice) are essential, just timed correctly."),
   ("NIST requires eradication to wait until post-incident activity", "Eradication precedes post-incident activity."),
   ("Scoping is only needed for compliance reporting", "Scoping drives complete eradication.")],
  "The decision belongs to management with IR input; the trade-off is speed vs. completeness.",
  "Containment strategy")

Q(3, "3.2", "H", "Log interpretation",
  "Which entry in the exhibit is MOST indicative of credential theft activity?",
  ("Sysmon Event 10: rundll32.exe accessing lsass.exe with GrantedAccess 0x1010", "A non-standard process reading LSASS memory (read access to its memory) is a credential-dumping behavior."),
  [("Event 4624 logon type 2 for jdoe at 08:59", "A normal console logon at the start of the workday."),
   ("Event 7036: the Print Spooler service entered the running state", "Routine service status."),
   ("Sysmon Event 22: DNS query for login.microsoftonline.com", "Normal Microsoft 365 authentication.")],
  "Process access to LSASS (Sysmon 10) is a high-value detection for credential access.",
  "Windows/Sysmon log interpretation",
  code="08:59:02  Security 4624  LogonType=2  TargetUser=CORP\\jdoe\n09:00:10  System   7036  The Print Spooler service entered the running state.\n09:14:31  Sysmon   22    Image=OUTLOOK.EXE QueryName=login.microsoftonline.com\n09:21:47  Sysmon   10    SourceImage=C:\\Windows\\System32\\rundll32.exe TargetImage=C:\\Windows\\System32\\lsass.exe GrantedAccess=0x1010")

Q(1, "1.4", "H", "Scenario",
  "Two findings: CVE-A (CVSS 9.8) on an isolated lab server with no sensitive data, and CVE-B (CVSS 7.5) on an internet-facing VPN appliance, listed in CISA's KEV catalog. Which should be remediated first and why?",
  ("CVE-B, because active exploitation, internet exposure, and the asset's role outweigh the higher base score of CVE-A", "Risk = likelihood × impact in context; KEV status and exposure raise likelihood sharply."),
  [("CVE-A, because remediation must always follow descending CVSS base score", "CVSS base measures severity, not organizational risk."),
   ("Neither, because both are below 10.0", "Both require remediation; 9.8 and 7.5 are Critical and High."),
   ("CVE-A, because lab systems are the easiest to patch", "Ease of patching does not determine priority.")],
  "Prioritize with severity plus exposure, asset value, and exploitation evidence (KEV, EPSS).",
  "Risk scoring vs. CVSS severity")

Q(4, "4.3", "H", "Network troubleshooting",
  "After a stateful firewall upgrade, users report that long-running database sessions drop after exactly 60 minutes of inactivity, and the firewall logs a TCP teardown with reason 'Conn-timeout'. What is the most likely explanation?",
  ("The firewall's idle timeout for TCP connections removes the state table entry, so subsequent packets are dropped as not part of a known session", "Stateful devices age out idle connections; the application must use keepalives or the timeout must be adjusted for that flow."),
  [("The IPS signature for SQL injection is blocking queries", "An IPS block would log an intrusion event, not an idle timeout."),
   ("NetFlow export is overloading the firewall", "Flow export does not cause timed session drops."),
   ("The database is using UDP", "Database sessions of this kind use TCP; the log shows TCP teardown.")],
  "Understanding state tables explains many 'random' disconnects and helps separate attacks from misconfiguration.",
  "Stateful firewall operation")
