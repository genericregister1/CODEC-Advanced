---
id: M03-LABS
title: M03 Lab Integration
type: lab-integration
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-03
tags: [lab-integration, lab-02, scanning, enumeration, readiness]
module: M03
labs: [LAB-02]
module_objectives: [M03-LO-01, M03-LO-02, M03-LO-03, M03-LO-04, M03-LO-05, M03-LO-06]
---

# M03 Lab Integration

## Authoritative Laboratory

| Lab | M03 purpose | Student reference | Cadre references |
|---|---|---|---|
| [[../../03-labs/LAB-02-scanning-enumeration-exploitation/00-lab-overview\|LAB-02]] | Three-target discovery, scanning, focused enumeration, controlled packet/filter demonstration, candidate research, and M04 handoff | [[../../03-labs/LAB-02-scanning-enumeration-exploitation/02-quick-reference\|Quick reference]] | [[../../03-labs/LAB-02-scanning-enumeration-exploitation/01-lab-guide\|Lab guide]]; [[../../03-labs/LAB-02-scanning-enumeration-exploitation/03-validation-checklist\|Validation checklist]] |

## Authoritative Topology

```text
Bare-metal Kali workstation: 10.10.7.1/24 recommended
Host-only network:            10.10.7.0/24
Gateway on lab segment:       none
DNS on lab segment:           none
DHCP in final state:          disabled

10.10.7.10  Windows 10 Pro
10.10.7.20  lin-services
10.10.7.30  Kioptrix Level 1
```

The actual host-only interface name is deployment-variable and must be resolved before delivery. Do not hard-code `vboxnet0`, `vboxnet1`, `eth1`, or another interface name into the student workflow.

The August 2026 technical validation used a temporary Kali VM at `10.10.7.40`. That source configuration validates the target baselines only; it is not the classroom source design.

## Objective-to-Lab Mapping

| Objective | LAB-02 activity | Required evidence |
|---|---|---|
| M03-LO-01 | Confirm source address/interface, direct route, target range, evidence root, and stop conditions | Source-path and scope record |
| M03-LO-02 | Discover the subnet; selected/common-port and complete TCP scans | `-oA` output and host/service inventory |
| M03-LO-03 | Interpret selected outputs, OS uncertainty, filtered TCP/8080, UDP ambiguity, and scan differences | Interpretation entries and instructor questioning |
| M03-LO-04 | Focused Windows, LinuxServices, and Kioptrix enumeration | Target-specific enumeration records |
| M03-LO-05 | Searchsploit research for Kioptrix Samba and Apache/mod_ssl paths | Candidate records and applicability rationale |
| M03-LO-06 | Troubleshoot one fault and produce the M04 handoff | Failure/corrective-action entry and handoff record |

## Validated Target Baseline

### Windows 10 Pro — `10.10.7.10`

Validated open TCP ports include:

```text
135, 139, 445, 3389, 5040, 5357, 5985, 47001,
49664, 49665, 49666, 49667, 49668, 49669, 49670, 49671
```

Focused results include:

- Microsoft Windows RPC;
- NetBIOS session service;
- SMB dialects `2.0.2`, `2.1`, `3.0`, `3.0.2`, and `3.1.1`;
- RDP CredSSP/NLA and RDSTLS;
- Microsoft HTTPAPI/2.0 on TCP/5985; and
- Windows 10 OS-family estimation.

Selected UDP validation:

```text
137/udp  open
138/udp  open|filtered
1900/udp open|filtered
3702/udp open|filtered
5353/udp open|filtered
5355/udp open|filtered
```

Dynamic RPC ports and optional Windows listeners may vary between builds or restarts. Students record observed results and compare them with the baseline rather than forcing exact equality.

### LinuxServices — `10.10.7.20`

Validated state:

```text
21/tcp   open      vsftpd 3.0.5
22/tcp   open      OpenSSH 10.2p1 Ubuntu
25/tcp   open      Postfix
80/tcp   open      Gunicorn / AuthLab
8080/tcp filtered  under the normal SYN scan
8080/tcp open      under the approved SYN+URG demonstration
```

HTTP behavior:

- `/` returns `302 FOUND` and redirects to `/login`;
- `/health` returns `200 OK`;
- `X-Lab-Target: AuthLab` is present; and
- the server identifies as Gunicorn.

### Kioptrix Level 1 — `10.10.7.30`

Validated open TCP ports:

```text
22, 80, 111, 139, 443, 32768
```

Validated service evidence:

```text
22/tcp    OpenSSH 2.9p2
80/tcp    Apache 1.3.20, mod_ssl 2.8.4, OpenSSL 0.9.6b
111/tcp   rpcbind v2
139/tcp   Samba smbd, exact version not established by validated Nmap output
443/tcp   Apache 1.3.20, mod_ssl 2.8.4, OpenSSL 0.9.6b
32768/tcp RPC status service
```

The exact Samba-version limitation must be preserved. Do not fabricate a version to make the M04 candidate appear proven.

## Instructor Setup

1. Restore the approved snapshots:
   - `WIN10_NMAP_TARGET_READY`
   - `LINUXSERVICES_ISOLATED_READY`
   - `KIOPTRIX_STATIC_IP_READY`
2. Confirm that every target has only the approved host-only adapter.
3. Confirm no target default gateway or external DNS.
4. Resolve the bare-metal Kali host-only interface and address.
5. Validate the three target addresses and expected service baselines.
6. Validate the TCP/8080 normal SYN and SYN+URG results.
7. Confirm Searchsploit is installed and the local database produces usable candidate records.
8. Review the NSE allowlist against the delivered Nmap version.
9. Place the M03 exercise templates in the approved student location.
10. Remove previous student output and command history that would disclose answers.

## Required Student Starting State

Students receive:

- the authorized range `10.10.7.0/24`;
- the scanning objective;
- the approved source-system and evidence-root requirements;
- the M03 notes and LAB-02 quick reference;
- no target credentials for M03 core activity; and
- no previous scan results.

Students should not receive the cadre credential inventory, target build instructions, exploitation commands, or expected exact Kioptrix candidate answer before their independent activity.

## Delivery Sequence

1. Source-path and isolation readiness.
2. Host discovery and target reconciliation.
3. Selected/common-port scans and complete TCP scans.
4. Windows guided enumeration and UDP demonstration.
5. LinuxServices guided enumeration.
6. Instructor-controlled TCP/8080 comparison.
7. Kioptrix independent enumeration.
8. Candidate research and prioritization.
9. Evidence normalization and M04 handoff.
10. Final-state confirmation.

## Evidence Files

Recommended student structure:

```text
M03-evidence/
├── scans/
├── notes/
├── research/
└── handoff/
```

Required artifacts:

- discovery `-oA` set;
- selected/common-port scan output;
- complete TCP scan output for assigned targets;
- focused Windows and LinuxServices records;
- focused Kioptrix output;
- one evidence record;
- one candidate-research record per M04 path;
- M04 handoff; and
- final-state confirmation.

## Stop Conditions

Stop the affected activity and notify cadre when:

- an unexpected system appears;
- a target address does not map to the expected VM;
- a route or gateway could send traffic outside the host-only segment;
- target instability, repeated service crashes, or unexpected persistent change occurs;
- a script or command is outside the approved allowlist;
- authentication or exploit execution would be required to continue;
- sensitive, real, or non-exercise data appears; or
- authorization is uncertain.

## Reset and Cleanup

M03 does not intentionally modify target state. Students must:

- stop running scans;
- close manual protocol sessions with the normal protocol exit command;
- retain only required evidence in the approved location;
- remove temporary local scratch output when directed;
- confirm no temporary listener was started;
- confirm all target VMs remain responsive; and
- notify cadre of any drift or service instability.

Use the LAB-02 reset procedures when a target drifts. Do not repair the target ad hoc during student activity unless directed.

## Infrastructure Fallback

When the source path, target VM, service, UDP timing, or complete scan prevents observation:

1. record `Infrastructure prevented observation`;
2. use the sanitized expected-output assets in `assets/demonstrations`;
3. require the student to interpret scope, command, output, uncertainty, and next action;
4. preserve the live failure and corrective-action record; and
5. defer the missing execution observation for remediation when infrastructure is restored.

Prepared output is a substitute for interpretation evidence, not automatic proof of independent execution.

## Direct LAB-02 Changes Approved for M03

- Normalize the source to bare-metal Kali and remove the stale Kali-VM/`10.10.7.50` classroom assumption.
- Preserve the deployment-variable interface name.
- Preserve the three targets, addresses, services, snapshots, and TCP/8080 behavior.
- Separate M03 enumeration from M04 exploitation boundaries.
- Pin validated target results and add fallback output.
- Revise the student quick reference.
- Retain unresolved TODO items until substantively resolved.

No LAB-02 redesign, additional VM, target replacement, or authenticated-enumeration expansion is authorized by this workstream.
