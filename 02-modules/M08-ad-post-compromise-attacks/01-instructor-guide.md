---
id: M08-INSTRUCTOR
title: M08 Instructor Guide
type: instructor-guide
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-05
tags: [active-directory, post-compromise, instructor, lab-delivery]
module: M08
labs: [LAB-03]
poi_activities: [P1-M08-01, P1-M08-LAB]
---

# M08 Instructor Guide

## Instructor Intent

Deliver M08 as the controlled conversion from M07 enumeration evidence into approved post-compromise attack validation. Students should leave with practical understanding of credential reuse, hash reuse, Kerberoasting, token impersonation, LNK-triggered authentication, GPP `cPassword` awareness, Mimikatz sensitivity, evidence control, and the M09 boundary.

Do not deliver M08 as a tool marathon. Every practical step must answer a decision question:

```text
What material do we have? What can it test? What proves the result? What risk does it create? Where do we stop?
```

## Non-Negotiable Boundaries

- LAB-03 only.
- Instructor demonstrates first; students individually follow in their isolated lab instances.
- Students may use the same controlled credential context produced by M06/M07, or instructor fallback if remediation is needed.
- Do not re-teach M06 initial access or M07 enumeration except as a short handoff.
- No bypass, evasion, stealth, obfuscation, payload mutation, AV bypass, or EDR bypass.
- No public, production, third-party, or unassigned targets.
- Sensitive Mimikatz output remains placeholderized and minimized.
- GPP `cPassword` remains awareness only.
- M09 owns domain-compromise depth.

## Required Environment State

| Requirement | Expected state |
|---|---|
| Lab | LAB-03 assigned isolated network |
| Domain | `lospollos.local` / `LOSPOLLOS` |
| Domain controller | `hermanos-dc` |
| Workstations | `heisenberg`, `capncook` |
| Student source | Assigned Kali attack host on the LAB-03 network |
| Starting credential context | Same controlled M06/M07 output for all students, with fallback available |
| Evidence root | `~/labs/play-ground/m08/` |
| Internet access | Not required during lab execution |
| Endpoint protection | Intentionally weakened where required by the lab; explain that normal Windows endpoint protection may detect Mimikatz-like tooling |
| Reset | Snapshots and manual cleanup ready before token, LNK, and Mimikatz sections |

Create or verify artifact folders with students:

```bash
mkdir -p ~/labs/play-ground/m08/{pass-attacks,hashes,kerberoast,tokens,lnk,mimikatz,screenshots,notes}
```

## Required Fallback Materials

Prepare fallback material before class:

- M06/M07 fallback credential context.
- Pass-the-password and pass-the-hash example outputs.
- secretsdump/NXC output-category examples with sensitive values minimized.
- Lab-generated hash file for NTLM cracking.
- Kerberoast hash file and expected cracked/fallback result.
- Token impersonation expected-output screenshots or text snippets.
- LNK trigger/capture expected-output screenshot or text snippet.
- Mimikatz output summary with placeholder values.
- Handoff/reset checklist for `ehrmantraut` Backup Operators and Remote Management Users membership, LNK artifacts, listeners, transferred tools, and snapshots.

## Time-Boxed Delivery Flow

| Segment                                       |   Time | Method                        | Instructor action                                                                             | Student activity                                           | Evidence                                                                        |
| --------------------------------------------- | -----: | ----------------------------- | --------------------------------------------------------------------------------------------- | ---------------------------------------------------------- | ------------------------------------------------------------------------------- |
| Opening boundary and M07 handoff              | 15 min | Discussion/check              | Confirm source, targets, credential context, evidence root, stop conditions, and M09 boundary | State context and prepare folders                          | Starting-context note                                                           |
| Pass attacks                                  | 50 min | Demo then individual practice | Demonstrate NXC password validation, hash use, Impacket role, and `Pwn3d!` interpretation     | Execute pass-the-password and pass-the-hash workflows      | NXC/Impacket result entries                                                     |
| Windows credential storage and hash workflows | 45 min | Concept/demo/practice         | Explain SAM/LSA/LSASS; demonstrate approved dump and cracking sequence                        | Follow approved dump/crack workflow and fallback if needed | Hash artifact and interpretation                                                |
| Pass-attack mitigations                       | 10 min | Discussion                    | Tie observed risk to local-admin reuse, password strength, least privilege, PAM               | Record one mitigation note                                 | Mitigation note                                                                 |
| Kerberoasting                                 | 45 min | Demo then individual practice | Demonstrate SPN/ticket/crack sequence and service-account privilege impact                    | Execute Kerberoasting and cracking/fallback                | Kerberoast result                                                               |
| Token impersonation                           | 45 min | Demo then individual practice | Prepare token condition, lead Metasploit/Incognito flow, supervise proof and reset            | Follow workflow and validate identity                      | Token Backup Operators and Remote Management Users proof and handoff/reset note |
| LNK file attacks                              | 35 min | Demo then individual practice | Explain controlled trigger, listener timing, and capture interpretation                       | Place/trigger approved artifact and capture result         | LNK observation                                                                 |
| GPP `cPassword`                               | 10 min | Concept                       | Explain historical exposure and why it is reference-only here                                 | Answer check question                                      | Oral check                                                                      |
| Mimikatz                                      | 30 min | Demo then individual practice | Explain intentionally weakened lab, detection expectation, placeholder workflow, no evasion   | Follow placeholder-governed workflow                       | Placeholder output summary                                                      |
| Strategy and M09 handoff                      | 25 min | Review                        | Drive method-selection discussion and review evidence                                         | Complete M09 handoff note                                  | Handoff note                                                                    |
| Buffer/remediation/reset                      | 15 min | Flexible                      | Apply fallback, record remediation, validate cleanup                                          | Finish evidence and cleanup                                | Completion check                                                                |

## Segment 1 — Opening Boundary and M07 Handoff

Confirm each student is on the assigned LAB-03 network, has the approved M06/M07 credential context or fallback, understands that M08 begins after enumeration and stops before M09 domain-compromise depth, and has created the M08 evidence folders. Ask students to state source system, current domain/user context without reading a secret aloud, target range, evidence root, and one M07 finding that suggests an M08 technique.

Pause students who cannot identify source, target, credential context, or technique boundary. Provide fallback context and record remediation.

## Segment 2 — Pass Attacks

### Teaching points

- Pass-the-password tests where a known plaintext credential authenticates and what authorization it receives.
- Pass-the-hash tests whether NTLM hash material can authenticate without knowing the plaintext password.
- The NXC `Pwn3d!` indicator means the tool observed administrative-level access for that protocol/host context. It does not mean the domain is compromised.
- Password reuse, hash reuse, and local administrator reuse are related but not identical.
- A successful login with no administrative access is still valuable evidence.

### Student-facing workflow placeholders

```text
<PLACEHOLDER - CODE TO EXECUTE NXC SMB WITH CREDS AND USER ON WHOLE SUBNET>
```

```text
<PLACEHOLDER - USE IMPACKET-SECRETDUMP DUMP SECRETS VIA W.WHITE ON HEISENBERG>
```

```text
<PLACEHOLDER - CODE TO EXECUTE NXC SMB PASS-THE-HASH AND USER>
```

```text
<PLACEHOLDER - CODE TO RUN NXC WITH LOCAL AUTH ON ADMINISTRATOR (LOCAL) USING HIS HASH AND --LOCAL-AUTH OPTION>
```

```text
<PLACEHOLDER - nxcdb demo>
```

### Expected observations

| Observation | Interpretation |
|---|---|
| Authentication success only | Credential is valid for that service or host, but privilege remains limited. |
| `Pwn3d!` | Administrative access indicator in the observed NXC context. Verify identity and target. |
| Failure on one host, success on another | Credential or local-admin relationship is host-specific. |
| Domain credential works differently from local credential | Account context affects authentication path and authorization. |

## Segment 3 — Windows Credential Storage and Process Context

Use the final heading **Windows credential storage and process context**.

```text
SAM   = local account store
LSA   = security decision and policy authority
LSASS = process where LSA runs and active logon-session state may exist
```

Students do not need Windows-internals depth. They need to know why a local hash, an LSA secret, and live LSASS memory represent different evidence categories.

### Instructor demonstration placeholders

```text
<PLACEHOLDER - IMPACKET SECRETSDUMP ON HEISENBERG WITH USERNAME+PASSWORD>
```

```text
<PLACEHOLDER - IMPACKET SECRETSDUMP ON HEISENBERG WITH USERNAME+HASH>
```

```text
<PLACEHOLDER - NXC SAM LSA -M LSASSY>
```

Students follow the approved sequence, record output category and evidence path, and avoid unnecessary credential exposure in notes.

### Hash cracking

```bash
echo '<NT HASH PART>' > ntlm.txt
```

```text
<PLACEHOLDER - HASHCAT MODE 1000 FOR NTLMv1>
```

> Instructor note: the notes use the phrase `NTLMv1`; verify whether the lab artifact is an NT hash, NetNTLMv1, or other material during technical rehearsal. Preserve the placeholder in course content unless the lab workstream changes it.

## Segment 4 — Pass-Attack Mitigations

Keep concise: avoid reusing local administrator passwords, disable or restrict Guest and built-in Administrator where appropriate, reduce local administrator membership, use long unique passwords, use privileged access management and rotation, and reduce privileged interactive logons.

## Segment 5 — Kerberoasting

### Teaching points

- A Service Principal Name maps a service instance to the account running that service.
- An authenticated domain user can request a service ticket for an SPN-backed account.
- The service-ticket material can be attacked offline when the service account password is weak enough.
- The lab intentionally demonstrates why a service account should not be privileged as Domain Admin.
- M08 can validate the impact but does not teach broader domain-compromise follow-through.

### Student workflow placeholders

```text
<PLACEHOLDER - CODE TO USE `impacket-GetUserSPNs`>
```

```text
<PLACEHOLDER - CRACK CAPTURED HASH FOR SERVICE ACCOUNT use -m 13100>
```

```text
<PLACEHOLDER - THIS USER IS DOMAIN ADMIN - SHOWCASE IT AND EXPLAIN WHY NEVER ALLOW A SERVICE ACCOUNT TO BE DOMAIN ADMIN - ideally no admin at all>
```

## Segment 6 — Token Impersonation

### Teaching points

Tokens represent logged-on security context. Token availability depends on session state and host context. A token is not the same thing as a password or reusable hash. The lab creates a controlled condition so students can see the concept.

Prepare the controlled domain-admin logon condition on `heisenberg` as specified by the cohort procedure. Explain that students may follow in isolated labs. The proof account is `ehrmantraut`; student-facing notes use `<PASSWORD>`, while instructor controls the exact value `Password1@` where required. The bounded proof is to create or validate `ehrmantraut` and place the account in Backup Operators and Remote Management Users local groups, not Domain Admins, so M09 can consume the tracked backup-privileged account state.

```text
<PLACEHOLDER - EXACT METASPLOIT FLOW>
```

```text
<PLACEHOLDER - EXACT METASPLOIT FLOW - LOAD INCOGNITO AND DEMONSTRATE>
```

```text
<PLACEHOLDER - CODE TO LIST TOKENS>
```

```text
<PLACEHOLDER - CODE TO IMPERSONATE DOMAIN ADMIN>
```

```text
<PLACEHOLDER - CODE TO USE SHELL, NET USER AND ADD NEW USER AND ADD HIM TO BACKUP OPERATORS and REMOTE MANAGEMENT USERS LOCALGROUP>
```

```text
<PLACEHOLDER - CODE TO VALIDATE ehrmantraut BACKUP OPERATORS And REMOTE MANAGEMENT MEMBERSHIP>
```

After this segment, confirm that the proof user, Backup Operators and Remote Management Users membership are recorded as the intended M09 handoff state. If M09 will not follow in the same lab run, remove the membership/account or restore the snapshot as directed. Record the handoff or reset decision.

## Segment 7 — LNK File Attacks

LNK attacks rely on a file artifact plus a triggered interaction. In M08, the trigger is controlled by the lab participant and explained by the instructor. This is not social engineering against real users.

```text
<PLACEHOLDER - CODE TO GENERATE LNK FILE>
```

```text
<PLACEHOLDER - TO TRANSFER LNK TO DESIGNATED LOCATION>
```

```text
<PLACEHOLDER - CODE TO RUN RESPONDER>
```

NXC Slinky expansion/reference:

```text
<PLACEHOLDER - NXC COMMAND USING SLINKY>
```

Record share/location used, listener start time, controlled trigger time, capture or controlled absence, and cleanup/reset confirmation.

## Segment 8 — GPP `cPassword` Awareness

Deliver as awareness only. Explain that Group Policy Preferences historically allowed embedded credential material in XML files, that `cPassword` material could remain in SYSVOL after patching if old files were not cleaned up, and that M08 does not include live decryption or staged artifacts.

## Segment 9 — Credential Dumping with Mimikatz

Mimikatz is a module-based Windows credential and identity-abuse toolkit. The lab is intentionally weakened so students can observe the tool safely. Normal Windows endpoint protection may detect Mimikatz-like behavior. Evasion, obfuscation, bypass, and stealth are excluded.

```text
<PLACEHOLDER CODE TO DOWNLOAD, TRANSFER AND USE MIMIKATZ>
```

Use placeholder output summaries. Do not require students to paste broad sensitive output. They should record host, user context, tool category, observed credential-material category, whether the result came from saved credential or live session context, no-evasion statement, and evidence path.

## Segment 10 — Post-Compromise Attack Strategy

Teach the strategy as:

```text
Validated account or material → quick wins → method-specific proof → evidence → stop or handoff
```

Quick wins include Kerberoasting, secretsdump where authorized, pass-the-password/pass-the-hash, and credential-manager or saved-credential observations from earlier enumeration. If no quick wins exist, return to enumeration and preserve the question for M09/M10 rather than forcing impact.

## Mixed-Skill Pacing

All major techniques remain included. If schedule pressure occurs, compress defensive discussion, convert NXC Slinky to verbal reference, use fallback files for cracking failures, use instructor-provided expected output for isolated tool failures, and preserve evidence/reset over extra comparison content.

## Common Misconceptions

| Misconception | Correction |
|---|---|
| `Pwn3d!` means the whole domain is owned. | It indicates administrative access in the observed tool/protocol/host context. |
| A hash is only useful after cracking. | For NTLM contexts, an NT hash can be password-equivalent material for pass-the-hash. |
| Kerberoasting requires Domain Admin. | A normal authenticated domain user can request tickets for SPN-backed accounts. |
| A token is a reusable password. | A token is session/security context on a host; availability depends on logon/session state. |
| LNK attacks work automatically. | A controlled trigger or interaction is required. |
| Mimikatz training means bypass training. | M08 demonstrates controlled lab use only; bypass/evasion is excluded. |

## Completion Decision

A student is complete when required workflows are completed or supported fallback is recorded, evidence path is organized, sensitive material is handled according to course policy, the student can explain each result at method-family level, reset or cleanup status is known, and the M09 handoff note is complete.

Use [[02-modules/M08-ad-post-compromise-attacks/04-instructor-checks|M08 Instructor Checks]] for immediate-feedback questions and practical observation.
