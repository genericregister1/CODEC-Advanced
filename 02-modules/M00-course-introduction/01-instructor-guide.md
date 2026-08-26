---
id: M00-INSTRUCTOR
title: M00 Instructor Guide
type: instructor-guide
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-24
tags: [m00, instructor-guide, linux, networking, readiness, evidence, cyber-kill-chain]
module: M00
module_objectives: [M00-LO-01, M00-LO-02, M00-LO-03, M00-LO-04, M00-LO-05, M00-LO-06, M00-LO-07, M00-LO-08]
poi_activities: [P1-M00-01]
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-24
---

# M00 Instructor Guide

## Delivery Intent

M00 is the full Day 1 operating and technical baseline. Do not reduce it to an administrative opening. Students should leave able to work safely from the bare-metal Kali workstation, interpret common Linux and network state, use the student vault and evidence workflow, and explain where later course activity fits in the Cyber Kill Chain.

The cohort will contain mixed Linux experience. Briefly orient true beginners, then teach the exact commands and decision models required by the course. Students do not need to memorize every command. They must know how to use references, interpret output, and recognize when a change would exceed authorization or the approved workstation baseline.

Consecutive interpretation is expected. Deliver short speaking units, pause after two or three sentences, keep slide text concise, and use live terminal output as the shared reference.

## Authority and Controlled Inputs

Before delivery, resolve:

| ID | Required input | Owner |
|---|---|---|
| M00-PLH-001 | Approved evidence root | Hosting organization/backend operators |
| M00-PLH-002 | Submission route | Hosting organization/backend operators |
| M00-PLH-003 | Completed cohort environment brief | Chief instructor/hosting organization |
| M00-PLH-004 | Cohort build manifest | Backend operators |
| M00-PLH-005 | Approved local test endpoint and permitted tests | Backend operators |
| M00-PLH-006 | Designated readiness VM | Chief instructor/backend operators |
| M00-PLH-007 | Cohort ROE brief | Chief instructor |
| M00-PLH-008 | Classroom/internal service list | Hosting organization |
| M00-PLH-009 | Support and escalation route | Chief instructor/hosting organization |

Do not invent addresses, interface names, credentials, or service URLs in reusable notes. Use the completed cohort artifacts during delivery.

## Instructor Preparation

### Course and program

- Review [[../../00-course/course-overview|Course Overview]].
- Review [[../../00-course/course-policies|Course Policies]].
- Review [[../../00-course/student-requirements|Student Requirements]].
- Review [[../../00-course/assessment-strategy|Assessment Strategy]].
- Review the Day 1 POI blocks and preserve the 480-minute M00 total.
- Confirm the daily closeout remains outside the module.

### Workstations and services

- Confirm identical prepared student equipment.
- Confirm the approved Kali release and desktop configuration.
- Confirm the supported shell behavior for Bash and Zsh examples.
- Confirm the approved VirtualBox version.
- Confirm all four lab packages and exact VM names.
- Confirm one low-risk readiness VM and expected boot state.
- Confirm Firefox ESR, Burp Suite, Obsidian, Git, Python 3, and common network tools.
- Confirm at least 20% free storage on each workstation or prepare remediation.
- Confirm approved Internet research, internal classroom services, and local lab path.
- Confirm the evidence root and submission route.
- Confirm the prebuilt Obsidian vault contains the M00 readiness and evidence templates.

### Command rehearsal

Run every command on the delivered cohort image. Specifically verify:

- the installed default shell;
- `cowsay` availability and package behavior;
- the Kali 2026.2 repository file and successful `sudo apt update`;
- `systemctl` and journal permissions;
- `tracepath` or `traceroute` availability;
- `resolvectl` availability and resolver ownership;
- `nc -vz` option support;
- the approved local endpoint and port;
- `xfce4-screenshooter -r`, `-c`, and `-s` behavior;
- the Xfce keyboard shortcut path and Print Screen conflict state; and
- the VirtualBox GUI labels in the supported version.

### Fallback preparation

Prepare:

- Linux expected output;
- network expected output;
- network failure scenarios;
- VirtualBox inventory and adapter screenshots;
- one correct and one unsafe adapter example;
- expected screenshot shortcut configuration;
- an evidence example; and
- a printed or offline copy of the cohort environment brief.

## Required Environment State

- Student systems are bare-metal Kali; no Kali VM is used.
- Vulnerable local targets are isolated as defined by each lab.
- Internet and local lab interfaces may remain active when route verification confirms separation.
- Students do not alter VPNs, VirtualBox networks, workstation configuration, firewall state, or snapshots.
- The instructor controls any service-state demonstration.
- The only student package change is the approved `cowsay` installation after `sudo apt update`.
- Broad scanning is excluded.

## Time-Boxed Delivery Flow

| POI block | Time | Method | Core output |
|---|---:|---|---|
| `P1-D01-B01` | 30 min | Briefing/discussion | Course and Phase model understood |
| `P1-D01-B02` | 45 min | Policy instruction/scenarios | Stop-work and scope behavior observed |
| `P1-D01-B03` | 180 min | Instruction/demo/guided practice/check | Linux baseline observed |
| `P1-D01-B04` | 120 min | Instruction/demo/guided practice/check | Network baseline observed |
| `P1-D01-B05` | 30 min | Methodology/discussion | Kill Chain model understood |
| `P1-D01-B06` | 60 min | Demo/guided practice | Vault, screenshot, and evidence entry complete |
| `P1-D01-B07` | 15 min | Consolidated readiness review | Readiness decision recorded |

Breaks are instructor-directed and outside the net module time. A practical pause may occur at natural transitions, but do not remove required content.

# Delivery Sequence

## 1. Course Opening and Orientation — 0–30 minutes

### Opening transition

“CODEC Advanced develops technical capability, but capability without authorization, discipline, evidence, and a controlled final state is not professionally usable. Today establishes how we will operate for the rest of the course, then verifies the Linux, networking, workstation, and note-taking baseline required for Day 2.”

### 0–5 minutes — Opening message

Connect:

1. partner-country resilience and operational contribution;
2. professional discipline before technical capability; and
3. the Day 1 technical-readiness challenge.

State TCOD ownership, military/government partner context, SOF and supporting military cyber roles, and partner resilience once. Avoid repeating organizational branding through technical blocks.

### Ask

- “What makes technical access professionally useful rather than merely interesting?”
- “What can make a technically correct action unacceptable?”

### Expected responses

- authorization and scope;
- operational purpose;
- safe method;
- evidence and reporting;
- coordination;
- minimal impact; and
- cleanup/final state.

### 5–12 minutes — Course purpose and audience

Use the authoritative course aim. Explain that prior cybersecurity employment, Active Directory experience, and Windows administration are not required. Acknowledge mixed Linux experience without inviting students to self-label publicly.

### 12–20 minutes — Phase 1 and Phase 2

Use:

```text
Phase 1: Build and individually integrate the technical foundation.
Phase 2: Apply and adapt that foundation as a team in a shared operation.
```

Explain that M12 is the Phase 1 individual final practical. Explain that M13 and M14 occur during the Phase 2 window as a controlled instructional pause.

### 20–25 minutes — Module progression

Walk through capability groups rather than reading every title mechanically:

- operating discipline and information handling;
- transfer, discovery, and initial access;
- Active Directory fundamentals through compromise;
- integrated final practical;
- web capability during Phase 2; and
- shared scenario operations and reporting.

### 25–28 minutes — Expectations and completion

State:

- 90% attendance unless an exception is approved;
- M12 and Phase 2 participation are mandatory;
- no numerical grade;
- M00 checks are formative;
- references and peer assistance are expected in normal Phase 1 work; and
- safety or readiness issues may produce a temporary activity hold.

### 28–30 minutes — Environment preview

Show the generic environment diagram. State that the completed cohort environment brief owns actual services and access details.

### Criteria to continue

Students can state the Phase 1/Phase 2 distinction, identify M12, and explain that course completion is based on a qualitative pattern rather than one test score.

## 2. Authorization and Operating Rules — 30–75 minutes

### Transition

“Before we use the workstation, we must know what makes an action authorized and what to do when the system, route, data, or behavior differs from expectation.”

### 30–40 minutes — Authorization and scope

Teach scope as a combination of:

- source system;
- target system/service/account/object;
- network path;
- time;
- tool/technique;
- data handling;
- service-health limits; and
- final state.

Use the pre-action model:

```text
Authorization → Source → Target → Path → Action → Expected effect
```

### Scenario A — Right target, wrong interface

Present a student preparing to contact an approved local VM while `ip route get` selects an Internet-facing interface.

Expected response:

- do not continue;
- preserve route output;
- notify cadre;
- do not add/change routes independently.

### 40–48 minutes — Stop-work

Teach:

```text
Stop → Preserve context → Avoid further change → Notify cadre
→ Follow instructor direction
```

Notification methods are informal: raise a hand, verbally say “stop-work,” or contact the assigned student-facing instructor.

Emphasize uncertainty as sufficient reason.

### Scenario B — Unexpected data

Show a hypothetical directory containing unexpected credentials or PII.

Expected response:

- stop;
- do not open/copy further;
- preserve path/window/context;
- notify cadre.

### 48–58 minutes — Dual-connected Kali and unexpected traffic

Explain that Internet and isolated lab interfaces may remain active when the route to a target is verified. The instructor may impose a more restrictive rule for a specific lab.

If a vulnerable VM appears to generate unexpected Internet-bound traffic:

- stop the activity;
- preserve the visible route/connection state;
- follow instructor direction before power-off or adapter changes unless immediate impact requires urgent containment.

### 58–66 minutes — Data, evidence, screenshots, and artifacts

Cover:

- minimum necessary collection;
- no unrelated data;
- no unnecessary credentials or hashes;
- package/report handling marking;
- raw output preservation;
- approved storage/submission paths; and
- retention/deletion responsibilities at course closeout.

### 66–72 minutes — Prohibited changes and cleanup

State M00 restrictions clearly:

- no `sudo apt full-upgrade`;
- no VPN changes;
- no VirtualBox network creation/modification;
- no workstation reconfiguration without approval.

Add the broader excluded system changes from the student notes.

### 72–75 minutes — Acknowledgement and check

Students complete the policy acknowledgement in the readiness record. Ask M00-KC-04 through M00-KC-08.

### Hold conditions

Do not start technical activity when a student cannot independently identify the stop-work sequence or intends to change routes, adapters, VPNs, or systems to resolve uncertainty.

# Linux Revisit — 75–255 minutes

## 3. Linux Orientation and Starting State — 75–90 minutes

### Transition

“We will begin with the operating system underneath the tools. The goal is not command memorization. The goal is to know where you are, who you are, what a command will affect, how to interpret output, and when to stop.”

### M00-CMD-001 — Identify user, shell, groups, and location

```bash
whoami
id
groups
pwd
printf '%s\n' "$SHELL"
ps -p $$ -o pid,comm,args
```

### Expected discussion

- Current identity may belong to `sudo` or other groups.
- Group membership affects access but does not create course authorization.
- `$SHELL` may report the configured login shell; `ps -p $$` confirms the running shell process.

### Brief Linux/Windows comparison

Keep to five minutes:

- `/` versus drive letters;
- case-sensitive paths;
- owner/group/other permissions;
- command pipelines;
- package manager; and
- text-focused administration.

### Criteria to continue

Students can identify their user, shell, groups, home directory, and current directory.

## 4. Filesystem, Paths, and Help — 90–115 minutes

### M00-CMD-002 — Create the practice workspace

```bash
mkdir -p ~/course-workspace/M00/{linux-practice,output,temporary}
cd ~/course-workspace/M00/linux-practice
pwd
ls -lah ..
```

Replace the path with the approved cohort workspace when different.

### Teach

- absolute and relative paths;
- `.`, `..`, `~`, and `cd -`;
- important filesystem locations;
- shell expansion of `~`;
- case sensitivity.

### M00-CMD-003 — Navigation sequence

```bash
cd /etc
pwd
cd ../var/log
pwd
cd ~
pwd
cd -
pwd
cd ~/course-workspace/M00/linux-practice
```

### M00-CMD-004 — Help and command discovery

```bash
command -v ip
type cd
type ls
which python3
whereis ssh
ip --help | less
man ip
apropos 'network route'
```

### Common misconceptions

- `which` is not the only or always best command-discovery method.
- `cd` is a shell built-in, not normally an external executable.
- Manual pages describe installed behavior and are preferable to remembered Internet snippets.

### Guided check

Ask students to locate `curl`, determine whether `cd` is built-in, and find a manual page related to routes.

## 5. File Creation, Viewing, Editing, Copying, Moving, and Removal — 115–150 minutes

### M00-CMD-005 — Create and append text

```bash
touch briefing.txt
printf '%s\n' 'CODEC Advanced M00 Linux practice' > briefing.txt
printf '%s\n' 'Second line' >> briefing.txt
file briefing.txt
stat briefing.txt
cat briefing.txt
```

Explain overwrite versus append before execution.

### M00-CMD-006 — View with multiple tools

```bash
cat briefing.txt
head -n 1 briefing.txt
tail -n 1 briefing.txt
less briefing.txt
```

Demonstrate `Space`, `b`, `/`, `n`, and `q` in `less`.

### M00-CMD-007 — Nano

```bash
nano briefing.txt
```

Students add one line, save, and exit.

### Vim survival demonstration

```bash
vim briefing.txt
```

Demonstrate `i`, `Esc`, `:wq`, and `:q!`. Use the approved joke once. Do not allow this to become an editor debate.

### M00-CMD-008 — Copy and move

```bash
cp briefing.txt briefing-copy.txt
mkdir archive
mv briefing-copy.txt archive/
mv briefing.txt orientation.txt
ls -lah
ls -lah archive/
```

Ask students to predict source and destination state before each command.

### M00-CMD-009 — Safe removal

```bash
rm archive/briefing-copy.txt
rmdir archive
mkdir -p temporary/example
printf '%s\n' disposable > temporary/example/item.txt
find temporary -maxdepth 3 -print
rm -r temporary
```

Before `rm -r`, require students to show `pwd` and `find` output. Do not demonstrate dangerous wildcard patterns.

### Criteria to continue

Students complete M00-PC-05 through M00-PC-09 independently or after one correction.

## 6. Ownership and Permissions — 150–180 minutes

### M00-CMD-010 — Inspect permissions

```bash
ls -l orientation.txt
stat orientation.txt
```

Write the classes on the board:

```text
owner | group | others
```

### M00-CMD-011 — Apply and interpret modes

```bash
chmod 640 orientation.txt
ls -l orientation.txt
chmod 750 orientation.txt
ls -l orientation.txt
chmod u-x orientation.txt
ls -l orientation.txt
```

Expected final mode after `u-x` from `750` is `650`, not `640`; use this to make students read actual output. Then restore:

```bash
chmod 640 orientation.txt
```

### Symbolic/octal practice

Ask students to interpret:

- `644`;
- `600`;
- `750`;
- `rwxr-x---`;
- `rw-r-----`.

### M00-CMD-012 — Identity and ownership context

```bash
id
getent group sudo
ls -l orientation.txt
```

Demonstrate `chown` syntax without requiring an ownership change unless the local exercise needs restoration:

```bash
sudo chown "$USER":"$(id -gn)" orientation.txt
```

### Special bits recognition

```bash
ls -ld /tmp
```

Briefly identify sticky bit. Do not assess SUID/SGID/sticky-bit calculations.

### Common misconception

Do not permit `chmod 777` as a general repair. Ask what access is actually required and why.

## 7. Processes, Jobs, Services, and Logs — 180–205 minutes

### M00-CMD-013 — Process inspection

```bash
ps
ps aux | less
pgrep -a xfce4-terminal
```

### M00-CMD-014 — Shell job lifecycle

```bash
sleep 300 &
jobs -l
fg %1
```

After `fg`, instruct students to press `Ctrl+Z`, then:

```bash
jobs -l
bg %1
jobs -l
kill %1
jobs -l
```

If job numbering differs, students use the displayed job number.

### M00-CMD-015 — Service inspection

Select a harmless installed service. `ssh` is common, but validate cohort state.

```bash
systemctl is-active ssh
systemctl is-enabled ssh
systemctl status ssh --no-pager
journalctl -u ssh --no-pager -n 20
```

Explain service state, enablement, process information, and recent logs.

### Instructor-only service state demonstration

Only if validated and safe:

```bash
sudo systemctl start ssh
systemctl is-active ssh
sudo systemctl stop ssh
systemctl is-active ssh
```

State the expected initial and final state before changing it. Students observe only.

### Failure handling

If journal access is restricted, explain the permission boundary rather than using broad privilege changes. The instructor may run the approved `sudo journalctl` demonstration.

## 8. Packages, Variables, Pipes, Redirection, and Text Processing — 205–235 minutes

### M00-CMD-016 — Package inspection

```bash
apt search '^cowsay$'
apt show cowsay
apt-cache policy cowsay
dpkg -l cowsay
```

### M00-CMD-017 — Approved package exercise

Before execution, state:

- `apt update` refreshes metadata;
- no system-wide upgrade is permitted;
- `cowsay` is the approved harmless package;
- unexpected repository errors trigger stop and escalation.

```bash
sudo apt update
sudo apt install cowsay
command -v cowsay || ls -l /usr/games/cowsay
/usr/games/cowsay 'M00 ready'
```

Do not add `-y` by default; allow students to read the package plan and confirm deliberately.

### M00-CMD-018 — Variables and quoting

```bash
COURSE_MODULE=M00
printf '%s\n' "$COURSE_MODULE"
export COURSE_MODULE
printenv COURSE_MODULE
name='student'
printf '%s\n' '$name'
printf '%s\n' "$name"
printf '%s\n' "Course user: $name"
printf '%s\n' "$PATH"
```

### M00-CMD-019 — Pipe and redirection basics

```bash
printf '%s\n' alpha beta alpha gamma | sort | uniq -c
printf '%s\n' 'readiness check' > result.txt
printf '%s\n' 'second result' >> result.txt
cat result.txt
```

### M00-CMD-020 — Practice-data pipeline

Copy the supplied student-safe file into the current directory, then:

```bash
grep 'state=ready' linux-text-processing-practice.txt \
  | cut -d' ' -f4 \
  | sort \
  | uniq -c \
  | tee ../output/ready-services.txt
```

Ask each student to explain every stage.

### M00-CMD-021 — Combined output capture

Use a harmless command that produces both stdout and stderr:

```bash
{ printf '%s\n' 'standard output'; ls /definitely-not-present; } \
  2>&1 | tee ../output/combined-output.txt
```

Explain raw output preservation and `<SNIP>` only in reports.

## 9. Linux Independent Check and Remediation — 235–255 minutes

Students independently complete a short integrated task:

1. identify user, groups, shell, and directory;
2. create a directory and plain-text file;
3. edit it with Nano;
4. copy and move it;
5. set and interpret `640` and `750` modes;
6. manage a `sleep` job;
7. inspect the selected service and its logs;
8. run the text-processing pipeline and save output; and
9. clean the disposable content while preserving required output.

Use M00-PC-04 through M00-PC-16. Provide embedded remediation. Exact command memorization is not required.

# Networking Revisit — 255–375 minutes

## 10. IPv4, CIDR, and Local/Remote Reasoning — 255–275 minutes

### Transition

“Linux tells us what the workstation is doing. Networking tells us where a command will go and which layer actually failed.”

### Teach

- 32-bit IPv4 address;
- prefix length;
- network and host portions;
- network and broadcast address;
- local versus remote destination;
- default gateway;
- tool-assisted subnet calculation.

### M00-CMD-022 — Tool-assisted calculation

```bash
ipcalc 192.168.56.10/24
ipcalc 192.168.56.130/25
```

If `ipcalc` is absent, use prepared output rather than installing another package.

### Immediate checks

Ask whether pairs are local under supplied prefixes. Do not require manual binary arithmetic.

## 11. Interfaces, Addresses, MAC Addresses, and Neighbor State — 275–295 minutes

### M00-CMD-023 — Link and address inspection

```bash
ip -brief link
ip -brief address
ip link
ip address
```

Students identify likely roles from the cohort brief, address, route, and adapter—not name alone.

### M00-CMD-024 — Neighbor state

```bash
ip neigh
ip neigh show dev <LAB_INTERFACE>
```

Before and after one approved local contact:

```bash
ip neigh show dev <LAB_INTERFACE>
ping -c 1 <APPROVED_LOCAL_TARGET>
ip neigh show dev <LAB_INTERFACE>
```

Explain `REACHABLE`, `STALE`, `INCOMPLETE`, and `FAILED` as state examples without requiring memorization of every neighbor-state transition.

### Stop condition

If the supplied target would use the wrong interface or an unexpected target responds, stop and follow the authorization model.

## 12. Routes and Multiple Interfaces — 295–320 minutes

### M00-CMD-025 — Route table

```bash
ip route
```

Identify:

- connected routes;
- default route;
- gateway;
- source address;
- metrics where present.

### M00-CMD-026 — Exact route selection

```bash
ip route get <APPROVED_LOCAL_TARGET>
ip route get <APPROVED_INTERNET_DESTINATION>
```

Use documentation-only fallback output when live external checks are restricted.

### Teaching point

Longest-prefix match is conceptual: a more-specific local lab route normally wins over the default route. Do not teach policy-routing configuration.

### Controlled failure

Show a route to the wrong interface in prepared output. Ask students what is proven, what is unsafe, and what they must not change independently.

## 13. TCP, UDP, Ports, and Socket State — 320–340 minutes

### Explain

- TCP connection-oriented behavior;
- UDP datagrams and uncertain negative results;
- client and listener roles;
- source and destination ports;
- conventional ports versus actual observed service;
- listening versus established state.

### M00-CMD-027 — Socket inspection

```bash
ss -lntup
ss -tnp
ss -uan
```

Use actual output to identify one loopback listener and one established client connection when available.

### Core ports

Review FTP 20/21, SSH 22, DNS 53, HTTP 80, HTTPS 443, SMB 445, and RDP 3389. Preview Kerberos, LDAP/LDAPS, and WinRM.

### M00-CMD-028 — Single-port check

```bash
nc -vz <APPROVED_TARGET_IP> <APPROVED_PORT>
```

Or:

```bash
curl -I http://<APPROVED_HOST_OR_IP>:<PORT>/
```

Do not expand to ranges or scanning methodology.

## 14. DNS, Hostname Resolution, and Path Testing — 340–355 minutes

### M00-CMD-029 — Resolver inspection

```bash
cat /etc/hosts
cat /etc/resolv.conf
getent hosts <APPROVED_HOSTNAME>
dig <APPROVED_HOSTNAME> A
dig -x <APPROVED_IP>
host <APPROVED_HOSTNAME>
nslookup <APPROVED_HOSTNAME>
resolvectl status
```

Run only tools present and relevant to the cohort image.

### M00-CMD-030 — Path test

```bash
tracepath <APPROVED_INTERNET_DESTINATION>
```

Or:

```bash
traceroute <APPROVED_INTERNET_DESTINATION>
```

Explain that hidden or non-responding hops do not automatically identify the failure point.

### Controlled DNS failure

Present direct-IP success with hostname failure. Expected next action: inspect local hosts/resolver/DNS, not repeat application testing indefinitely.

## 15. Packet Visibility Demonstration — 355–360 minutes

Instructor only. Select the correct approved interface.

### M00-CMD-031 — Short live capture

```bash
sudo tcpdump -ni <APPROVED_INTERFACE> 'arp or icmp or tcp port <APPROVED_PORT>'
```

Generate one ARP/ICMP/TCP sequence against the approved endpoint, then stop with `Ctrl+C`.

Teaching points:

- ARP/neighbor resolution for local IPv4;
- ICMP echo request/reply;
- TCP connection attempt;
- capture visibility does not replace route or application interpretation.

Do not save a PCAP or introduce capture analysis in M00.

## 16. Networking Independent Check and Remediation — 360–375 minutes

Students independently:

1. identify Internet-facing and lab-facing interfaces;
2. identify addresses, prefixes, and MAC addresses;
3. identify connected and default routes;
4. use `ip route get` for supplied local and remote destinations;
5. inspect neighbor state;
6. test approved host reachability;
7. test one specified TCP port;
8. resolve one approved hostname; and
9. explain one controlled failure scenario.

Use M00-PC-17 through M00-PC-24.

# Cyber Kill Chain — 375–405 minutes

## 17. Purpose and Limitations — 375–380 minutes

### Transition

“We now have the operating foundation. The Cyber Kill Chain provides a high-level view of how later technical actions can fit into a wider operation.”

Attribute the framework to Lockheed Martin. State that it is a mental model, not an exact command sequence.

## 18. Seven Phases — 380–393 minutes

Use the supplied notes’ terminology and sequence:

1. Reconnaissance.
2. Weaponization.
3. Delivery.
4. Exploitation.
5. Installation.
6. Command and Control (C2).
7. Actions on Objectives.

Use the approved refined Installation wording: establishing tools, malware, or another foothold.

For each phase, provide:

- attacker intent;
- one concise example;
- one defensive opportunity; and
- one or more non-exclusive module relationships.

Keep Mirai as an optional brief C2 example only if time permits.

## 19. Course Mapping and Discussion — 393–405 minutes

Use the non-exclusive mapping from the student notes. Ask:

- “Where might M03 fit?”
- “Can reconnaissance happen after initial access?”
- “Does M04 belong only to Exploitation?”
- “Where do evidence, reporting, cleanup, and impact validation fit?”

Expected conclusions:

- one module can relate to several phases;
- one phase can recur;
- the model does not authorize activity;
- module/lab guides provide the exact technical procedure; and
- defensive action can occur at every phase.

Mention MITRE ATT&CK only as a complementary behavior-oriented model.

# Notes, Screenshots, Evidence, and Reporting — 405–465 minutes

## 20. Student Workspace and Obsidian — 405–423 minutes

### Transition

“A technically correct action that cannot be reconstructed or explained is weak evidence. We will build a simple note and evidence workflow that remains usable under time pressure.”

Show the approved student vault and folder structure:

```text
notes/
evidence/output/
evidence/screenshots/
evidence/reports/
downloads/
temporary/
templates/
```

Create `M00-course-introduction.md` in the approved module folder.

Demonstrate:

- headings;
- unordered/ordered lists;
- checkboxes;
- fenced code blocks;
- Wikilinks;
- external Markdown links;
- embedded image; and
- one note/tip/warning/question callout.

Do not require community plugins.

## 21. Screenshot Configuration — 423–435 minutes

### M00-CMD-032 — Regional capture

```bash
xfce4-screenshooter -r
```

Demonstrate optional clipboard and save behavior:

```bash
xfce4-screenshooter -r -c
xfce4-screenshooter -r -s "<APPROVED_SCREENSHOT_DIRECTORY>"
```

Configure Print Screen through the validated Xfce keyboard shortcut path to launch:

```text
xfce4-screenshooter -r
```

Required behavior: rectangular region selection, then user chooses save or clipboard.

State:

- PNG default;
- no external upload;
- cursor only when relevant;
- local approved path;
- no unrelated personal information;
- annotate only a copy when useful.

## 22. Evidence Model — 435–452 minutes

Teach the filename:

```text
DD-MM-YYYY_HH-mm_<SOURCE>_<TARGET>_<TOOL>_<PURPOSE>.<EXT>
```

Explain the required fields from the evidence practice record.

Use the traceability model:

```text
Objective → Context → Action → Output → Observation
→ Hypothesis → Interpretation → Result → Limitation
→ Corrective action → Final state
```

### M00-CMD-033 — Evidence capture example

```bash
ip route get <APPROVED_LOCAL_TARGET> \
  2>&1 | tee "<APPROVED_OUTPUT_DIRECTORY>/DD-MM-YYYY_HH-mm_kali-<TARGET>_ip_route-check.txt"
```

Use an actual resolved filename during the demonstration.

Explain:

- exact command preservation;
- raw output unchanged;
- `<SNIP>` only in the report;
- observation versus interpretation;
- material failures and assistance;
- limitation; and
- final state when relevant.

### Text versus screenshot comparison

Show:

- route output as text;
- VirtualBox adapter state as screenshot plus context;
- a poor screenshot-only shell example;
- an excessive screenshot sequence.

## 23. Student Evidence Warm-Up — 452–465 minutes

Students complete one short evidence entry from a command already performed. Recommended activity: `ip route get` to the approved local test endpoint or a Linux pipeline result.

Cadre review every readiness record and sample the supporting raw artifacts unless an issue is found.

Use M00-PC-32 through M00-PC-37.

# Workstation and Lab Readiness Consolidation — 465–480 minutes

## 24. Embedded readiness work completed throughout the day

The final 15 minutes confirm rather than begin readiness. Students should already have checked OS/tool state, network interfaces/routes, workspace, and evidence workflow.

## 25. VirtualBox GUI Check — 465–473 minutes

Using the readiness record, students verify:

- VirtualBox version against the cohort manifest;
- four lab packages and exact VM names;
- no unexpected running VM;
- adapter modes;
- snapshot presence; and
- one designated readiness VM startup.

Do not use `VBoxManage` in M00. Do not create or change networks, adapters, or snapshots.

### Ask

- “Why is Host-only Adapter normally used for vulnerable local targets?”
- “What should you do when a VM is missing?”
- “What does an unexpected Bridged Adapter require?”

### Expected responses

- local isolation with host access;
- stop and escalate to backend/range personnel;
- stop-work and instructor review.

## 26. Final Readiness Review — 473–480 minutes

Instructors review every readiness record and identify:

- ready;
- ready with remediation;
- hold affected activity; or
- infrastructure recovery required.

Confirm M01, M02, and M03 minimum readiness.

### Closing transition

“Day 2 assumes you can identify the source system, navigate and manage files, understand basic interface and route state, preserve useful notes and evidence, and stop when authorization or technical state is uncertain. Any remaining issue now has an owner and a recovery path.”

# Instructor Questions and Expected Answers

Use [[02-modules/M00-course-introduction/04-instructor-checks|M00 Instructor Checks]] for the complete register. Prioritize:

- M00-KC-04–08 before technical activity;
- M00-KC-15–20 during Linux;
- M00-KC-23–29 during networking;
- M00-KC-30–34 during readiness;
- M00-KC-35–41 during evidence; and
- M00-KC-42–45 during the Cyber Kill Chain.

# Common Delivery Risks

## Mixed Linux experience

Do not split the class into “beginners” and “advanced” tracks. Keep the same required baseline, permit faster students to use enrichment prompts, and assign cadre attention to students who require step-by-step support.

## Package repository failure

If `sudo apt update` fails:

- stop the package exercise;
- preserve the exact error;
- do not change repository branch or source files;
- notify backend personnel;
- demonstrate `cowsay` from a prepared workstation or output; and
- record infrastructure prevented observation if necessary.

## Service-state variation

Do not require `ssh` or another service to match sample state. Assess interpretation. If a service-state change is demonstrated, state and restore the approved final state.

## Resolver variation

If `resolvectl` is not available, use `getent`, `dig`, `host`, and resolver files. Do not spend the block repairing or replacing the resolver.

## Network endpoint failure

Use prepared endpoint output and controlled failure scenarios. Do not substitute public systems as targets.

## VirtualBox discrepancy

Students do not repair it. Record the discrepancy, preserve GUI state, notify backend personnel, and use the fallback package.

## Screenshot shortcut conflict

Use the graphical application or terminal command for continuity, then assign shortcut repair to backend personnel. Do not consume the whole evidence block troubleshooting desktop configuration.

# Material That May Be Compressed

When interpretation or infrastructure reduces available time, compress:

- the Linux/Windows comparison;
- special-bit recognition;
- the number of protocol port examples;
- Mirai historical example;
- optional `resolvectl` demonstration;
- optional Vim editing beyond survival commands;
- extra Obsidian callout examples; and
- enrichment discussion for experienced students.

# Material That May Not Be Removed

Do not remove:

- course and Phase model;
- authorization, source/target/path verification, and stop-work;
- M00 prohibited changes;
- Linux file, permission, job, service inspection, package, pipeline, and cleanup practice;
- interface, address, route, neighbor, socket, DNS, and layered connectivity reasoning;
- host-only isolation and VirtualBox readiness;
- Obsidian note and evidence workflow;
- regional screenshot configuration;
- Cyber Kill Chain seven-phase model and limitations;
- individual readiness record; or
- remediation and hold decision.

# Fallback Order

1. Troubleshoot without changing the approved baseline.
2. Use a replacement workstation when the chief instructor directs.
3. Permit temporary paired observation.
4. Use prepared output or screenshots for concept continuity.
5. Schedule an individual practical recovery check.
6. Hold affected technical activity when authorization, safety, isolation, or critical access remains unresolved.

# End-of-Module Administration

- Verify all temporary user-owned processes/listeners are stopped.
- Verify disposable practice content is removed.
- Verify evidence and readiness files are preserved in the approved root.
- Verify the designated VM final state.
- Verify no VirtualBox network/snapshot changes occurred.
- Record unresolved infrastructure dependencies.
- Transfer non-critical technical remediation to the approved recovery window.
- Do not duplicate the POI-controlled daily closeout inside M00.
