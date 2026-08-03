<!-- slide-id: title -->

# M00 — Course Introduction

Operating discipline and technical readiness

---

<!-- slide-id: opening-message -->

## Capability Requires Discipline

- Partner resilience and operational contribution
- Authorization before technical action
- Evidence and final state matter
- Day 1 verifies the baseline

---

<!-- slide-id: objectives -->

## Learning Objectives

- Explain the course and Phase model
- Apply scope and stop-work rules
- Operate the Linux shell safely
- Interpret basic network state
- Verify workstation and lab readiness
- Maintain structured notes and evidence
- Use the Cyber Kill Chain as a mental model

---

<!-- slide-id: course-flow -->

## Course Flow

![CODEC Advanced flow](assets/diagrams/course-flow.svg)

---

<!-- slide-id: phase-one -->

## Phase 1

```text
Foundation → Demonstration → Guided practice
→ Referenced performance → Individual integration
```

M12 concludes Phase 1 as the individual final practical.

---

<!-- slide-id: phase-two -->

## Phase 2

```text
Syndicate planning → Shared operations → Adaptation
→ Coordination → Evidence → Reporting → Handback
```

Team application does not remove authorization or individual accountability.

---

<!-- slide-id: expectations -->

## Expectations and Completion

- At least 90% attendance unless approved otherwise
- M12 and Phase 2 participation are mandatory
- No numerical module grade
- Formative observation and remediation
- Safe conduct, evidence, participation, and cadre judgment

---

<!-- slide-id: environment-model -->

## Course Environment

![Course environment model](assets/diagrams/environment-model.svg)

Actual services and paths come from the cohort environment brief.

---

<!-- slide-id: environment-questions -->

## Before Using a System or Service

1. What is it?
2. How am I authorized to access it?
3. Which source and interface should I use?
4. What activity is permitted?
5. What data may I retain?
6. Who supports it?

---

<!-- slide-id: authorization-model -->

## Pre-Action Verification

```text
Authorization → Source → Target → Path
→ Action → Expected effect
```

A correct target through the wrong path is still a problem.

---

<!-- slide-id: stop-work -->

## Stop-Work

```text
Stop → Preserve context → Avoid further change
→ Notify cadre → Follow direction
```

Uncertainty is a valid stop condition.

---

<!-- slide-id: unexpected-data -->

## Unexpected Data or Behavior

Stop when you encounter:

- unexpected systems or traffic;
- unintended interfaces or routes;
- credentials, PII, malware, or non-exercise data;
- persistent changes or instability; or
- unclear authorization.

---

<!-- slide-id: prohibited-changes -->

## M00 Prohibited Changes

- No `sudo apt full-upgrade`
- No VPN changes
- No VirtualBox network changes
- No workstation reconfiguration without approval
- No target adapter or snapshot changes

Root capability is not blanket authorization.

---

<!-- slide-id: operating-model -->

## M00 Operating Model

```text
Know environment → Confirm authorization → Inspect state
→ Act deliberately → Interpret result → Preserve evidence
→ Restore final state
```

---

<!-- slide-id: linux-model -->

## Linux: Know Where and Who You Are

```bash
whoami
id
groups
pwd
printf '%s\n' "$SHELL"
```

Identity and current location explain many outcomes.

---

<!-- slide-id: linux-paths -->

## Linux Paths

- `/` — filesystem root
- `~` — current user home
- `.` — current directory
- `..` — parent directory
- Absolute paths start with `/`
- Relative paths start from the current directory

---

<!-- slide-id: linux-files -->

## File Workflow

```bash
mkdir -p practice/output
printf '%s\n' 'M00' > practice/note.txt
cp practice/note.txt practice/note-copy.txt
mv practice/note-copy.txt output/
find . -maxdepth 3 -print
```

Predict source and destination state before execution.

---

<!-- slide-id: linux-removal -->

## Safe Removal

```bash
pwd
find temporary -maxdepth 3 -print
rm -r temporary
```

Verify the path and contents before recursive removal.

---

<!-- slide-id: linux-permissions -->

## Permissions

```text
-rwxr-x---
   │  │  └─ others
   │  └──── group
   └─────── owner
```

```text
r = 4   w = 2   x = 1
rwxr-x--- = 750
```

---

<!-- slide-id: linux-processes -->

## Process, Job, Service

- **Process:** running program instance
- **Job:** process/pipeline managed by the current shell
- **Service:** system-managed capability

```bash
ps aux
jobs -l
systemctl status ssh --no-pager
```

---

<!-- slide-id: linux-packages -->

## Approved Package Exercise

```bash
sudo apt update
sudo apt install cowsay
/usr/games/cowsay 'M00 ready'
```

`apt update` refreshes metadata. It is not a system upgrade.

---

<!-- slide-id: linux-pipeline -->

## Pipes and Evidence Capture

```bash
grep 'state=ready' practice.txt \
  | cut -d' ' -f4 \
  | sort \
  | uniq -c \
  | tee ready-services.txt
```

Explain every stage.

---

<!-- slide-id: linux-troubleshooting -->

## Linux Troubleshooting

```text
Read error → Confirm identity/location → Check path
→ Check permissions → Check command → Check process/service
→ Review logs → Change one variable → Record → Escalate
```

---

<!-- slide-id: network-addressing -->

## IPv4 and CIDR

```text
192.168.56.10/24
```

- Address: `192.168.56.10`
- Prefix: `/24`
- Network: `192.168.56.0`
- Broadcast: `192.168.56.255`

Use `ipcalc`; manual binary arithmetic is not required.

---

<!-- slide-id: network-state -->

## Inspect Local Network State

```bash
ip -brief link
ip -brief address
ip route
ip neigh
ss -lntup
```

Do not infer role from an interface name alone.

---

<!-- slide-id: route-selection -->

## Exact Route Selection

```bash
ip route get <APPROVED_TARGET>
```

Check:

- selected interface;
- gateway when present;
- source address; and
- consistency with the approved path.

---

<!-- slide-id: connectivity-ladder -->

## Connectivity Ladder

![Connectivity ladder](assets/diagrams/connectivity-ladder.svg)

Find the last confirmed layer before changing anything.

---

<!-- slide-id: tcp-udp -->

## TCP, UDP, Ports, Services

- TCP: connection-oriented stream
- UDP: datagrams without a TCP handshake
- Port: transport endpoint
- Listener: accepts connections/datagrams
- Service availability is not the same as host reachability

---

<!-- slide-id: core-ports -->

## Core Port Recognition

| Port | Use |
|---:|---|
| 20/21 TCP | FTP |
| 22 TCP | SSH |
| 53 TCP/UDP | DNS |
| 80/443 TCP | HTTP/HTTPS |
| 445 TCP | SMB |
| 3389 TCP | RDP |

---

<!-- slide-id: layered-results -->

## Interpret the Result

```text
Ping succeeds ≠ service works
Route exists ≠ target reachable
Port connects ≠ application healthy
Service responds ≠ authentication succeeds
IP works ≠ DNS works
```

---

<!-- slide-id: dns -->

## DNS and Resolution

```bash
getent hosts <HOSTNAME>
dig <HOSTNAME> A
host <HOSTNAME>
cat /etc/resolv.conf
```

Test name resolution separately from direct IP connectivity.

---

<!-- slide-id: virtualbox-modes -->

## VirtualBox Network Modes

![VirtualBox network modes](assets/diagrams/virtualbox-modes.svg)

Unexpected bridged or NAT connectivity on a vulnerable target requires stop-work.

---

<!-- slide-id: workstation-readiness -->

## Workstation Readiness

Verify:

- Kali and VirtualBox versions;
- at least 20% free storage;
- Firefox ESR, Burp startup, Obsidian, Git, Python;
- four lab packages and exact VM names;
- adapter modes and snapshots; and
- one designated VM startup.

---

<!-- slide-id: vm-boundary -->

## Student VM Boundary

Students may:

- inspect inventory, adapters, and snapshots;
- start the designated VM; and
- restore only when directed.

Students do not import, reconfigure, create networks, or repair the baseline independently.

---

<!-- slide-id: cyber-kill-chain -->

## Cyber Kill Chain

![Cyber Kill Chain](assets/diagrams/cyber-kill-chain.svg)

A high-level methodology—not an exact technical procedure.

---

<!-- slide-id: kill-chain-phases -->

## Seven Phases

1. Reconnaissance
2. Weaponization
3. Delivery
4. Exploitation
5. Installation
6. Command and Control (C2)
7. Actions on Objectives

---

<!-- slide-id: kill-chain-course-map -->

## Course Mapping Is Non-Exclusive

- M01/M03/M07/M13 support reconnaissance
- M04/M06/M08–M10/M14 support exploitation-related activity
- M09/M11 may include limited foothold or session activity
- M08–M12 and Phase 2 support objectives, validation, evidence, and reporting

One module can relate to several phases.

---

<!-- slide-id: defensive-disruption -->

## Defenders Can Act at Every Phase

- Reduce exposure
- Filter and block delivery
- Patch and harden
- Detect execution and installation
- Monitor outbound communication
- Contain, recover, and preserve evidence

---

<!-- slide-id: obsidian -->

## Obsidian Workflow

- One structured M00 note
- Headings, lists, checkboxes, code fences
- Wikilinks for vault notes
- Markdown links for external sources
- Images with surrounding context
- Record material failures and limitations

---

<!-- slide-id: screenshots -->

## Regional Screenshots

```bash
xfce4-screenshooter -r
```

- Print Screen opens region selection
- Choose save or clipboard
- PNG for text-heavy captures
- No external upload
- Annotate only a copy

---

<!-- slide-id: evidence-filename -->

## Evidence Filename

```text
DD-MM-YYYY_HH-mm_<SOURCE>_<TARGET>_<TOOL>_<PURPOSE>.<EXT>
```

Example:

```text
03-08-2026_14-25_kali-local_ip_route-readiness.txt
```

---

<!-- slide-id: evidence-traceability -->

## Evidence Traceability

![Evidence traceability](assets/diagrams/evidence-traceability.svg)

Preserve raw output. Use `<SNIP>` only in the report.

---

<!-- slide-id: observation-interpretation -->

## Separate Evidence from Analysis

- **Observation:** what the evidence directly shows
- **Hypothesis:** possible explanation requiring validation
- **Interpretation:** meaning in activity context
- **Result:** what has or has not been established
- **Limitation:** what remains uncertain

---

<!-- slide-id: readiness-threshold -->

## Readiness Threshold

Independent:

- authorization and stop-work;
- source, target, interface, and route verification.

With references/support:

- Linux, networking, note, and evidence workflow.

No unresolved unsafe or critical infrastructure state.

---

<!-- slide-id: day-two-handoff -->

## Ready for Day 2

You can:

- use the shell and manage files;
- interpret permissions, process, and service state;
- identify interfaces, routes, DNS, and sockets;
- use Obsidian and minimum sufficient evidence;
- explain scope and stop-work; and
- verify the workstation and isolated lab path.

---

<!-- slide-id: summary -->

## M00 Operating Baseline

```text
Authorized environment + Known source/target/path
+ Deliberate Linux/network workflow
+ Useful evidence + Controlled final state
= Readiness for CODEC Advanced
```
