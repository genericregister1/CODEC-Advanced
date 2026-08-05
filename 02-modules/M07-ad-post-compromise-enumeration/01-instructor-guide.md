---
id: M07-INSTRUCTOR
title: M07 Instructor Guide
type: instructor-guide
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-05
tags: [active-directory, post-compromise, enumeration, instructor-guide, lab-03]
module: M07
---

# M07 Instructor Guide

## Instructor Intent

Deliver M07 as a practical decision-and-evidence module. Students are moving from M06 initial access into the first systematic look at the environment. The instructor must keep the room focused on facts, relationships, limitations, and handoff quality rather than attack execution.

Students normally work individually. They begin with a low-privileged domain credential produced by M06 or provided by the instructor as an approved fallback. A Windows shell may be available from M06; if not, provide a controlled shell demonstration or sanitized fallback output for the host-enumeration segment. Default host examples should use `heisenberg` unless the active instructor pack selects a different workstation.

The guide intentionally preserves placeholders where the source notes used placeholders. Do not populate placeholders in this repository copy. Resolved command packs and exact classroom credentials belong only to the controlled delivery pack for the active LAB-03 build.

## Instructor Preparation

Before delivery, validate the following conditions with backend operators and the rangemaster:

- LAB-03 is running on the assigned isolated classroom network.
- The student source system is bare-metal Kali and has no unintended Internet dependency for the M07 practical.
- The domain controller, DNS service, and selected workstation are reachable.
- The normal low-privileged domain credential from M06 is available, and a fallback credential exists for students who did not complete M06.
- The selected Windows host for shell enumeration is known; use `heisenberg` by default.
- NXC is installed and can enumerate SMB and LDAP against LAB-03 with the approved credential.
- Selected Impacket examples are installed and callable.
- ldapdomaindump is installed, DNS/LDAP reachability is stable, and fallback excerpts are available.
- BloodHound CE is preconfigured on student stations; `bloodhound-start` works without requiring first-time setup during student practical work.
- A separate instructor laptop or clean instance is available to demonstrate first-time BloodHound setup concepts.
- bloodhound-ce-python is installed and produces BloodHound CE-compatible output for the current BloodHound CE version.
- NXC BloodHound collection can be demonstrated by the instructor without requiring student replication.
- SharpHound CE is available for instructor demonstration and optional student try only if timing and controls support it.
- Fallback outputs exist for ldapdomaindump, bloodhound-ce-python collection, BloodHound CE import, NXC BloodHound collection, and SharpHound.
- Evidence and M08 handoff templates are available under `assets/exercise-files/`.

## Required Environment State

| Area | Required state | Instructor validation |
|---|---|---|
| Scope | LAB-03 only, assigned isolated classroom network | Opening safety gate |
| Source | Bare-metal Kali source system | Visual and network confirmation |
| Starting identity | Low-privileged domain credential from M06 or approved fallback | Credential context confirmed without exposing secret |
| Windows host | Instructor-selected workstation; default `heisenberg` | Host reachable and stable |
| Domain services | DC, DNS, SMB, LDAP reachable | Initial connectivity checks |
| NXC | SMB/LDAP enumeration available | Validate core commands before class |
| Impacket | Selected examples available | Validate only demo/reference examples |
| ldapdomaindump | Installed and output path writable | Validate live collection and fallback artifacts |
| BloodHound CE | Preconfigured on student stations | Validate `bloodhound-start`, login, and import path |
| bloodhound-ce-python | Installed and compatible | Validate output archive and import |
| SharpHound CE | Instructor-controlled binary and transfer path | Demo only unless optional expansion is approved in class |

## Safety and Authorization Script

State before practical work begins:

> M07 is still post-compromise activity inside an isolated training domain. The credential or shell you received is not permission to explore broadly. Every target, command family, output path, and stop condition must remain inside the assigned LAB-03 environment. If an address, hostname, credential, graph object, or route does not match the assigned lab, stop and ask.

Before BloodHound and collector activity:

> Collection tools can reveal relationships that belong to later modules. In M07, you may identify and record bounded findings. You may not request tickets, crack tickets, dump credentials, move laterally, exploit an attack path, modify objects, or test privileged access unless the later module explicitly authorizes it.

Before SharpHound demonstration:

> SharpHound is a legitimate collector in authorized assessments, but it is also recognizable security tooling. If endpoint controls block or alert on it, that is a teaching point. Do not bypass controls in M07.

## Delivery Plan

| Segment | Time | Mode | Instructor action | Student action | Evidence |
|---|---:|---|---|---|---|
| Opening and M06 handoff | 10 min | Guided | Confirm starting state, scope, artifact path, and M08 boundary | Record handoff context without secrets | Handoff line in evidence record |
| Enumeration model | 20 min | Concept | Teach enumeration as a repeated cycle; draw host/domain split | Answer checks and map current context | None or quick notes |
| Host enumeration | 35 min | Practical | Demonstrate first commands; monitor shell/fallback path | Run or interpret host enumeration | Current user/host/domain/local context |
| Domain enumeration with NXC/Impacket | 35 min | Practical + demo | Lead NXC core; show selected Impacket comparison | Run NXC core; optionally observe/try Impacket | Domain summary and output refs |
| ldapdomaindump | 20 min | Practical | Show output directory and major file families | Run placeholder workflow or use fallback | LDAP artifact path and one observation |
| BloodHound CE and collectors | 35 min | Demo + practical | Show setup concept, start path, student collector, import, NXC/SharpHound alternatives | Start CE, collect/import data, identify node and relationship | Import confirmation, archive path, finding |
| Evidence and M08 handoff | 15 min | Review | Review evidence records and boundary | Complete evidence and handoff note | Evidence record and M08 question |
| Buffer/compression | 10 min | Flexible | Resolve failures or compress optional material | Use fallback and record limitation | Limitation note |

## Segment 1 — Opening and M06 Handoff

### Instructor actions

1. Confirm students are on the assigned isolated LAB-03 network.
2. Confirm each student has either a low-privileged domain credential from M06 or an approved fallback credential.
3. Confirm whether each student has an active Windows shell. If not, explain the shell fallback path.
4. Establish artifact root:

```bash
mkdir -p ~/labs/play-ground/m07/{host,nxc,impacket,ldap,bloodhound,screenshots,notes}
```

5. Require students to open `assets/exercise-files/m07-evidence-record.md` and `assets/exercise-files/m08-handoff-template.md`.

### Expected student response

Students should be able to state:

- source system;
- domain credential context without secret value;
- selected Windows host, if available;
- current module boundary;
- evidence path; and
- no M08 attack execution during M07.

### Remediation trigger

If a student cannot identify the credential context or target boundary, pause that student and provide the controlled fallback handoff before enumeration begins.

## Segment 2 — Enumeration Model

Teach the model:

```text
New access context → New visibility → New evidence → New questions
```

Emphasize:

- host enumeration proves local context;
- domain enumeration proves directory and service context;
- a low-privileged identity may read many directory objects but cannot automatically change them;
- a graph relationship is not authorization to exploit the relationship; and
- partial failures are valid evidence when properly interpreted.

Ask:

| Question | Expected answer |
|---|---|
| What changes after M06? | Students now have approved credential or shell context, so authenticated enumeration becomes possible. |
| Why repeat enumeration later? | New credentials, group memberships, hosts, and network position can change visibility. |
| What owns attack execution? | M08 and later modules, not M07. |

## Segment 3 — Host / Windows Shell Enumeration

Use live shell when available. If not, demonstrate from the instructor host or provide fallback output. Keep this block read-only.

### Student-run general commands

```cmd
whoami
whoami /all
hostname
echo %USERDOMAIN%
echo %USERNAME%
echo %LOGONSERVER%
echo %COMPUTERNAME%
```

```cmd
systeminfo
ipconfig /all
route print
arp -a
netstat -ano
```

```cmd
net user
net localgroup
net localgroup administrators
net share
net use
```

```cmd
tasklist
tasklist /svc
sc query
sc query state= all
wmic service get name,displayname,state,startmode,startname,pathname
```

```cmd
schtasks /query /fo LIST /v
```

```cmd
dir C:\
dir C:\Users
dir C:\Users\Public
dir C:\ProgramData
```

### PowerShell equivalents when available

```powershell
$env:USERDOMAIN
$env:USERNAME
$env:LOGONSERVER
Get-LocalUser
Get-LocalGroup
Get-LocalGroupMember Administrators
Get-Process
Get-Service
Get-ScheduledTask
Get-NetIPConfiguration
Get-NetTCPConnection
```

### Instructor demonstration only

```cmd
query user
qwinsta
```

Frame sessions/logged-on users as dynamic and potentially sensitive. Students interpret what the output category means; they do not treat it as permission for lateral movement.

### Expected output categories

Students should record:

- current identity;
- host name;
- domain or workgroup relationship;
- logon server or missing logon server;
- local group and administrator membership observations;
- network configuration relevant to LAB-03;
- selected services or scheduled tasks that matter for context; and
- uncertainty or access-denied results.

### Common misconceptions

- `whoami` alone is not enough; `whoami /all` explains token and group context.
- `LOSPOLLOS\user` and `MACHINE\user` are not the same identity.
- A local administrator observation is a question for M08, not authority to move now.
- Running services are context unless the module authorizes exploitation.

## Segment 4 — Domain Enumeration with NXC and Impacket

NXC is the primary student workflow. Impacket is shown as a focused protocol-tool family so students begin to recognize the multi-tool environment they will see later.

### Student-run NXC core

```bash
# Validate credentials / identify SMB hosts
nxc smb <TARGET_IP_OR_CIDR> -d <DOMAIN> -u <DOMAIN_USER> -p '<PASSWORD>'

# Enumerate SMB shares and access
nxc smb <TARGET_IP_OR_CIDR> -d <DOMAIN> -u <DOMAIN_USER> -p '<PASSWORD>' --shares

# Enumerate domain users
nxc smb <DC_IP> -d <DOMAIN> -u <DOMAIN_USER> -p '<PASSWORD>' --users

# Enumerate domain groups
nxc smb <DC_IP> -d <DOMAIN> -u <DOMAIN_USER> -p '<PASSWORD>' --groups

# Enumerate domain computers
nxc smb <DC_IP> -d <DOMAIN> -u <DOMAIN_USER> -p '<PASSWORD>' --computers

# Check domain password policy
nxc smb <DC_IP> -d <DOMAIN> -u <DOMAIN_USER> -p '<PASSWORD>' --pass-pol
```

```bash
# LDAP-based users / groups / computers enumeration
nxc ldap <DC_IP> -d <DOMAIN> -u <DOMAIN_USER> -p '<PASSWORD>' --users
nxc ldap <DC_IP> -d <DOMAIN> -u <DOMAIN_USER> -p '<PASSWORD>' --groups
nxc ldap <DC_IP> -d <DOMAIN> -u <DOMAIN_USER> -p '<PASSWORD>' --computers

# List domain controllers
nxc ldap <DC_IP> -d <DOMAIN> -u <DOMAIN_USER> -p '<PASSWORD>' --dc-list

# Get domain SID
nxc ldap <DC_IP> -d <DOMAIN> -u <DOMAIN_USER> -p '<PASSWORD>' --get-sid
```

### Instructor demo / optional reference

```bash
# BloodHound collection through NXC — instructor demonstration only
nxc ldap <DC_IP> -d <DOMAIN> -u <DOMAIN_USER> -p '<PASSWORD>' --bloodhound -c All --dns-server <DC_IP>

# Optional: identify AD CS / certificate services — awareness only
nxc ldap <DC_IP> -d <DOMAIN> -u <DOMAIN_USER> -p '<PASSWORD>' -M adcs
```

### Selected Impacket orientation

```bash
# Enumerate AD users
impacket-GetADUsers <DOMAIN>/<DOMAIN_USER>:'<PASSWORD>' -dc-ip <DC_IP> -all

# Enumerate AD computers
impacket-GetADComputers <DOMAIN>/<DOMAIN_USER>:'<PASSWORD>' -dc-ip <DC_IP>

# Enumerate SIDs / users / groups through SAMR
impacket-lookupsid <DOMAIN>/<DOMAIN_USER>:'<PASSWORD>'@<DC_IP>

# Enumerate domain shares via SMB
impacket-smbclient <DOMAIN>/<DOMAIN_USER>:'<PASSWORD>'@<TARGET_IP>

# Query RPC information
impacket-rpcdump <DOMAIN>/<DOMAIN_USER>:'<PASSWORD>'@<TARGET_IP>

# Check service principal names, enumeration only
impacket-GetUserSPNs <DOMAIN>/<DOMAIN_USER>:'<PASSWORD>' -dc-ip <DC_IP>
```

For `GetUserSPNs`, explicitly state: list only. Do not request tickets, save ticket material, or crack anything in M07.

### Output interpretation

Require students to answer:

- Which hosts accepted authentication?
- Which shares are visible, and with what access?
- Which users, groups, and computers are visible?
- Which result identifies a DC?
- Which result is a fact and which is a question for later?

## Segment 5 — ldapdomaindump

### Student workflow

Preserve the source placeholder:

```text
<PLACEHOLDER - CODE to RUN ldapdomain dump>
```

Useful options to explain:

```text
--minimal    collect a smaller attribute set, useful for large domains
-r           resolve computer hostnames to IPs; can create more DNS traffic
--no-json    disable JSON output
--no-html    disable HTML output
--no-grep    disable greppable output
```

### Expected output categories

```text
domain_users.html / .json / .grep
domain_groups.html / .json / .grep
domain_computers.html / .json / .grep
domain_policy.html / .json / .grep
domain_trusts.html / .json / .grep
domain_users_by_group.html
domain_computers_by_os.html
```

### Required interpretation

Students must record:

- output directory;
- at least three generated file families;
- one user/group/computer/policy observation;
- any missing file category or collection failure; and
- whether fallback artifacts were used.

### Fallback

If live collection fails, provide `assets/demonstrations/ldapdomaindump-sanitized-excerpts.md`. Students must label the result as fallback and record the live failure condition.

## Segment 6 — BloodHound CE and Collectors

### Instructor first-time setup demonstration

Use a separate laptop, clean instance, or projected terminal to show the setup concept. Student stations should already be configured.

```bash
sudo bloodhound-setup
sudo bloodhound-start
```

Mention that first-time setup may require changing the Neo4j default password and updating the BloodHound API configuration. Do not spend the student practical block troubleshooting first-time setup unless it is the training objective of a local remediation exercise.

### Student BloodHound start

```bash
sudo bloodhound-start
```

If BloodHound reports first-run state, students stop and ask. The instructor either resolves the preconfiguration issue or uses fallback notes.

### Student collector — bloodhound-ce-python

Students run the approved placeholder workflow:

```text
<PLACEHOLDER - BH-CE-PY CODE HERE>
```

Expected output placeholder:

```text
<PLACEHOLDER - BH-CE-PY OUTPUT>
```

Require the output archive or JSON path to be recorded under:

```text
~/labs/play-ground/m07/bloodhound/
```

### Upload and bounded analysis

Students upload the generated ZIP or JSON files through BloodHound CE:

```text
Administration → Data Collection → File Ingest → Upload File(s)
```

Required analysis target:

- import confirmation;
- current user node;
- one group/computer/local-administrator relationship; and
- one M08 candidate question.

Students must not execute the path.

### Instructor demo — NXC BloodHound collector

```text
<PLACEHOLDER - NXC BH COLLECTOR CODE>
```

```text
<PLACEHOLDER - NXC BH OUTPUT>
```

Explain that NXC collection is convenient when the workflow is already using NXC for LDAP/SMB enumeration. Students do not need to duplicate this method because they already collect data with bloodhound-ce-python.

### Instructor demo — SharpHound CE

```text
<PLACEHOLDER - CREATE FOLDER ON KALI, USE IMPACKET-SMBERVER, PREPARE SHARPHOUND BINARY>
```

```text
<PLACEHOLDER - PSEXEC SHELL, MOUNT SHARE, DOWNLOAD BINARY, EXECUTE, MOV ZIP TO SHARE, CLEANUP>
```

```text
<PLACEHOLDER - ON KALI UNZIP, SHOW ..>
```

Frame SharpHound as useful when collection is better from a Windows domain-joined host or jump box. Tie this demo back to M02 file transfer through SMB. If AV/EDR blocks it, stop and discuss detection/control implications. Do not bypass.

## Segment 7 — Evidence and M08 Handoff

Students complete:

- `assets/exercise-files/m07-evidence-record.md`;
- `assets/exercise-files/m08-handoff-template.md`.

Minimum BloodHound finding:

```text
Import confirmation + current user node + one group/computer/local-admin relationship + one M08 candidate question
```

M08 candidate question examples:

- “Does this local administrator relationship support an approved M08 credential-use path?”
- “Does this group membership create a controlled post-compromise attack opportunity for M08?”
- “Does this host relationship require additional verification before M08?”

Reject candidate questions that command students to exploit the path now.

## Mixed-Skill Pacing

| Condition | Compression action | Expansion action |
|---|---|---|
| Slow class | Use fallback ldapdomaindump and skip Impacket execution | N/A |
| BloodHound setup issues | Use instructor instance or fallback import notes | N/A |
| Strong class | Let students run selected Impacket commands | Add optional SharpHound student try |
| Unstable Windows shells | Use fallback host outputs | Add comparison discussion only |
| Time pressure before M08 | Require minimum evidence/handoff and defer extra graph review | N/A |

## Troubleshooting Matrix

| Symptom | Likely cause | Instructor action | Student learning point |
|---|---|---|---|
| DNS lookup fails | Wrong resolver, lab network issue, DC down | Confirm DC reachability and resolver; use `/etc/hosts` only if lab guide permits | Domain enumeration depends on name resolution |
| NXC auth fails | Wrong domain format, credential typo, expired account, quoting issue | Validate credential with instructor pack; do not expose secret in notes | Authentication evidence must be exact |
| LDAP fails but SMB works | LDAP port/service/DNS issue, wrong DC target | Validate LDAP reachability; use fallback if needed | Protocol success is not universal access |
| ldapdomaindump output incomplete | Permissions, DNS, collection option, tool version | Record limitation and inspect available files | Partial data is still evidence |
| BloodHound upload fails | Wrong output format, collector/version mismatch, bad ZIP | Use fallback import notes and verify collector compatibility later | Collector compatibility is version-sensitive |
| BloodHound has few relationships | Limited collection method or missing privileges | Record limitation; do not compensate by running attacks | Collection scope affects analysis |
| SharpHound blocked | Endpoint control or policy | Stop demo; discuss detection; no bypass | Security controls can constrain collection |
| Student starts M08 action | Boundary confusion | Stop activity, preserve evidence, reset if needed | Relationships produce questions, not authority |

## Stop Conditions

Stop immediately on:

- any target, hostname, address, domain, or credential outside assigned LAB-03 scope;
- uncertainty about whether a command belongs to M07 or M08;
- attempted ticket request, ticket cracking, credential dumping, privilege escalation, lateral movement, persistence, or attack-path execution;
- unexpected sensitive data exposure;
- collector or tool activity that materially disrupts the lab;
- endpoint-control detection followed by bypass attempts; or
- student evidence that includes unnecessary passwords, hashes, or secret material.

## Readiness Decision

A student is ready for M08 when they can show:

- approved source and scope;
- M06 handoff context without secret value;
- current user, host, domain, and DC context;
- local context observation;
- NXC domain summary;
- ldapdomaindump artifact reference or documented fallback;
- BloodHound import confirmation;
- current user node;
- one bounded relationship;
- one M08 candidate question; and
- no M08 activity executed inside M07.

## Instructor Closeout

Close with:

> M07 turned access into evidence. M08 will decide which of these questions becomes an approved action. Do not skip that decision gate.
