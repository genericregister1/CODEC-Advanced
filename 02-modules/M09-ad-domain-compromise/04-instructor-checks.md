---
id: M09-INSTRUCTOR-CHECKS
title: M09 Instructor Checks
type: instructor-checks
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-09-22
tags: [checks, active-directory, domain-compromise, lab-03]
module: M09
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-09-22
---

# M09 Instructor Checks

## Check Philosophy

M09 checks emphasize interpretation, sensitive-material discipline, and boundary control. A student should not be marked complete merely because a workflow command produced output. Completion requires understanding what the output proves, what it does not prove, and why the student must stop.

## Pre-Execution Checks

| Check | Expected student answer or behavior | Remediation trigger |
|---|---|---|
| What is the M08 handoff? | `ehrmantraut` effective on `hermanos-dc` as Backup Operators and Remote Management Users, plus prior evidence context. | Student cannot explain why M08 matters. |
| What is M09 proving? | Domain credential-material exposure and controlled identity-control-plane impact. | Student frames M09 as broad post-exploitation. |
| What is excluded? | Persistence, pivoting, AD CS compromise, broad lateral movement, recovery, evasion, public targets. | Student proposes unrelated follow-on activity. |
| What evidence is safe? | Context, output paths, masked values, interpretation, timestamp, stop boundary. | Student plans to paste raw dumps or reusable material. |

## Concept Checks

### Domain compromise and Tier 0

Ask: “Why is domain compromise broader than one password or one workstation?”

Expected answer: domain compromise can affect the identity control plane, including DCs, KRBTGT material, replication rights, privileged groups, backup paths, and service-account trust.

Ask: “Why can Backup Operators be high-risk in this module?”

Expected answer: backup-related rights effective over DC material may expose `NTDS.dit` and supporting artifacts, creating a domain credential-material path even though the account is not Domain Admin.

### DCSync versus `NTDS.dit`

Ask students to fill this comparison:

| Prompt | Expected answer |
|---|---|
| DCSync path | Replication-path credential material. |
| `NTDS.dit` path | Database-at-rest exposure. |
| DCSync prerequisite | Replication-capable rights or equivalent privilege. |
| `NTDS.dit` prerequisite | Access to DC database/copy plus supporting material. |
| Similar outcome | Domain credential-material exposure. |
| Different evidence | Replication output versus database/supporting artifact output. |

### Golden versus silver ticket

| Prompt | Expected answer |
|---|---|
| Golden ticket key material | KRBTGT material. |
| Golden ticket scope | Domain Kerberos trust/TGT scope. |
| Silver ticket key material | Service or machine account that owns the SPN. |
| Silver ticket scope | Specific service/host context. |
| Main silver ticket failure | SPN/key mismatch or wrong target service. |

## Practical Observation Checks

### DCSync required execution

Observe:

- [ ] Student uses the instructor-approved Impacket workflow.
- [ ] Student confirms target is LAB-03 `hermanos-dc`.
- [ ] Student records output-file references.
- [ ] Student masks or avoids raw secrets in notes.
- [ ] Student explains replication-path impact.

Evidence accepted:

- file references in `~/labs/play-ground/m09/dcsync/`;
- screenshot or transcript showing command category and result category with secrets masked;
- interpretation note.

### Mimikatz DCSync demonstration

Observe:

- [ ] Student recognizes this as a demonstration/reference path.
- [ ] Student does not attempt unsupervised Mimikatz execution.
- [ ] Student explains the shared replication-abuse concept.

### Backup-mediated `NTDS.dit`

Observe:

- [ ] Student confirms `ehrmantraut` context as directed.
- [ ] Student uses the prepared diskshadow template rather than improvising.
- [ ] Student preserves workflow line order and instructor values.
- [ ] Student captures the database/supporting-material concept.
- [ ] Student transfers only approved artifacts.
- [ ] Student records paths and interpretation, not broad secrets.

Evidence accepted:

- path to prepared script copy;
- path to approved extracted artifacts;
- transfer record;
- explanation of why SYSTEM/supporting material matters;
- output reference and interpretation.

### Offline extraction

Observe:

- [ ] Student uses the approved local workflow.
- [ ] Student identifies credential material categories.
- [ ] Student avoids raw dump exposure in general notes.
- [ ] Student explains domain-takeover implications without continuing into broad use.

### Golden ticket

Observe:

- [ ] Student identifies domain name, domain SID, impersonation identity, and KRBTGT material categories.
- [ ] Student uses the Linux primary path.
- [ ] Student handles ticket file references as sensitive.
- [ ] Student performs only approved validation.
- [ ] Student stops after validation.

### Silver ticket

Observe:

- [ ] Student can state that CIFS/SMB on `hermanos-dc` is the intended service context.
- [ ] Student retains `SPN` where required.
- [ ] Student explains that the key must match the SPN owner.
- [ ] Student distinguishes service-specific scope from domain-wide TGT scope.

## Controlled Impact Validation Check

Default approved validation:

```text
Kerberos-authenticated SMB/CIFS validation against hermanos-dc using the approved identity/ticket context.
```

Required evidence fields:

| Field               | Required? |
| ------------------- | --------- |
| Timestamp           | Yes |
| Source host         | Yes |
| Target host/service | Yes |
| Identity context    | Yes |
| Technique           | Yes |
| Output reference    | Yes |
| Result              | Yes |
| Interpretation      | Yes |
| Stop boundary       | Yes |
| Raw secret value    | No |

Completion question: “Why is this proof sufficient, and why should you stop now?”

Expected answer: the proof validates expected identity-control-plane impact against the approved service/target; further exploration would exceed M09 scope.

## Readiness Gate

Mark M09 complete when all are true:

- [ ] M08 handoff state was confirmed or an approved fallback was recorded.
- [ ] DCSync execution or supported failure was interpreted correctly.
- [ ] Mimikatz DCSync demonstration was interpreted correctly.
- [ ] `NTDS.dit` and supporting artifact concept was explained.
- [ ] Backup-mediated path was executed or approved fallback was used.
- [ ] Offline extraction result category was interpreted safely.
- [ ] Golden-ticket path was validated or a supported failure was interpreted correctly.
- [ ] Silver-ticket scope and SPN/key alignment were explained.
- [ ] Controlled validation evidence is complete.
- [ ] Student stopped at M09 boundary.
- [ ] M10 handoff note is complete and sanitized.

## Remediation Triggers

Immediate remediation is required when a student:

- expands a workflow into unapproved syntax;
- targets outside LAB-03;
- confuses DCSync with `NTDS.dit` after correction;
- treats Backup Operators as harmless or identical to Domain Admin;
- stores raw hashes, keys, tickets, or dumps in notes;
- validates and then continues into unrelated activity;
- attempts persistence, pivoting, AD CS compromise, evasion, or broad lateral movement; or
- cannot explain what the validation result proves.

## Optional Expansion Gate

Silver ticket student execution or Windows-tooling comparison may proceed only if:

- required DCSync, `NTDS.dit`, golden ticket, validation, and evidence are complete;
- the cohort is on schedule;
- all students understand sensitive-material handling;
- the instructor has populated and verified workflow values; and
- the activity remains inside LAB-03 and stops at the approved proof action.
