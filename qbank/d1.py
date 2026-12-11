from core import Q

Q(1, "1.1", "E", "Multiple choice",
  "An attacker gains access to a hospital database and silently changes several patients' recorded blood types. Which security property was primarily violated?",
  ("Integrity", "Unauthorized modification of data is an integrity violation; the danger here is that clinicians will trust altered records."),
  [("Confidentiality", "Data may also have been viewed, but the defining harm described is alteration, not disclosure."),
   ("Availability", "The records remain accessible; nothing was made unavailable."),
   ("Non-repudiation", "Non-repudiation concerns proving who performed an action; it is not the property the change itself violated.")],
  "Map the harm to the property: disclosure → confidentiality, alteration → integrity, denial → availability. Silent alteration is the classic integrity case and is often more dangerous than disclosure in healthcare.",
  "CIA triad classification")

Q(1, "1.1", "M", "Multiple choice",
  "Which control provides integrity verification for a software download but does NOT by itself provide confidentiality or prove who published the file?",
  ("Publishing a SHA-256 hash of the file on the same web page", "A hash lets a user detect modification in transit, but anyone able to change the file on that page could also change the posted hash, and a hash carries no identity."),
  [("Encrypting the file with AES-256", "Encryption provides confidentiality; it does not by itself detect modification unless an authenticated mode is used."),
   ("Signing the file with the vendor's private key", "A digital signature provides integrity and authenticity (and non-repudiation), which is more than the question allows."),
   ("Serving the file over HTTPS only", "HTTPS provides confidentiality and integrity in transit and authenticates the server, so it does more than described.")],
  "Hashes = integrity only. Signatures = integrity + authenticity + non-repudiation. Encryption = confidentiality. The question tests whether you can separate these.",
  "Hashing vs. signing vs. encryption")

Q(1, "1.2", "M", "Scenario",
  "A company must monitor 300 IP cameras and building controllers that cannot run third-party software. Which approach provides security monitoring for these devices?",
  ("Agentless, network-based monitoring such as NetFlow analysis and an IDS on a SPAN or tap", "Devices that cannot host agents are monitored from the network: flows, IDS, NAC profiling, and their own syslog."),
  [("Deploying an EDR agent on each camera", "The scenario states the devices cannot run third-party software, so agents are not an option."),
   ("Legacy signature-based antivirus scheduled scans", "Antivirus is agent software running on the host; it cannot be installed here either."),
   ("Host-based firewall rules on each controller", "Host firewalls run on the host; embedded devices of this kind generally cannot be configured with them.")],
  "Agentless protection trades depth for breadth and is the standard answer for IoT, OT, printers, and appliances.",
  "Agent-based vs. agentless protection")

Q(1, "1.2", "E", "Multiple choice",
  "Which capability most clearly distinguishes SOAR from SIEM?",
  ("Executing playbooks that orchestrate actions across multiple tools through APIs", "SOAR's defining function is orchestration and automated response, with case management."),
  [("Collecting logs from many sources", "Log collection is a SIEM and log-management function."),
   ("Correlating events across sources into alerts", "Correlation is the defining SIEM function."),
   ("Normalizing log formats into common fields", "Parsing and normalization are SIEM pipeline stages.")],
  "SIEM detects and alerts; SOAR acts. Many products combine both, but the exam separates them by function.",
  "SIEM vs. SOAR")

Q(1, "1.2", "M", "Multiple choice",
  "In which cloud service model is the customer responsible for patching the guest operating system?",
  ("Infrastructure as a Service (IaaS)", "In IaaS the provider supplies compute, storage, and networking; the customer manages the OS and everything above it."),
  [("Software as a Service (SaaS)", "In SaaS the provider manages the OS and application; the customer manages data, identities, and configuration."),
   ("Platform as a Service (PaaS)", "In PaaS the provider manages the OS and runtime; the customer manages application code and data."),
   ("Function as a Service (FaaS)", "Serverless platforms hide the OS entirely; the provider patches it.")],
  "Draw the shared-responsibility line: the higher up the stack the service, the less the customer manages, but data, identity, and configuration always stay with the customer.",
  "Cloud shared responsibility")

Q(1, "1.2", "H", "Scenario",
  "A security team learns that a vulnerability in the container runtime allows a process in one container to gain root on the underlying host. Why is this more severe for containers than an equivalent guest-OS flaw would be for virtual machines?",
  ("Containers share the host kernel, so a kernel or runtime escape exposes every container on that host", "Container isolation relies on namespaces and cgroups on one shared kernel, a thinner boundary than a hypervisor."),
  [("Containers cannot be patched", "Container images and hosts are routinely patched; that is not the reason."),
   ("Containers always run with root privileges", "Containers can and should run unprivileged; the shared kernel is the structural issue."),
   ("Containers do not support network segmentation", "Kubernetes network policies and service meshes segment container traffic.")],
  "VMs each run their own kernel atop a hypervisor; containers do not. This is why privileged containers and host-kernel vulnerabilities are so dangerous.",
  "Container vs. VM isolation")

Q(1, "1.3", "M", "Scenario",
  "An analyst hypothesizes that attackers may be abusing WMI for lateral movement, then queries 90 days of EDR telemetry across all hosts for WmiPrvSE.exe spawning command shells, although no alert has fired. What activity is this?",
  ("Threat hunting", "Hunting is proactive and hypothesis-driven, searching for undetected adversary activity."),
  [("Alert triage", "Triage responds to an existing alert; none fired here."),
   ("Vulnerability management", "Vulnerability management finds weaknesses, not adversary activity."),
   ("Reverse engineering", "Reverse engineering analyzes code internals, not telemetry across hosts.")],
  "The clues are 'hypothesis' and 'no alert'. Hunts end either with an incident or with a new detection that turns the hunt into automated monitoring.",
  "Threat hunting")

Q(1, "1.3", "M", "Multiple choice",
  "A SIEM rule flags any account with more than 25 failed authentications in any rolling 10-minute period, re-evaluated every minute. Which technique does this describe?",
  ("Sliding window anomaly detection", "A moving time window, re-evaluated continuously, catches bursts that straddle fixed bucket boundaries."),
  [("Signature-based detection", "Although threshold rules are rule-based, the defining feature described is the rolling window."),
   ("Reverse engineering", "Unrelated: reverse engineering examines program code."),
   ("Run book automation", "RBA executes response steps; it does not define detection windows.")],
  "Objective 1.3.g names sliding window anomaly detection explicitly; recognize it by 'any rolling period'.",
  "Sliding window anomaly detection")

Q(1, "1.3", "E", "Multiple choice",
  "Which BEST describes run book automation in a SOC?",
  ("Automatically executing documented, repeatable response steps, typically through a SOAR platform", "Runbooks are step lists; automating them removes manual keystrokes from repetitive tasks."),
  [("Writing new IDS signatures from threat intelligence", "That is detection engineering."),
   ("Creating a hypothesis to search for hidden threats", "That is threat hunting."),
   ("Disassembling malware to understand its logic", "That is reverse engineering.")],
  "Run book automation and playbooks are the operational heart of SOAR.",
  "Run book automation")

Q(1, "1.3", "M", "Multiple choice",
  "A development team adds dependency scanning, secrets detection, and static code analysis to every pull request in its CI/CD pipeline. Which practice is this?",
  ("DevSecOps", "Integrating automated security testing throughout the delivery pipeline ('shift left') is DevSecOps."),
  [("Threat hunting", "Hunting searches production telemetry for attackers."),
   ("Penetration testing", "A pen test is a periodic, authorized attack simulation, not continuous pipeline checks."),
   ("Sliding window anomaly detection", "This is a runtime detection technique.")],
  "Objective 1.3.i: DevSecOps embeds SAST, SCA, secrets scanning, and similar checks into development.",
  "DevSecOps")

Q(1, "1.4", "E", "Matching",
  "Match each item to the correct term.  1. Organized crime group targeting retailers  2. Missing input validation in a login form  3. A public proof-of-concept script for that flaw  4. The likelihood and impact of card data theft",
  ("1-threat, 2-vulnerability, 3-exploit, 4-risk", "The actor is the threat (agent), the weakness is the vulnerability, the code is the exploit, and likelihood combined with impact is risk."),
  [("1-risk, 2-threat, 3-vulnerability, 4-exploit", "Risk is a measure, not an actor; a missing control is a vulnerability, not a threat."),
   ("1-threat, 2-exploit, 3-vulnerability, 4-risk", "Reverses vulnerability and exploit: the script is the exploit; the missing validation is the weakness."),
   ("1-vulnerability, 2-risk, 3-exploit, 4-threat", "An actor is never a vulnerability, and likelihood × impact is risk, not threat.")],
  "Threat exploits a vulnerability (using an exploit) to harm an asset; risk measures how likely and how bad.",
  "Threat, vulnerability, exploit, risk")

Q(1, "1.4", "M", "Multiple choice",
  "A server valued at $400,000 would lose 25% of its value in a flood. Floods are expected once every 20 years. What is the annualized loss expectancy?",
  ("$5,000", "SLE = 400,000 × 0.25 = 100,000; ARO = 1/20 = 0.05; ALE = 100,000 × 0.05 = 5,000."),
  [("$100,000", "This is the SLE, not annualized."),
   ("$20,000", "This divides the asset value by 20 and ignores the exposure factor."),
   ("$2,000,000", "This multiplies by 20 instead of dividing.")],
  "SLE = AV × EF; ALE = SLE × ARO. ARO for 'once every N years' is 1/N.",
  "Quantitative risk analysis")

Q(1, "1.4", "M", "Multiple choice",
  "After installing compensating controls, management formally documents and signs off on the remaining risk of a legacy system. Which risk response is this?",
  ("Acceptance", "Formally acknowledging and living with residual risk is risk acceptance."),
  [("Transference", "Transference shifts financial impact to a third party, e.g., insurance."),
   ("Avoidance", "Avoidance eliminates the activity, e.g., decommissioning the system."),
   ("Mitigation", "Mitigation was the earlier step (the compensating controls); the sign-off on what remains is acceptance.")],
  "Risk is never zero; residual risk after mitigation must be accepted by someone with authority.",
  "Risk response strategies")

Q(1, "1.5", "M", "Scenario",
  "A phishing email bypasses the email gateway, but the user's click is blocked by the web proxy because the domain is newly registered. Which principle does this best illustrate?",
  ("Defense in depth", "A second, independent layer stopped the attack after the first layer failed."),
  [("Least privilege", "Least privilege limits access rights; no permissions were involved here."),
   ("Separation of duties", "Separation of duties splits tasks among people to prevent fraud."),
   ("Implicit deny", "Implicit deny is a rule-ordering principle; the proxy blocked based on a category, and the key lesson is layering.")],
  "Defense in depth assumes each layer can fail and overlaps controls so an attacker must defeat several.",
  "Defense in depth")

Q(1, "1.5", "E", "Multiple choice",
  "Security awareness training and an acceptable use policy are examples of which control type?",
  ("Administrative", "Policies, procedures, and training are administrative (managerial) controls."),
  [("Technical", "Technical controls are implemented in technology, e.g., firewalls."),
   ("Physical", "Physical controls protect facilities and hardware, e.g., locks."),
   ("Corrective", "Corrective describes a function (restoring after an incident), not the type asked about.")],
  "Separate control TYPE (administrative, technical, physical) from FUNCTION (preventive, detective, corrective, deterrent, compensating, recovery).",
  "Control types")

Q(1, "1.6", "E", "Multiple choice",
  "In which access control model does the operating system enforce access by comparing a subject's clearance with an object's classification label, such that even the object's owner cannot override it?",
  ("Mandatory access control (MAC)", "MAC is centrally enforced via labels; owners have no discretion."),
  [("Discretionary access control (DAC)", "In DAC the owner sets permissions."),
   ("Role-based access control", "RBAC grants permissions via job roles, not labels."),
   ("Time-based access control", "Time-based control restricts by time window.")],
  "Keywords: labels, clearance, classification → MAC.",
  "Access control models")

Q(1, "1.6", "M", "Scenario",
  "Access to a finance application is granted only if the user is in the Finance department, uses a company-managed device that passes posture checks, and connects from within the country during business hours. Which model is in use?",
  ("Attribute-based access control (ABAC)", "Multiple subject, device, and environmental attributes are evaluated together by policy."),
  [("Role-based access control", "A single role attribute would not account for device posture, location, and time."),
   ("Rule-based access control", "Rule-based applies uniform rules to all subjects, such as firewall ACLs, not identity attributes."),
   ("Discretionary access control", "No owner is granting access here.")],
  "ABAC evaluates combinations of attributes; it underpins Zero Trust policy engines.",
  "ABAC")

Q(1, "1.6", "M", "Multiple choice",
  "Which statement correctly compares TACACS+ and RADIUS?",
  ("TACACS+ uses TCP 49, encrypts the entire payload, and separates authentication, authorization, and accounting", "These are the three defining TACACS+ characteristics, making it suited to device administration."),
  [("RADIUS uses TCP 49 and encrypts the entire payload", "RADIUS uses UDP 1812/1813 and encrypts only the password attribute."),
   ("TACACS+ combines authentication and authorization into one process", "RADIUS combines them; TACACS+ separates them."),
   ("RADIUS is a Cisco-proprietary protocol used mainly for per-command authorization", "RADIUS is an open standard; per-command authorization is a TACACS+ strength.")],
  "TACACS+: TCP, total encryption, separate AAA, admin. RADIUS: UDP, password-only encryption, network access.",
  "AAA protocols")

Q(1, "1.6", "E", "Multiple select",
  "Which TWO are examples of multifactor authentication? (Choose two.)",
  [("A password plus a code from an authenticator app", "Knowledge factor plus possession factor."),
   ("A smart card plus a PIN", "Possession factor plus knowledge factor.")],
  [("A password plus a security question", "Both are knowledge factors: two items, one factor type."),
   ("A fingerprint scan plus a face scan", "Both are inherence factors."),
   ("A username plus a password", "A username is identification, not an authentication factor.")],
  "MFA requires factors from different categories: know, have, are.",
  "Authentication factors")

Q(1, "1.7", "M", "Multiple choice",
  "A vulnerability can only be exploited if the attacker already has a valid low-privileged user account on the system. Which CVSS v3.1 base metric captures this?",
  ("Privileges Required", "PR reflects privileges the attacker must have before exploitation: here, Low."),
  [("User Interaction", "UI concerns whether a user other than the attacker must take an action."),
   ("Attack Complexity", "AC concerns conditions beyond the attacker's control, not their privileges."),
   ("Scope", "Scope concerns whether impact crosses a security authority boundary.")],
  "Do not confuse PR (attacker's prior privileges) with UI (victim participation).",
  "CVSS base metrics")

Q(1, "1.7", "H", "Multiple choice",
  "A flaw in a hypervisor's virtual network driver lets code running in a guest VM execute on the host. Which CVSS v3.1 metric value most directly reflects this?",
  ("Scope: Changed", "The vulnerable component (guest-facing driver) and the impacted component (host) are under different security authorities."),
  [("Attack Vector: Physical", "Physical requires touching the device; the guest attacker is not physically present."),
   ("Attack Complexity: High", "Nothing indicates special conditions beyond the attacker's control."),
   ("User Interaction: Required", "No separate user action is described.")],
  "Scope changes when exploitation of one component affects resources beyond its security scope: VM escapes and sandbox escapes are the textbook cases.",
  "CVSS scope")

Q(1, "1.7", "M", "Multiple choice",
  "Which CVSS v3.1 metric group allows an organization to raise the importance of confidentiality for a specific asset that stores regulated data?",
  ("Environmental", "Security Requirements (CR/IR/AR) and modified base metrics tailor the score to the organization."),
  [("Base", "Base metrics are intrinsic and the same in every environment."),
   ("Temporal", "Temporal metrics reflect exploit maturity, remediation level, and report confidence over time."),
   ("Supplemental", "Supplemental is a CVSS v4.0 group and does not modify the score; the v3.1 answer is Environmental.")],
  "Base = intrinsic; Temporal = changes over time; Environmental = your context.",
  "CVSS metric groups")

Q(1, "1.7", "E", "Multiple choice",
  "A CVSS v3.1 base score is 7.2. What is its qualitative severity rating?",
  ("High", "High covers 7.0–8.9."),
  [("Medium", "Medium is 4.0–6.9."),
   ("Critical", "Critical is 9.0–10.0."),
   ("Severe", "'Severe' is not a CVSS rating.")],
  "Ratings: None 0.0, Low 0.1–3.9, Medium 4.0–6.9, High 7.0–8.9, Critical 9.0–10.0.",
  "CVSS severity ratings")

Q(1, "1.7", "M", "Multiple choice",
  "A vendor releases an official patch and public exploit code appears the same week. Which CVSS v3.1 metrics capture these two facts?",
  ("Remediation Level and Exploit Code Maturity (Temporal)", "Both change over time and belong to the Temporal group."),
  [("Attack Vector and Attack Complexity (Base)", "These describe intrinsic exploitability and do not change when a patch ships."),
   ("Confidentiality Requirement and Modified Attack Vector (Environmental)", "These reflect the organization's context, not the vulnerability's lifecycle."),
   ("Scope and User Interaction (Base)", "Intrinsic metrics unaffected by patch or exploit availability.")],
  "Temporal: Exploit Code Maturity, Remediation Level, Report Confidence. In CVSS v4.0 these became Threat metrics (Exploit Maturity only).",
  "CVSS temporal metrics")

Q(1, "1.8", "M", "Scenario",
  "An analyst investigating suspected exfiltration finds that the suspect host sends all its traffic to a cloud service over TLS 1.3 with no decryption in place. Which visibility challenge most limits what network sensors can determine?",
  ("Encryption hides payload content from network inspection", "With TLS 1.3 and no interception, IDS signatures and DLP cannot read the payload; only metadata, volumes, and timing remain."),
  [("NAT hides the destination address", "NAT affects source addresses at the boundary; the destination is visible."),
   ("The host has no IP address in flow records", "Flow records include the host's IP regardless of encryption."),
   ("TLS 1.3 prevents NetFlow from recording byte counts", "Flow export is unaffected by payload encryption.")],
  "Encryption removes content visibility, not traffic visibility. Use endpoint telemetry and flow statistics to compensate.",
  "Data visibility challenges")

Q(1, "1.9", "M", "Log interpretation",
  "Which traffic profile in the exhibit most strongly suggests data exfiltration?",
  ("Host 10.2.3.40: 3.8 GB outbound to a never-before-seen IP between 01:00 and 03:00", "Volume far above baseline, off-hours timing, and a novel destination together are the classic exfiltration profile."),
  [("Host 10.2.3.11: 220 MB inbound from the patch server at 09:00", "Large inbound transfers from a known internal patch source during business hours are normal."),
   ("Host 10.2.3.25: 40 MB outbound to Microsoft 365 throughout the workday", "Modest outbound to a sanctioned SaaS service during work hours matches normal use."),
   ("Host 10.2.3.30: 12 MB of DNS queries to the internal resolver per day", "A steady, small volume to the internal resolver is ordinary.")],
  "Data loss appears as deviations in volume, direction, timing, and destination compared with a baseline, even when encrypted.",
  "Identifying data loss from traffic profiles",
  code="Host         Direction  Volume   Peer                     Time window   Seen before?\n10.2.3.11    inbound    220 MB   10.0.0.15 (WSUS)         09:00-09:20   yes\n10.2.3.25    outbound   40 MB    Microsoft 365            08:00-17:00   yes\n10.2.3.30    outbound   12 MB    10.0.0.53 (resolver)     all day       yes\n10.2.3.40    outbound   3.8 GB   185.199.110.42           01:00-03:00   no")

Q(1, "1.10", "M", "Log interpretation",
  "Using the 5-tuple approach on the grouped firewall logs, which internal host is communicating with the known C2 server 198.51.100.77?",
  ("10.8.1.33", "Filtering on destination 198.51.100.77:8443 isolates two sessions, both from inside host 10.8.1.33, one minute apart (beaconing)."),
  [("203.0.113.10", "This is the shared post-NAT (PAT) address used by every internal host."),
   ("10.8.1.40", "This host connected only to 93.184.216.34."),
   ("198.51.100.77", "This is the external C2 destination, not an internal host.")],
  "Pivot on the known-bad destination, then read the inside (pre-NAT) address. PAT makes the public address useless for attribution.",
  "5-tuple analysis and NAT",
  code="10:00:01 Built outbound TCP conn 551 for outside:198.51.100.77/8443 to inside:10.8.1.33/50112 (203.0.113.10/50112)\n10:00:04 Built outbound TCP conn 552 for outside:93.184.216.34/443 to inside:10.8.1.40/61001 (203.0.113.10/61001)\n10:01:01 Built outbound TCP conn 559 for outside:198.51.100.77/8443 to inside:10.8.1.33/50140 (203.0.113.10/50140)")

Q(1, "1.10", "E", "Multiple choice",
  "Which set of fields makes up the 5-tuple?",
  ("Source IP, source port, destination IP, destination port, protocol", "These five values uniquely identify a flow."),
  [("Source MAC, destination MAC, VLAN, source IP, destination IP", "MACs and VLANs are Layer 2 fields, not part of the 5-tuple."),
   ("Source IP, destination IP, TTL, protocol, timestamp", "TTL and timestamp are not 5-tuple fields."),
   ("Username, hostname, source IP, destination IP, URL", "These are enrichment fields, not the 5-tuple.")],
  "Memorize the five fields; exam items test the list directly and in log scenarios.",
  "5-tuple")

Q(1, "1.11", "M", "Multiple choice",
  "An attacker recompiles known ransomware so its file hash changes. Which detection approach is MOST likely to still detect it?",
  ("Behavioral detection of a process rapidly renaming and encrypting many files", "Behavior is independent of the binary's hash and catches variants."),
  [("Hash-based antivirus signatures", "A new hash defeats hash matching."),
   ("An IOC blocklist of the original sample's SHA-256", "The new build has a different SHA-256."),
   ("A YARA rule matching an exact string that the attacker removed", "If the matched content changed, the rule misses it.")],
  "Signatures know the enemy; behavior and baselines catch what is new or modified, at the cost of more false positives.",
  "Rule-based vs. behavioral detection")

Q(1, "1.11", "H", "Multiple choice",
  "What is a recognized disadvantage of statistical (anomaly-based) detection compared with signature-based detection?",
  ("It typically produces more false positives because legitimate behavior can deviate from the baseline", "New projects, holidays, or backups change 'normal' and trigger alerts."),
  [("It cannot detect zero-day attacks", "Detecting unknown attacks is anomaly detection's main advantage."),
   ("It requires a signature update for every new threat", "That is a disadvantage of signature-based detection."),
   ("It only works on unencrypted traffic", "Statistical methods work well on encrypted traffic via volume and timing.")],
  "Each approach's strength is the other's weakness: signatures are precise but blind to the new; anomalies see the new but are noisy.",
  "Detection methodology trade-offs")

Q(1, "1.2", "M", "Multiple choice",
  "Which statement best describes Zero Trust as defined in NIST SP 800-207?",
  ("No implicit trust is granted based on network location; each access request is authenticated, authorized, and evaluated per session", "Zero Trust removes the 'trusted inside' assumption."),
  [("All internal traffic is trusted once a user passes the perimeter firewall", "This is the castle-and-moat model Zero Trust rejects."),
   ("Users authenticate once per day and are then trusted network-wide", "Zero Trust evaluates continuously and per session."),
   ("Zero Trust replaces the need for logging and monitoring", "Zero Trust depends heavily on telemetry and logs feeding the policy engine.")],
  "Policy Decision Point decides, Policy Enforcement Point enforces, per request, using identity, device, and context.",
  "Zero Trust")
