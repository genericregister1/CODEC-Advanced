---
id: M03-INSTRUCTOR
title: M03 Instructor Guide
type: instructor-guide
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-26
tags: [m03, instructor-guide, scanning, enumeration, nmap, evidence, lab-02]
module: M03
module_objectives: [M03-LO-01, M03-LO-02, M03-LO-03, M03-LO-04, M03-LO-05, M03-LO-06]
poi_activities: [P1-M03-01, P1-M03-LAB]
labs: [LAB-02]
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-26
---

# M03 Instructor Guide

## Instructor Intent

M03 teaches a controlled operating model for turning an authorized network scope into an evidence-supported inventory of reachable systems and exposed services. The class is not an Nmap option catalogue. Students should leave able to select a sensible method, explain what the result establishes, identify what remains unknown, preserve exact output, perform justified service-specific follow-up, research candidates without executing them, and hand a defensible Kioptrix record to M04.

The instructor must keep four distinctions visible throughout delivery:

```text
Host discovery ≠ port discovery
Port discovery ≠ service identification
Service identification ≠ vulnerability proof
Candidate research ≠ exploitation
```

## Authoritative Allocation

| POI activity | Net time | Purpose |
|---|---:|---|
| `P1-M03-01` | 75 min | Authorization, scanning and enumeration concepts, method selection, interpretation, evidence, troubleshooting, and M04 handoff model |
| `P1-M03-LAB` | 135 min | LAB-02 readiness, demonstration, guided practice, independent Kioptrix work, evidence normalization, remediation, and readiness decision |
| **Total** | **210 min** | **3.5 net instructional hours** |

Breaks, M02-to-M03 transition, and day-level closeout are controlled by the POI and are not included in the 210-minute total.

## Required Classification

### Required core

Every student receives instruction and normally executes:

- source, interface, route, target, scope, evidence-root, and stop-condition confirmation;
- local host discovery;
- selected/common-port TCP scanning;
- complete 65,535-port TCP scanning;
- focused service and version detection;
- Windows and LinuxServices guided unauthenticated enumeration;
- Kioptrix independent focused enumeration;
- direct Searchsploit candidate research;
- evidence, troubleshooting, uncertainty, final-state, and M04 handoff.

### Required demonstration

The instructor demonstrates:

- privileged TCP SYN versus TCP connect behavior;
- OS-detection confidence limitations;
- selected Windows UDP scanning;
- reviewed NSE selection and script-output interpretation;
- candidate-oriented vulnerability-assessment output as a lead rather than proof;
- LinuxServices TCP/8080 normal SYN versus approved SYN+URG behavior;
- one speed/completeness comparison; and
- packet trace or packet capture when time and infrastructure allow.

### Optional expansion

Deliver only after the normal readiness gate is protected:

- student packet capture;
- broader Windows RPC/NetBIOS review;
- additional manual FTP, SSH, SMTP, HTTP, HTTPS, and TLS interaction;
- broader selected UDP scanning;
- XML-assisted Searchsploit research;
- repeated-scan comparison and output parsing; and
- additional troubleshooting cases.

### Reference only

- detailed timing, retry, timeout, rate, and parallelism controls;
- the wider Nmap scan-technique inventory;
- enumeration layers outside accessible services;
- GUI scanners and broader frameworks; and
- authenticated service tooling used in later modules.

### Excluded

Do not deliver or permit:

- public, external, organizational, or unassigned scanning;
- credential guessing, brute force, spraying, stuffing, or account enumeration;
- authenticated enumeration in M03 core;
- exploit execution, payload use, access validation, persistence, or post-access activity;
- denial-of-service or destructive checks;
- student use of arbitrary custom scan flags;
- general stealth, concealment, decoy, spoofing, fragmentation, idle, proxy, or FTP-bounce workflows;
- broad web-content discovery owned by M13; or
- category-wide automation that has not been reviewed against the delivered Nmap version.

## Instructor Preparation

Complete this preparation before students enter the practical block.

### Repository and delivery package

- [ ] Review [[02-modules/M03-scanning-and-enumeration/00-module-overview|M03 Overview]].
- [ ] Review [[02-modules/M03-scanning-and-enumeration/02-student-notes|M03 Student Notes]].
- [ ] Review [[02-modules/M03-scanning-and-enumeration/03-lab-integration|M03 Lab Integration]].
- [ ] Review [[02-modules/M03-scanning-and-enumeration/04-instructor-checks|M03 Instructor Checks]].
- [ ] Build or preview the Reveal.js presentation.
- [ ] Confirm that student exports exclude cadre-only expected outputs and troubleshooting answers.

### LAB-02 state

- [ ] Restore `WIN10_NMAP_TARGET_READY`.
- [ ] Restore `LINUXSERVICES_ISOLATED_READY`.
- [ ] Restore `KIOPTRIX_STATIC_IP_READY`.
- [ ] Confirm all targets use only the approved host-only adapter.
- [ ] Confirm the final target addresses:
  - `10.10.7.10` — Windows 10 Pro;
  - `10.10.7.20` — LinuxServices;
  - `10.10.7.30` — Kioptrix Level 1.
- [ ] Confirm no target default gateway and no external DNS dependency.
- [ ] Resolve the actual bare-metal Kali host-only interface name.
- [ ] Confirm the recommended source address `10.10.7.1/24` or the approved cohort replacement.
- [ ] Confirm the direct route to `10.10.7.0/24` uses the host-only interface.
- [ ] Validate target service baselines with the LAB-02 validation checklist.
- [ ] Validate normal SYN `filtered` and SYN+URG `open` behavior on LinuxServices TCP/8080.

### Tools and references

- [ ] Record `nmap --version`.
- [ ] Confirm Nmap can create `.nmap`, `.gnmap`, and `.xml` output.
- [ ] Review the local NSE scripts used in the allowlist.
- [ ] Confirm `searchsploit` is present and record its database state.
- [ ] Confirm `curl`, `nc` or `ncat`, and `openssl` are available where used.
- [ ] Prepare approved supplementary research records if Internet research is unavailable.
- [ ] Confirm that no student workflow requires Internet access from LAB-02.

### Exercise and evidence files

- [ ] Place the files from `assets/exercise-files/` in the approved student-accessible location.
- [ ] Prepare a clean evidence root for each student or team.
- [ ] Remove previous student output, command history, screenshots, and candidate answers.
- [ ] Keep sanitized fallback output available from `assets/demonstrations/`.
- [ ] Do not distribute cadre credentials, target build procedures, or M04 exploitation commands.

## Required Environment State

```text
Source:             bare-metal Kali workstation
Source address:     10.10.7.1/24 recommended; cohort-approved replacement allowed
Interface:          deployment-variable host-only interface
Authorized range:   10.10.7.0/24
Assigned targets:   10.10.7.10, 10.10.7.20, 10.10.7.30
Gateway:            none on the LAB-02 segment
DNS dependency:     none
Final DHCP state:   disabled
Internet:           not required and not permitted through target adapters
```

> [!danger] Instructor stop-work conditions
> Stop the affected activity when the source path is wrong, a gateway or route exposes another network, an unexpected target appears, a target becomes unstable, an unreviewed script is selected, authentication or exploitation would be required, or sensitive/non-exercise data appears. Preserve minimum relevant evidence and use the established escalation route.

## Delivery Strategy

Use the course instructional loop:

```text
Frame → Explain → Demonstrate → Guided practice
→ Student explanation → Independent application
→ Evidence review → Feedback → Remediation
```

Do not read commands from slides. Slides establish the decision model and interpretation. Student notes carry the complete general commands. The lab quick reference carries the compact LAB-02 sequence.

## Concept Block — `P1-M03-01` — 75 Minutes

### 1. Opening and authorization — 0–8 minutes

**Purpose:** Establish the operational boundary before discussing tools.

**Instructor actions:**

1. State the authorized source, network, target set, evidence root, and stop conditions.
2. Explain that the target range is instructor-issued; M01 supports evidence discipline but does not supply authoritative M03 targets.
3. Ask students to identify conditions that would prevent the first scan.
4. State that exact commands are available in notes; assessment focuses on decisions, interpretation, and evidence.

**Expected student responses:**

- wrong or missing source address;
- unexpected interface, route, or gateway;
- unclear target scope;
- target outside `10.10.7.0/24`;
- evidence location not prepared;
- unapproved technique;
- unexpected host or instability.

**Transition:** “Authorization tells us where we may look. The next question is what kind of knowledge we are trying to obtain.”

### 2. Scanning versus enumeration — 8–18 minutes

Use the operating chain:

```text
Target expression
→ host response
→ port state
→ service identity
→ product/version detail
→ service-specific detail
→ candidate research
→ M04 handoff
```

Require examples of:

- **observation:** `443/tcp open`, reason `syn-ack`;
- **inference:** an HTTPS service may deserve focused review;
- **unsupported conclusion:** the host is vulnerable because TCP/443 is open.

Explain that enumeration is iterative: each verified observation justifies or rejects the next action.

**Checkpoint question:** What does an open port prove?

**Expected answer:** The selected probe received a response consistent with an accepting or responding service. It does not prove the service identity, version, configuration, vulnerability, or exploitability.

### 3. Target notation and host discovery — 18–30 minutes

Cover:

- single IP;
- explicit lists;
- CIDR ranges;
- selected ports;
- top/common ports;
- complete TCP coverage;
- `-n` to avoid unnecessary name resolution in the no-DNS lab;
- `-sn` for host discovery without a port scan;
- local ARP behavior;
- `-Pn` as “skip discovery and attempt the requested scan,” not “prove host is up.”

Demonstrate target sanity checking without sending a port scan:

```bash
nmap -n -sL 10.10.7.0/24
```

Then show the approved discovery command:

```bash
sudo nmap -n -sn 10.10.7.0/24 \
  -oA "$HOME/CODEC-M03/scans/lab02-host-discovery"
```

Use `expected-host-discovery.txt` if the live target set is unavailable.

**Teaching point:** On a directly attached Ethernet segment, ARP/neighbor discovery is operationally significant. Do not describe ICMP echo as universally preferred.

### 4. TCP scan-selection model and states — 30–44 minutes

Teach the coverage ladder:

```text
Selected question → selected ports
Rapid orientation → common/top ports
Coverage requirement → complete TCP range
Service detail → focused -sV against discovered ports
```

Explain SYN and connect behavior without using stealth as the objective.

General commands:

```bash
sudo nmap -n -Pn -sS --reason -p 22,80,443 TARGET \
  -oA scan-selected
```

```bash
nmap -n -Pn -sT --reason -p 22,80,443 TARGET \
  -oA scan-connect
```

```bash
sudo nmap -n -Pn -sS -p- --reason --stats-every 10s TARGET \
  -oA scan-full-tcp
```

Use response-based definitions:

- `open` — a response indicates a service is accepting or responding;
- `closed` — the host responded but no service accepted the probe;
- `filtered` — the selected scan could not reliably determine open or closed;
- `open|filtered` — commonly an inconclusive UDP result;
- `unfiltered` and `closed|filtered` — awareness only because they arise from excluded scan families.

**Instructor correction:** Do not let students equate `filtered` with “firewall proven.” Filtering is one possible explanation; the evidence is that the selected scan was inconclusive.

### 5. Service/version detection, OS estimates, and NSE — 44–55 minutes

Explain the difference between:

- port-associated service name;
- active service/version probes;
- banner content;
- product/version/CPE output;
- operating-system estimate and confidence;
- NSE host, port, and service script output.

General focused command:

```bash
sudo nmap -n -Pn -sV -O --reason \
  -p DISCOVERED_PORTS TARGET \
  -oA scan-focused
```

Explain that `-O` can be incomplete or inaccurate when Nmap lacks diverse open/closed responses. Use the validated LinuxServices broad guesses and the more specific Kioptrix fingerprint as contrasting examples.

Introduce script review:

```bash
nmap --script-help banner,http-title,smb-protocols
```

State the allowlist principle:

1. identify the exact script;
2. read its description and category;
3. confirm the target port and purpose;
4. verify that it does not require credentials or external services;
5. run only against the assigned target;
6. interpret output as an observation.

### 6. Enumeration loop and candidate research — 55–65 minutes

Use the focused-enumeration model:

```text
What is known?
→ What specific unknown matters?
→ Which safe probe answers it?
→ What result appeared?
→ What remains uncertain?
→ Is candidate research justified?
→ Stop before exploitation
```

Model Searchsploit as a local research index:

```bash
searchsploit --title "Samba 2.2"
searchsploit --title "trans2open"
searchsploit --title "Apache mod_ssl 2.8.4"
```

To inspect a result without executing it:

```bash
searchsploit -x '<SEARCHSPLOIT_PATH>'
```

Explain `<SEARCHSPLOIT_PATH>`:

- replacement: the local path printed by the current Searchsploit result;
- authoritative source: the student’s recorded query output;
- owner: student/operator;
- resolution point: before source inspection;
- purpose: review assumptions and provenance only.

Do not promise that every query returns one exact candidate. Database state changes. Students record the query, database/date, titles, assumptions, matches, mismatches, and uncertainty.

### 7. Evidence and troubleshooting — 65–72 minutes

Use the minimum evidence chain:

```text
source + scope + objective + exact command + tool version
+ raw output + observation + interpretation + limitation
+ corrective action + assistance + final state + handoff
```

Walk the troubleshooting sequence once:

```text
Authorization
→ Scope expression
→ Source interface/address
→ Route/local network
→ Target identity/availability
→ Discovery assumption
→ Scan type/privilege/syntax
→ Protocol/port
→ Filter/service state
→ Timing/retries
→ Interpretation
→ Evidence path
→ Final state
```

Require students to change one variable at a time and preserve the failed attempt when material.

### 8. LAB-02 brief and transition — 72–75 minutes

State the target roles without disclosing every expected result:

- Windows `.10` — modern Windows exposure and selected UDP;
- LinuxServices `.20` — common Linux services, HTTP behavior, and controlled TCP/8080 comparison;
- Kioptrix `.30` — independent Samba and Apache/mod_ssl evidence feeding M04.

Clarify:

- Windows and LinuxServices are guided;
- Kioptrix is the independent readiness activity;
- no credentials are required;
- no exploit code is executed;
- the TCP/8080 custom-flag command is instructor-led only.

## Practical Block — `P1-M03-LAB` — 135 Minutes

### Practical timing summary

| Time | Segment | Classification |
|---:|---|---|
| 0–10 | Readiness, scope, interface, route, evidence root | Required core |
| 10–25 | Host discovery and target reconciliation | Required core |
| 25–45 | Selected/common-port scans and initiation of complete TCP scans | Required core |
| 45–63 | Windows focused enumeration and selected UDP | Core + demonstration |
| 63–81 | LinuxServices focused enumeration | Required core |
| 81–96 | TCP/8080 SYN versus SYN+URG | Required demonstration |
| 96–121 | Kioptrix independent enumeration and candidate research | Required core |
| 121–131 | Evidence normalization and M04 handoff | Required core |
| 131–135 | Readiness decision and close | Required core |

### 9. Readiness and workspace — 0–10 minutes

Students create an evidence root:

```bash
export M03_ROOT="$HOME/CODEC-M03"
mkdir -p "$M03_ROOT"/{scans,notes,research,handoff}
cd "$M03_ROOT"
```

Students record:

```bash
date -Is | tee notes/source-state.txt
nmap --version | tee -a notes/source-state.txt
ip -brief address | tee -a notes/source-state.txt
ip route | tee -a notes/source-state.txt
ip neigh | tee -a notes/source-state.txt
```

**Observe:**

- correct host-only source address;
- direct `10.10.7.0/24` route;
- no unexpected gateway on the lab segment;
- exact evidence path;
- clear stop conditions.

**Hold:** A student who cannot identify the source path does not begin scanning.

### 10. Host discovery — 10–25 minutes

Required command:

```bash
sudo nmap -n -sn 10.10.7.0/24 \
  -oA "$M03_ROOT/scans/lab02-host-discovery"
```

Students reconcile discovered addresses with the assigned target list. The bare-metal source may appear in local discovery and must not be mistaken for a target.

**Expected target set:** `.10`, `.20`, `.30` plus the source system where reported.

**Stop condition:** Any other responsive address is an unexpected host until cadre resolves it.

**Question:** If a target is missing, what is the next action?

**Expected reasoning:** Confirm scope, interface, route, VM state, target identity, and discovery assumptions. A justified focused `-Pn` scan may test the assigned address; broadening scope is not justified.

### 11. Selected and complete TCP scanning — 25–45 minutes

Students run a selected/common-port orientation scan:

```bash
sudo nmap -n -Pn -sS --reason \
  -p 21,22,25,80,111,135,139,443,445,3389,5985,8080 \
  10.10.7.10 10.10.7.20 10.10.7.30 \
  -oA "$M03_ROOT/scans/lab02-selected"
```

Then start complete scans early:

```bash
for target in 10.10.7.10 10.10.7.20 10.10.7.30; do
  name="${target##*.}"
  sudo nmap -n -Pn -sS -p- --reason --stats-every 10s \
    "$target" -oA "$M03_ROOT/scans/full-tcp-$name"
done
```

The loop is a convenience; students must be able to explain the single-host command. If simultaneous timing is desired, the instructor may assign one target per student/team rather than encouraging uncontrolled parallel scans.

**Observe:**

- exact target list;
- `-oA` output;
- `-p-` meaning;
- privilege requirement;
- status interpretation;
- no arbitrary rate tuning.

**Fallback:** Use validated full-scan output if student hardware cannot complete within the block. Record `Infrastructure prevented observation` for execution and still assess interpretation.

### 12. Windows guided enumeration — 45–63 minutes

Focused command:

```bash
sudo nmap -n -Pn -sV -O --reason \
  -p 135,139,445,3389,5985 \
  --script 'banner,smb-os-discovery,smb-protocols,smb2-time,rdp-enum-encryption,http-title' \
  10.10.7.10 \
  -oA "$M03_ROOT/scans/windows-focused"
```

Students record:

- exposed Windows service families;
- SMB dialects;
- RDP security-layer information;
- WinRM HTTP service identification;
- OS estimate and confidence;
- dynamic RPC ports from complete scanning;
- authentication boundary.

Do not use credentials or authentication clients.

Selected UDP demonstration:

```bash
sudo nmap -n -Pn -sU -sV --reason \
  -p 137,138,1900,3702,5353,5355 \
  10.10.7.10 \
  -oA "$M03_ROOT/scans/windows-selected-udp"
```

The validated run took approximately 106 seconds. Start it early or use prepared output. Ask why `open|filtered` is not a definitive open-service statement.

### 13. LinuxServices guided enumeration — 63–81 minutes

Focused command:

```bash
sudo nmap -n -Pn -sV --reason \
  -p 21,22,25,80,8080 \
  --script 'banner,ftp-syst,ssh-hostkey,smtp-commands,http-title,http-headers' \
  10.10.7.20 \
  -oA "$M03_ROOT/scans/linuxservices-focused"
```

Manual unauthenticated checks:

```bash
nc -nv 10.10.7.20 21
```

Stop at the FTP authentication prompt. Do not log in.

```bash
nc -nv 10.10.7.20 22
```

Close after the SSH banner.

```bash
nc -nv 10.10.7.20 25
```

Enter only:

```text
EHLO codec.local
HELP
QUIT
```

HTTP checks:

```bash
curl -i http://10.10.7.20/
curl -i http://10.10.7.20/health
```

Expected interpretation:

- FTP, SSH, SMTP, and HTTP are exposed;
- the root HTTP path redirects to `/login`;
- `/health` responds successfully;
- authentication prompts define the M03 stopping point;
- normal TCP/8080 remains inconclusive/filtered before the instructor demonstration.

### 14. Controlled TCP/8080 demonstration — 81–96 minutes

**Classification:** Required instructor demonstration. Student execution is not required and is not part of normal readiness.

Normal scan:

```bash
sudo nmap -n -Pn -sS --reason -p 8080 \
  10.10.7.20 \
  -oA "$M03_ROOT/scans/linuxservices-8080-syn"
```

Approved comparison:

```bash
sudo nmap -n -Pn -sS --scanflags SYNURG --reason -p 8080 \
  10.10.7.20 \
  -oA "$M03_ROOT/scans/linuxservices-8080-synurg"
```

**Expected result:**

```text
Normal SYN:   8080/tcp filtered, reason no-response
SYN+URG:      8080/tcp open, reason syn-ack
```

**Required explanation:**

- the target service is listening;
- the configured firewall rule drops the normal SYN pattern;
- the approved alternative packet pattern receives a SYN-ACK;
- the first scan established only that the normal probe was inconclusive;
- this does not authorize arbitrary custom flags or a general bypass workflow;
- both commands, reasons, and limits must be preserved.

**Stop condition:** Any instability, unexpected port, or result outside the validated pattern.

**Fallback:** Use `expected-8080-comparison.txt` and require packet/state interpretation.

### 15. Kioptrix independent enumeration — 96–113 minutes

Students review their complete scan and run focused enumeration:

```bash
sudo nmap -n -Pn -sV -O --reason \
  -p 22,80,111,139,443,32768 \
  --script 'banner,http-title,http-headers,http-server-header,ssl-cert,ssl-enum-ciphers,smb-os-discovery,smb-protocols,rpcinfo' \
  10.10.7.30 \
  -oA "$M03_ROOT/scans/kioptrix-focused"
```

Expected evidence includes:

- OpenSSH 2.9p2;
- Apache 1.3.20;
- mod_ssl 2.8.4;
- OpenSSL 0.9.6b;
- rpcbind/RPC status service;
- Samba exposure on TCP/139;
- exact Samba version not established by the validated Nmap output;
- legacy TLS/certificate observations where returned.

Students may use:

```bash
curl -I http://10.10.7.30/
curl -kI https://10.10.7.30/
openssl s_client -connect 10.10.7.30:443 -servername 10.10.7.30 </dev/null
```

Explain that `-k` is used only for this intentionally legacy lab certificate and does not create general authority to ignore certificate failures elsewhere.

### 16. Candidate research — 113–121 minutes

Students execute direct local research:

```bash
searchsploit --title "Samba 2.2"
searchsploit --title "trans2open"
searchsploit --title "Apache mod_ssl 2.8.4"
searchsploit --title "OpenSSL 0.9.6b"
```

They inspect relevant local records without execution:

```bash
searchsploit -x '<SEARCHSPLOIT_PATH>'
```

Required candidate-record fields:

- exact query;
- Searchsploit/database date where available;
- candidate title/path/identifier;
- stated target/version assumptions;
- matching observed evidence;
- mismatches or unknowns;
- confidence and limitation;
- M04 path association;
- `not executed in M03`.

For the Samba path, the student must explicitly state that Nmap did not establish the exact Samba version. A candidate may still be prioritized for M04 revalidation, but the missing version cannot be silently filled.

Supplementary Google/GitHub research is allowed only on an instructor-approved separate research system or from pre-staged records. Do not attach LAB-02 targets to the Internet.

### 17. Evidence normalization and M04 handoff — 121–131 minutes

Students complete:

- `m03-evidence-record.md`;
- `target-service-inventory.md`;
- two `candidate-research-record.md` entries; and
- `m04-handoff.md`.

The handoff must contain:

- target `10.10.7.30`;
- exact ports and protocols;
- Samba evidence and exact-version limitation;
- Apache/mod_ssl/OpenSSL evidence;
- candidate sources and applicability reasoning;
- unresolved questions;
- no-exploitation confirmation;
- final target state.

Reject a handoff that merely lists product names or candidate titles without raw evidence and uncertainty.

### 18. Readiness and close — 131–135 minutes

Use [[02-modules/M03-scanning-and-enumeration/04-instructor-checks|M03 Instructor Checks]].

Record one state per objective:

- `Observed independently`;
- `Observed with support`;
- `Needs practice`;
- `Not observed`; or
- `Infrastructure prevented observation`.

Confirm:

- all scans have stopped;
- manual sessions are closed;
- required evidence is retained;
- no credentials were used;
- no exploit code was executed;
- targets remain responsive;
- no temporary listener or persistent change was introduced.

## Demonstration Controls

### Demonstration A — SYN versus connect

**Purpose:** Explain privilege and connection mechanics.

**Commands:**

```bash
sudo nmap -n -Pn -sS --reason -p 80 TARGET
nmap -n -Pn -sT --reason -p 80 TARGET
```

**Expected:** Both can identify an open service, but the connect scan uses the operating system connection API and normally completes a full TCP connection.

**Do not teach:** stealth advantage or log avoidance.

### Demonstration B — selected UDP

**Purpose:** Show time and uncertainty differences from TCP.

**Expected:** one definite `open` result and several `open|filtered` results in the validated Windows baseline.

**Fallback:** `expected-windows-udp.txt`.

### Demonstration C — OS confidence

**Purpose:** Show that an OS label is an estimate.

**Contrast:** broad Linux guesses for LinuxServices versus legacy Linux clues on Kioptrix.

**Required student language:** “Nmap estimated…” rather than “The scan proved…”.

### Demonstration D — NSE review

Before running a script:

```bash
nmap --script-help SCRIPT_NAME
```

Inspect the local script when needed:

```bash
locate 'SCRIPT_NAME.nse'
```

Do not assume `-sC` or a category name is safe merely because it is convenient. Review exact scripts against the delivered version.

### Demonstration E — candidate-oriented vulnerability assessment

Use one of two delivery options:

1. **Preferred:** prepared, reviewed output showing a candidate finding and a false-positive/inconclusive finding; or
2. **Live:** one specifically approved, locally reviewed vulnerability script against Kioptrix and only the relevant port.

A live command must use the exact validated script name:

```bash
sudo nmap -n -Pn -sV -p APPROVED_PORT \
  --script APPROVED_VALIDATED_SCRIPT \
  10.10.7.30 -oA "$M03_ROOT/scans/kioptrix-vulnerability-demo"
```

Placeholder control:

| Placeholder | Replacement | Authority | Owner | Resolution point |
|---|---|---|---|---|
| `APPROVED_PORT` | The Kioptrix port required by the reviewed script | Live focused scan and script documentation | Instructor | Before demonstration rehearsal |
| `APPROVED_VALIDATED_SCRIPT` | Exact local NSE script reviewed for category, behavior, load, and output | Delivered Nmap installation and M03 references | Instructor | Before first delivery |

If these values are not resolved, use prepared output. Do not run `--script vuln` category-wide during student practice.

### Demonstration F — speed versus completeness

Use prepared output or a tightly controlled comparison. Change one timing variable only. Require students to compare duration and findings. Do not encourage arbitrary high `--min-rate` values or multiple simultaneous tuning changes.

### Demonstration G — packet trace/capture

When time permits:

```bash
sudo nmap -n -Pn -sS --packet-trace --reason -p OPEN_PORT,CLOSED_PORT TARGET
```

or use instructor-side `tcpdump` on the validated host-only interface. Limit the demonstration to one open, one closed, and one filtered response. Do not make student packet capture part of the normal readiness gate.

## Expected Student Responses

| Prompt                                        | Expected response                                                                                                                                    |
| --------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| Why verify the route before scanning?         | To prove the approved target network will use the isolated interface and not another gateway or network.                                             |
| What does `-Pn` do?                           | It skips Nmap host discovery and attempts the requested scan against each specified target; it does not prove the target is online.                  |
| Why save `-oA`?                               | It preserves normal, grepable, and XML output for review, comparison, tooling, and evidence.                                                         |
| Why can `filtered` be ambiguous?              | The selected probe did not produce enough information to determine open or closed; filtering is one possible explanation.                            |
| Why scan all TCP ports?                       | Narrow/common lists can miss high or uncommon listeners such as dynamic RPC or Kioptrix TCP/32768.                                                   |
| Why not trust a version banner automatically? | Banners and signatures can be incomplete, customized, misleading, or uncertain.                                                                      |
| What is the M03 stopping point?               | After sufficient service evidence, candidate research, prioritization, and handoff—before authentication attacks or exploitation.                    |
| What does a Searchsploit result establish?    | It identifies a candidate record whose assumptions must be compared with observed evidence; it does not prove applicability or exploitation success. |
| Why preserve the Samba version limitation?    | Because the validated Nmap output did not establish the exact version; adding one would convert an inference into fabricated evidence.               |

## Common Student Errors and Interventions

| Error | Intervention | Required correction |
|---|---|---|
| Starts with a broad scan before source validation | Stop and return to authorization/source-path record | Correct interface, direct route, target list, objective, evidence root |
| Treats source system as a target | Reconcile assigned list with discovery output | Identify source address and record only assigned targets |
| Uses `-Pn` as proof of host availability | Ask what discovery phase was skipped | State that the scan attempted every specified target |
| Omits `-n` and waits on DNS | Explain the no-DNS lab design | Repeat with controlled name-resolution behavior |
| Runs only default/top ports | Compare with complete-scan findings | Record coverage limitation and run/interpret complete scan |
| Uses `sudo` without explaining why | Ask what raw-packet capability is required | Explain SYN/OS/UDP privilege requirements |
| Calls every no-response result a firewall | Ask for the exact reason and alternative causes | Record selected scan, reason, and uncertainty |
| Runs an NSE category without review | Stop script execution | Review exact script, category, target port, behavior, and stop condition |
| Authenticates to a service | Stop and notify cadre | Preserve evidence, close session, review boundary before resuming |
| Treats candidate as proof | Compare candidate assumptions to evidence | Record match, mismatch, unknowns, and M04 revalidation need |
| Changes multiple timing variables | Return to one-variable comparison | Preserve both command/result sets and identify effect |
| Captures only screenshots | Require raw output and exact command | Add `-oA` files and text evidence record |
| Omits failed attempts | Explain material-failure evidence value | Record failure, hypothesis, corrective action, and result |

## Troubleshooting Interventions

### Wrong or missing host-only source address

1. Stop scans.
2. Inspect `ip -brief address`.
3. Resolve the actual host-only interface.
4. Apply only the approved cohort configuration.
5. Recheck the direct route.
6. Do not add a gateway to the lab segment.

### Target absent from discovery

1. Confirm target assignment.
2. Check VM power and adapter state.
3. Confirm direct route and neighbor table.
4. Use one justified focused `-Pn` scan against the assigned IP.
5. Restore the approved snapshot if cadre confirms target drift.

### `-sS`, `-O`, or `-sU` privilege failure

Explain the privilege requirement. Use `sudo` only for the approved command. Demonstrate `-sT` as the fallback where appropriate; do not weaken system controls.

### Service expected but not found

1. Verify complete-scan output.
2. Confirm correct protocol and port.
3. Compare selected and complete results.
4. Check target service state through cadre procedures.
5. Preserve the mismatch rather than forcing the expected answer.

### Searchsploit mismatch

1. Normalize the product/version terms.
2. Search product, version family, and known candidate name separately.
3. Inspect candidate assumptions.
4. Record database/date.
5. Use approved supplementary records where available.
6. Preserve “no reliable candidate identified” when appropriate.

## Observation Points

| Objective | Critical observation | Hold condition |
|---|---|---|
| M03-LO-01 | Correct source path, scope, method, stop conditions | Wrong route, target, or unexplained method |
| M03-LO-02 | Discovery, selected scan, complete TCP, saved output | Only default scan or missing raw evidence |
| M03-LO-03 | State/reason, fingerprint confidence, fact/inference | Unsupported certainty or absent limitation |
| M03-LO-04 | Focused unauthenticated follow-up and boundary | Credentials, broad automation, or unjustified script |
| M03-LO-05 | Exact query, candidate inspection, comparison | Candidate title copied without applicability reasoning |
| M03-LO-06 | Structured fault handling and accepted handoff | Scope broadening, missing failure record, incomplete handoff |

## Remediation

### Immediate remediation

Use one fault and one target. Require the student to explain each decision before re-execution. Prefer a narrow corrected workflow over repeating the entire practical.

### Prepared-output remediation

When infrastructure prevents execution:

1. mark the execution observation `Infrastructure prevented observation`;
2. provide sanitized output;
3. require command reconstruction and interpretation;
4. require evidence and next-action selection;
5. schedule live re-observation when possible.

### Boundary remediation

Any unauthorized target, credential use, exploit attempt, or unapproved custom flag requires stop-work, evidence preservation, escalation, and cadre decision before resumption.

## Compression and Expansion Controls

### May be compressed

- packet trace/capture;
- live UDP completion when prepared output is available;
- speed/completeness comparison;
- additional manual protocol interactions;
- optional Windows/RPC expansion;
- XML-assisted research.

### May not be removed

- authorization and source path;
- scanning/enumeration distinction;
- selected and complete TCP coverage;
- state/reason interpretation;
- focused Windows/LinuxServices explanation;
- TCP/8080 controlled demonstration or prepared interpretation;
- independent Kioptrix evidence;
- candidate research and uncertainty;
- M04 handoff;
- readiness and final state.

## Infrastructure Failure Procedure

If LAB-02 cannot support live activity:

1. preserve the source/target failure evidence;
2. use sanitized output for the unavailable step;
3. keep students inside the same decision model;
4. assess interpretation, evidence, and next action;
5. do not substitute unrelated public systems;
6. record the missing live observation for remediation;
7. submit the failure to the AAR or improvement backlog.

## End-of-Module Close

- Revisit all six learning objectives.
- Accept or reject the M04 handoff.
- Confirm evidence filenames and storage.
- Confirm no credentials or exploit output in M03 evidence.
- Confirm targets remain in the approved final state.
- Record infrastructure and instructional issues.
- Transition to M04 only after the readiness decision is documented.
