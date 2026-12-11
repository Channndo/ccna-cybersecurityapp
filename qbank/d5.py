from core import Q

Q(5, "5.1", "E", "Multiple choice",
  "During an incident, an analyst must quickly learn who owns server 10.1.20.57, what data it stores, and how critical it is. Which management process provides this?",
  ("Asset management", "An inventory with owners, classification, and criticality answers these questions."),
  [("Patch management", "Patch records show update status, not ownership or data."),
   ("Mobile device management", "MDM covers mobile endpoints."),
   ("Configuration management", "Baselines and changes, not ownership and data classification.")],
  "You cannot protect or investigate what you do not know you have.",
  "Asset management")

Q(5, "5.1", "M", "Scenario",
  "A firewall rule permitting inbound RDP appeared overnight. Which process should let the analyst quickly determine whether it was authorized?",
  ("Configuration and change management records", "Approved changes are documented against baselines; an undocumented change is a red flag."),
  [("Vulnerability scan reports", "Scans find weaknesses but do not record approvals."),
   ("CVSS environmental scoring", "Scoring is unrelated to change authorization."),
   ("The DHCP lease table", "Address assignments do not track firewall changes.")],
  "Configuration drift without a change record is a common early sign of compromise.",
  "Configuration management")

Q(5, "5.1", "E", "Multiple choice",
  "An employee's personal phone with corporate email is lost. Which MDM capability protects corporate data without erasing the employee's personal photos?",
  ("Selective (enterprise) wipe of the managed corporate container", "Containerization separates corporate data so it can be removed independently."),
  [("Full factory reset", "This erases personal data as well."),
   ("Patch deployment", "Unrelated to a lost device."),
   ("Certificate pinning", "Unrelated to data removal.")],
  "BYOD programs rely on containerization and selective wipe.",
  "Mobile device management")

Q(5, "5.1", "M", "Multiple choice",
  "Which statement best distinguishes patch management from vulnerability management?",
  ("Vulnerability management continuously identifies, prioritizes, and remediates weaknesses of all kinds; patch management is the process of testing and deploying updates", "Patching is one remediation method; misconfigurations need other fixes."),
  [("They are two names for the same process", "They differ in scope."),
   ("Patch management includes risk acceptance for all findings", "Risk acceptance belongs to vulnerability governance."),
   ("Vulnerability management only applies to operating systems", "It spans applications, configurations, cloud, and more.")],
  "Both feed metrics such as mean time to remediate.",
  "Patch vs. vulnerability management")

Q(5, "5.2", "M", "Multiple choice",
  "According to NIST SP 800-61, which element belongs in an incident response POLICY?",
  ("Definitions of computer security incidents and the authority of the IR team, such as authority to disconnect equipment", "Policy defines scope, roles, authority, prioritization, and reporting."),
  [("Step-by-step instructions for imaging a disk", "That is a procedure."),
   ("The phone number of the on-call analyst for this week", "Contact rosters belong in procedures or preparation materials."),
   ("A specific Snort signature", "Detection content is operational, not policy.")],
  "Policy = intent and authority; plan = roadmap and approach; procedures = steps.",
  "IR plan elements")

Q(5, "5.3", "M", "Scenario",
  "EDR alerts that a workstation ran vssadmin delete shadows. The analyst confirms it was not IT activity, identifies two more hosts beaconing to the same domain, and isolates all three. Which phase does isolation belong to?",
  ("Containment, eradication, and recovery", "Isolation limits further damage: containment."),
  [("Detection and analysis", "Confirming and scoping happened in detection and analysis; isolation is the next phase."),
   ("Preparation", "Preparation precedes incidents."),
   ("Post-incident activity", "Lessons learned occur after recovery.")],
  "Apply the lifecycle step by step to each action in a scenario.",
  "Applying the NIST IR process")

Q(5, "5.4", "E", "Matching",
  "Match each activity to its NIST SP 800-61 phase.  1. Tabletop exercise  2. Validating an alert as a true positive  3. Reimaging infected hosts  4. Lessons-learned meeting",
  ("1-Preparation, 2-Detection & Analysis, 3-Containment/Eradication/Recovery, 4-Post-Incident Activity", "Each activity maps to the phase whose purpose it serves."),
  [("1-Detection & Analysis, 2-Preparation, 3-Post-Incident Activity, 4-Containment", "Exercises prepare; validation is analysis."),
   ("1-Preparation, 2-Containment, 3-Detection & Analysis, 4-Post-Incident Activity", "Validation is analysis; reimaging is eradication/recovery."),
   ("1-Post-Incident Activity, 2-Detection & Analysis, 3-Preparation, 4-Containment", "Reimaging is not preparation; lessons learned is post-incident.")],
  "PD-CER-P: Preparation; Detection & Analysis; Containment, Eradication & Recovery; Post-incident.",
  "Mapping to NIST phases")

Q(5, "5.4", "M", "Multiple choice",
  "Which factors does NIST SP 800-61 Rev. 2 recommend for prioritizing incidents?",
  ("Functional impact, information impact, and recoverability", "These three factors determine priority."),
  [("Attacker nationality, malware family, and time of day", "Not prioritization factors in SP 800-61."),
   ("Number of alerts, analyst seniority, and ticket age", "Operational details, not impact-based priority."),
   ("CVSS base score alone", "CVSS rates vulnerabilities, not incidents.")],
  "Functional (business effect), information (data affected), recoverability (effort to recover).",
  "Incident prioritization")

Q(5, "5.4", "M", "Multiple choice",
  "Removing persistence mechanisms, deleting malware, and patching the exploited vulnerability occur in which part of the lifecycle?",
  ("Eradication", "Eradication eliminates the components of the incident."),
  [("Containment", "Containment limits spread; it does not remove root causes."),
   ("Recovery", "Recovery restores systems to normal operation."),
   ("Preparation", "Preparation precedes the incident.")],
  "Containment stops the bleeding; eradication removes the cause; recovery restores function.",
  "Eradication")

Q(5, "5.4", "H", "Scenario",
  "During eradication, the team discovers a second backdoor on a server not previously in scope. What should happen, per the SP 800-61 lifecycle?",
  ("Loop back to detection and analysis to re-scope, then contain and eradicate the newly identified systems", "The lifecycle explicitly loops when new evidence appears."),
  [("Proceed to recovery because eradication has started", "Recovering while a backdoor remains invites reinfection."),
   ("Begin post-incident activity immediately", "The incident is not resolved."),
   ("Return to preparation and write a new policy first", "Policy updates come in lessons learned, not mid-incident.")],
  "Under-scoping is the most common reason for reinfection.",
  "Lifecycle iteration")

Q(5, "5.5", "M", "Multiple choice",
  "During an incident that may become public, which stakeholder group should handle communications with the news media?",
  ("Public affairs / media relations", "SP 800-61 assigns external messaging to public affairs, coordinated with legal and management."),
  [("Tier 1 SOC analysts", "Analysts should not speak to media."),
   ("IT support", "IT executes technical actions."),
   ("Physical security", "Physical security handles facilities.")],
  "Pre-approved templates are part of preparation.",
  "IR stakeholders")

Q(5, "5.5", "M", "Multiple choice",
  "Which stakeholder should advise on whether evidence handling supports possible prosecution and on regulatory notification obligations?",
  ("Legal counsel", "Legal advises on evidence, law enforcement involvement, privacy, and notification."),
  [("Human resources", "HR handles personnel matters."),
   ("Business continuity planning", "BCP keeps business functions running."),
   ("The SOC manager alone", "The SOC manager coordinates but does not provide legal advice.")],
  "Involve legal in preparation, not only during incidents.",
  "IR stakeholders: legal")

Q(5, "5.5", "H", "Multiple choice",
  "A defense contractor subject to DFARS 252.204-7012 discovers an incident affecting covered defense information. What reporting requirement applies?",
  ("Report to the DoD within 72 hours of discovery and preserve images of affected systems", "DFARS 7012 requires rapid reporting via DIBNet and 90-day image preservation."),
  [("Report within 30 days to the SEC", "SEC disclosure rules apply to public companies' material incidents, with different timing."),
   ("No reporting is required if data was encrypted", "No such exemption for covered defense information incidents."),
   ("Report only after the CMMC Level 3 assessment", "Reporting obligations are independent of assessments.")],
  "CMMC incident response practices build on this reporting requirement.",
  "CMMC and DoD incident reporting")

Q(5, "5.5", "M", "Multiple choice",
  "Under CMMC 2.0, Level 2 is aligned with which set of requirements?",
  ("The 110 security requirements of NIST SP 800-171 for protecting CUI", "Level 2 maps to SP 800-171."),
  [("NIST SP 800-53 high baseline", "That is a federal information system baseline."),
   ("ISO 27001 Annex A", "Not the CMMC basis."),
   ("PCI DSS v4.0.1", "Payment card standard.")],
  "Level 1: FCI basic safeguarding; Level 2: SP 800-171; Level 3: adds SP 800-172.",
  "CMMC levels")

Q(5, "5.6", "E", "Multiple choice",
  "According to the order of volatility, which should be collected FIRST from a running compromised server?",
  ("Memory (RAM) contents and network connection state", "These disappear at shutdown and change constantly."),
  [("A full disk image", "Disk is less volatile."),
   ("Archived backup tapes", "Least volatile."),
   ("Remote syslog server data", "Remote logs persist independently.")],
  "Registers/cache → RAM/network/process state → temp files → disk → remote logs → topology → archives.",
  "Evidence collection order")

Q(5, "5.6", "M", "Multiple choice",
  "Which combination BEST preserves data integrity when acquiring a suspect hard drive?",
  ("A hardware write blocker, a bit-for-bit image, and matching hashes of source and image", "Write blocking prevents changes; hashing proves the copy is exact."),
  [("Copying user folders to a USB drive", "A logical copy misses deleted data and changes timestamps."),
   ("Booting the suspect system to run antivirus first", "This alters the disk."),
   ("Compressing the drive with ZIP", "Compression without imaging or hashing does not establish integrity.")],
  "Hash at acquisition and again before analysis.",
  "Data integrity")

Q(5, "5.6", "M", "Multiple choice",
  "Which is a principle of volatile data collection on a live system per NIST SP 800-86?",
  ("Use trusted tools from external media and document every command and its time", "The host's binaries may be compromised, and every action alters the system."),
  [("Run collection tools installed on the suspect host for speed", "They may be trojanized."),
   ("Write collection output to the suspect disk", "This overwrites potential evidence."),
   ("Reboot first to stop the malware", "Rebooting destroys volatile data.")],
  "Minimize footprint and record what you did.",
  "Volatile data collection")

Q(5, "5.6", "E", "Multiple choice",
  "Which NIST SP 800-86 phase forensically processes large collected datasets to extract data of interest?",
  ("Examination", "Examination filters and extracts relevant data while preserving integrity."),
  [("Collection", "Collection acquires data."),
   ("Analysis", "Analysis derives conclusions from examined data."),
   ("Reporting", "Reporting presents results.")],
  "Collection → Examination → Analysis → Reporting.",
  "SP 800-86 process")

Q(5, "5.7", "M", "Multiple choice",
  "Which is a network profiling element, as opposed to a server profiling element?",
  ("Session duration", "Network profiling covers throughput, session duration, ports used, and critical asset address space."),
  [("Running processes", "A server profiling element."),
   ("Logged-in users and service accounts", "A server profiling element."),
   ("Listening ports on a host", "A server profiling element (network profiling looks at ports used across traffic).")],
  "Network profile = traffic characteristics; server profile = host state.",
  "Network vs. server profiling")

Q(5, "5.9", "E", "Multiple choice",
  "A database contains patients' names linked to diagnoses and insurance member IDs. Which classification and U.S. regulation apply?",
  ("PHI, regulated by HIPAA", "Individually identifiable health information held by covered entities is PHI."),
  [("PSI, regulated by PCI DSS", "PCI DSS covers payment card data."),
   ("Intellectual property, regulated by trade-secret law", "Patient data is not IP."),
   ("Public data, unregulated", "Health records are highly regulated.")],
  "PII identifies people; PHI adds health context; PSI is security-sensitive (credentials, card data); IP is proprietary.",
  "Protected data")

Q(5, "5.10", "M", "Multiple choice",
  "A user opens an email attachment and enables macros, after which malicious code runs. In the Cyber Kill Chain, which phase is the code running?",
  ("Exploitation", "Exploitation is when attacker code first executes."),
  [("Delivery", "Delivery was the email arriving."),
   ("Installation", "Installation is establishing persistence."),
   ("Weaponization", "Weaponization happens on the attacker's side before delivery.")],
  "Recon → Weaponize → Deliver → Exploit → Install → C2 → Actions on objectives.",
  "Cyber Kill Chain")

Q(5, "5.10", "M", "Multiple choice",
  "In the Diamond Model, an attacker's phishing domain and the VPS hosting it belong to which feature?",
  ("Infrastructure", "Infrastructure is what the adversary uses to deliver capability and maintain control."),
  [("Capability", "Capability is the malware, exploits, and TTPs."),
   ("Victim", "The victim is the target."),
   ("Adversary", "The adversary is the actor behind the event.")],
  "Pivot from infrastructure to find other victims and capabilities.",
  "Diamond Model")

Q(5, "5.11", "M", "Multiple choice",
  "Why does reducing time to detect and time to contain matter for scope?",
  ("Longer intervals give attackers time to spread, so more systems, accounts, and data become part of the incident", "Scope grows with dwell time, increasing eradication effort and impact."),
  [("Faster metrics reduce the number of alerts generated", "Alert volume is a detection-tuning matter."),
   ("Metrics determine the CVSS score of exploited vulnerabilities", "CVSS is unrelated."),
   ("Scope is fixed at initial compromise", "Scope expands as the attacker moves.")],
  "Time to detect, respond, contain, and control are leading indicators of incident size.",
  "SOC metrics and scope")
