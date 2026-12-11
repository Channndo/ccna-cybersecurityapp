@@CH|Overview|plan0|How This Plan Works

This is a 30-day plan for roughly **90–120 minutes per day** on weekdays and **2–3 hours** on weekend days. If you have less time, stretch it to 45 days by splitting each reading day in two; do not skip the review days, which are where retention comes from.

**Three principles built into the schedule**

1. **Spaced repetition.** Every chapter quiz is retaken at expanding intervals: roughly 1, 3, 7, and 14+ days after first reading. The *Review* column tells you which quizzes to retake. Flashcards follow the Leitner system described in the flashcard deck.
2. **Retrieval before re-reading.** Always attempt the quiz or flashcards *before* you re-read. Struggling to recall is what strengthens memory; re-reading feels productive but mostly builds familiarity.
3. **Interleaving.** Later weeks mix domains in the same session (like the real exam) instead of studying one topic at a time.

**Daily routine (about 100 minutes)**

| Step | Time | Activity |
|---|---|---|
| 1 | 15 min | Flashcards: today's Leitner boxes |
| 2 | 10 min | Retake the quizzes listed under *Review* (closed book) |
| 3 | 55 min | New reading (*Read* column), taking notes only on what surprised you |
| 4 | 10 min | Chapter quiz for today's reading; log every miss in the tracker |
| 5 | 10 min | Hands-on task (*Lab* column) |

## The 30-Day Schedule

<table class="plan"><thead><tr><th>Day</th><th>Read (textbook)</th><th>Review (closed-book quizzes)</th><th>Lab / practice</th><th>Done</th></tr></thead><tbody>
<tr><td>1</td><td>Front matter; Ch 1 Security Foundations</td><td>—</td><td>Make flashcard Box 1 with Domain 1 cards #1–20</td><td><span class="chk"></span></td></tr>
<tr><td>2</td><td>Ch 2 Deployments and Architecture</td><td>Ch 1</td><td>Draw the SIEM pipeline from memory</td><td><span class="chk"></span></td></tr>
<tr><td>3</td><td>Ch 3 Access Control and AAA</td><td>Ch 2</td><td>Classify 10 real access scenarios at work/school by model</td><td><span class="chk"></span></td></tr>
<tr><td>4</td><td>Ch 4 CVSS and Vulnerability Management</td><td>Ch 1, Ch 3</td><td>Score 3 recent CVEs with the FIRST CVSS 3.1 calculator; compare to NVD</td><td><span class="chk"></span></td></tr>
<tr><td>5</td><td>Ch 5 Visibility and Detection</td><td>Ch 2, Ch 4</td><td>Write 3 sliding-window detection rules in plain English</td><td><span class="chk"></span></td></tr>
<tr><td>6</td><td>Weekend: Ch 6 Monitoring Data Sources</td><td>Ch 3, Ch 5</td><td>Install Wireshark; capture your own browsing; open Statistics → Protocol Hierarchy</td><td><span class="chk"></span></td></tr>
<tr><td>7</td><td>Weekend: <b>Checkpoint 1</b> — Domain 1 consolidation</td><td>Ch 1–5 (all)</td><td>Fill the tracker; re-read only sections behind your misses</td><td><span class="chk"></span></td></tr>
<tr><td>8</td><td>Ch 7 Attack Surface and Visibility Obstacles</td><td>Ch 6</td><td>tcpdump practice: 5 BPF filters</td><td><span class="chk"></span></td></tr>
<tr><td>9</td><td>Ch 8 Attacks</td><td>Ch 4, Ch 7</td><td>Decode 10 URL-encoded payloads by hand</td><td><span class="chk"></span></td></tr>
<tr><td>10</td><td>Ch 9 Cryptography and PKI</td><td>Ch 6, Ch 8</td><td>Inspect a site's certificate chain and cipher suite in your browser</td><td><span class="chk"></span></td></tr>
<tr><td>11</td><td>Ch 10 Endpoint Technologies</td><td>Ch 5, Ch 9</td><td>Review Windows Defender Firewall rules on your PC</td><td><span class="chk"></span></td></tr>
<tr><td>12</td><td>Ch 11 Windows for Analysts</td><td>Ch 7, Ch 10</td><td>Event Viewer: find your own 4624 events and their logon types</td><td><span class="chk"></span></td></tr>
<tr><td>13</td><td>Weekend: Ch 12 Linux for Analysts</td><td>Ch 8, Ch 11</td><td>Linux VM: ss -tulpn, last, grep auth log, find SUID files</td><td><span class="chk"></span></td></tr>
<tr><td>14</td><td>Weekend: <b>Checkpoint 2</b> — Domains 1–2 interleaved</td><td>Ch 1–9 (mixed order)</td><td>Install Sysmon in a Windows VM; generate and read events 1, 3, 11</td><td><span class="chk"></span></td></tr>
<tr><td>15</td><td>Ch 13 Attribution, Evidence, Host Data</td><td>Ch 12</td><td>Submit a known-benign file to a public sandbox; read the report structure</td><td><span class="chk"></span></td></tr>
<tr><td>16</td><td>Ch 14 Protocols and Headers</td><td>Ch 9, Ch 13</td><td>Subnetting: 20 problems in 20 minutes</td><td><span class="chk"></span></td></tr>
<tr><td>17</td><td>Ch 15 Inspection Architectures</td><td>Ch 10, Ch 14</td><td>Diagram tap vs. SPAN vs. inline IPS for your home network</td><td><span class="chk"></span></td></tr>
<tr><td>18</td><td>Ch 16 Wireshark Analysis</td><td>Ch 11, Ch 15</td><td>Open a public training PCAP; Export Objects; hash an extracted file</td><td><span class="chk"></span></td></tr>
<tr><td>19</td><td>Ch 17 Alerts, Outcomes, Regex</td><td>Ch 12, Ch 16</td><td>Write regexes for IPv4, SHA-256, and failed SSH lines; test with grep -E</td><td><span class="chk"></span></td></tr>
<tr><td>20</td><td>Weekend: <b>Practice Exam Block 1</b> (Q1–53, 60 min, timed)</td><td>Ch 13, Ch 14</td><td>Score with the Answer Key; read every explanation</td><td><span class="chk"></span></td></tr>
<tr><td>21</td><td>Weekend: Ch 18 Management Concepts; Ch 19 Incident Response</td><td>Ch 15, Ch 17</td><td>Run a 30-minute solo tabletop of the Ch 19 ransomware scenario</td><td><span class="chk"></span></td></tr>
<tr><td>22</td><td>Ch 20 Forensics (SP 800-86)</td><td>Ch 16, Ch 18, Ch 19</td><td>Write a chain-of-custody form for a hypothetical laptop</td><td><span class="chk"></span></td></tr>
<tr><td>23</td><td>Ch 21 Profiling, Data, Models, Metrics</td><td>Ch 1–5 (14+ day review)</td><td>Map one public breach report to the Kill Chain and Diamond Model</td><td><span class="chk"></span></td></tr>
<tr><td>24</td><td><b>Practice Exam Block 2</b> (Q54–107, 60 min)</td><td>Ch 20, Ch 21</td><td>Score; update tracker; flag domains under 80%</td><td><span class="chk"></span></td></tr>
<tr><td>25</td><td>Targeted re-study: your two weakest domains</td><td>Ch 6–9 (14+ day review)</td><td>Rework every missed question without looking at the key</td><td><span class="chk"></span></td></tr>
<tr><td>26</td><td><b>Practice Exam Block 3</b> (Q108–160, 60 min)</td><td>Ch 10–13 (14+ day review)</td><td>Score; compare per-domain results across all three blocks</td><td><span class="chk"></span></td></tr>
<tr><td>27</td><td>Weekend: targeted re-study; Appendix A–C tables</td><td>Ch 14–17</td><td>Recite port table and event IDs from memory; check gaps</td><td><span class="chk"></span></td></tr>
<tr><td>28</td><td>Weekend: <b>Full cumulative review</b> — retake all missed practice questions</td><td>Ch 18–21</td><td>Flashcards: all boxes</td><td><span class="chk"></span></td></tr>
<tr><td>29</td><td>Light review: takeaways boxes for all chapters; Currency Checks page</td><td>Any quiz still under 4/5</td><td>Confirm exam logistics (ID, test center or online setup)</td><td><span class="chk"></span></td></tr>
<tr><td>30</td><td>Rest, or 20-minute flashcard pass only</td><td>—</td><td>Sleep. Exam day or schedule it within a week</td><td><span class="chk"></span></td></tr>
</tbody></table>

::: note
**Practice exam integrity.** Do not look at practice questions before their scheduled block. A question you have already seen measures memory, not understanding. After each block, read the explanations for *every* question, including correct ones: a lucky guess is still a weak area.
:::

## Cumulative Assessment Checkpoints

| Checkpoint | Day | What to do | Passing target |
|---|---|---|---|
| 1 | 7 | Retake Ch 1–5 quizzes closed-book, in random order | 22/25 (88%) |
| 2 | 14 | Retake Ch 1–9 quizzes, interleaved | 40/45 |
| 3 | 20, 24, 26 | Practice Exam Blocks 1–3, timed | ≥ 80% per block |
| 4 | 28 | All missed practice questions, reworked cold | ≥ 90% |
| Exam readiness | 29 | Every domain ≥ 80% across all three blocks and all flashcards out of Box 1 | Ready to schedule |

## Exam-Day Strategy

- Cisco does not allow returning to previous questions: read each stem completely, identify what is actually asked (*first*, *best*, *most likely*), eliminate clearly wrong options, then commit.
- For log and packet items, find the outcome (status code, accepted vs. failed, response size) before choosing.
- Budget about one minute per item; if stuck, make your best choice and move on rather than spending five minutes on one question.
- Watch for the blueprint's terminology versus newer standards (NIST SP 800-61 four phases; CVSS v3.1 temporal metrics).

@@CH|Tracker|tracker|Weak-Area Tracking Worksheets

## Miss Log

Record every missed question, quiz item, or flashcard. The *Why I missed it* column is the important one: classify each miss as **K** (didn't know the fact), **C** (confused two similar concepts), **R** (misread the question), or **T** (ran out of time / rushed). Each type has a different fix: K → study; C → build a comparison table; R → slow down and underline key words; T → timed practice.

<table class="tracker"><thead><tr><th style="width:9%">Date</th><th style="width:12%">Source &amp; #</th><th style="width:10%">Objective</th><th style="width:26%">Concept</th><th style="width:8%">K/C/R/T</th><th>Correct idea in my own words</th><th style="width:8%">Fixed?</th></tr></thead><tbody>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
</tbody></table>

## Domain Scoreboard

<table class="tracker"><thead><tr><th>Domain (weight)</th><th>Ch quizzes %</th><th>Checkpoint 2 %</th><th>Block 1 %</th><th>Block 2 %</th><th>Block 3 %</th><th>Trend / action</th></tr></thead><tbody>
<tr><td>1.0 Security Concepts (20%)</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>2.0 Security Monitoring (25%)</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>3.0 Host-Based Analysis (20%)</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>4.0 Network Intrusion Analysis (20%)</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>5.0 Policies and Procedures (15%)</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
</tbody></table>

## Objective Confidence Checklist

Rate each blueprint objective 1–3 at the start of each week (1 = shaky, 2 = okay, 3 = could teach it). Study the 1s first.

<table class="tracker"><thead><tr><th style="width:9%">Obj.</th><th>Topic</th><th style="width:8%">Wk 1</th><th style="width:8%">Wk 2</th><th style="width:8%">Wk 3</th><th style="width:8%">Wk 4</th></tr></thead><tbody>
<tr><td>1.1</td><td>CIA triad</td><td></td><td></td><td></td><td></td></tr>
<tr><td>1.2</td><td>Security deployments (network/endpoint/app, agent/agentless, AV, SIEM/SOAR, containers, cloud)</td><td></td><td></td><td></td><td></td></tr>
<tr><td>1.3</td><td>Security terms (intel, hunting, malware analysis, actor, RBA, RE, sliding window, threat modeling, DevSecOps)</td><td></td><td></td><td></td><td></td></tr>
<tr><td>1.4</td><td>Risk, threat, vulnerability, exploit</td><td></td><td></td><td></td><td></td></tr>
<tr><td>1.5</td><td>Defense in depth</td><td></td><td></td><td></td><td></td></tr>
<tr><td>1.6</td><td>Access control models and AAA</td><td></td><td></td><td></td><td></td></tr>
<tr><td>1.7</td><td>CVSS terms</td><td></td><td></td><td></td><td></td></tr>
<tr><td>1.8–1.9</td><td>Visibility challenges; data loss from traffic profiles</td><td></td><td></td><td></td><td></td></tr>
<tr><td>1.10–1.11</td><td>5-tuple; rule-based vs. behavioral detection</td><td></td><td></td><td></td><td></td></tr>
<tr><td>2.1–2.2</td><td>Attack surface; data from monitoring technologies</td><td></td><td></td><td></td><td></td></tr>
<tr><td>2.3–2.4</td><td>Visibility impacts; data types</td><td></td><td></td><td></td><td></td></tr>
<tr><td>2.5–2.8</td><td>Network, web, social engineering, endpoint attacks</td><td></td><td></td><td></td><td></td></tr>
<tr><td>2.9</td><td>Evasion and obfuscation</td><td></td><td></td><td></td><td></td></tr>
<tr><td>2.10–2.11</td><td>PKI, certificates, cipher suites, PKCS</td><td></td><td></td><td></td><td></td></tr>
<tr><td>3.1</td><td>Endpoint technologies</td><td></td><td></td><td></td><td></td></tr>
<tr><td>3.2</td><td>Windows and Linux components</td><td></td><td></td><td></td><td></td></tr>
<tr><td>3.3–3.4</td><td>Attribution; evidence types</td><td></td><td></td><td></td><td></td></tr>
<tr><td>3.5–3.7</td><td>Log and sandbox interpretation; hashes, URLs</td><td></td><td></td><td></td><td></td></tr>
<tr><td>4.1–4.2</td><td>Event sources; TP/FP/TN/FN/benign</td><td></td><td></td><td></td><td></td></tr>
<tr><td>4.3–4.5</td><td>DPI vs. stateful; inline vs. tap; tap vs. NetFlow</td><td></td><td></td><td></td><td></td></tr>
<tr><td>4.6–4.7</td><td>Extract files from PCAP; intrusion elements</td><td></td><td></td><td></td><td></td></tr>
<tr><td>4.8</td><td>Protocol headers</td><td></td><td></td><td></td><td></td></tr>
<tr><td>4.9–4.10</td><td>Alert artifacts; regex</td><td></td><td></td><td></td><td></td></tr>
<tr><td>5.1</td><td>Management concepts</td><td></td><td></td><td></td><td></td></tr>
<tr><td>5.2–5.5</td><td>NIST SP 800-61 and stakeholders; CMMC</td><td></td><td></td><td></td><td></td></tr>
<tr><td>5.6</td><td>NIST SP 800-86</td><td></td><td></td><td></td><td></td></tr>
<tr><td>5.7–5.9</td><td>Network/server profiling; protected data</td><td></td><td></td><td></td><td></td></tr>
<tr><td>5.10–5.11</td><td>Kill Chain, Diamond Model; SOC metrics</td><td></td><td></td><td></td><td></td></tr>
</tbody></table>
