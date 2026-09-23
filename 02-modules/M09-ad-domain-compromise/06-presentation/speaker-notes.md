---
id: PRES-M09-NOTES
title: M09 Presentation Speaker Notes
type: presentation-notes
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-09-22
tags: [presentation, speaker-notes, active-directory, domain-compromise]
module: M09
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-09-22
---

# M09 Speaker Notes

## title

**Timing:** 1 minute.

Frame M09 as the point where post-compromise credential use becomes domain-compromise reasoning. Emphasize that students are still operating only inside authorized LAB-03.

Transition: “The first thing we need is the state M08 handed us.”

## handoff

**Timing:** 4 minutes.

Confirm `ehrmantraut` as the M08 handoff account and state that it must be effective on `hermanos-dc` as Backup Operators and Remote Management Users. Rebuild the evidence chain from M06/M07/M08 only enough to orient the class.

Ask: “What changes between a post-compromise attack result and domain-compromise proof?”

Expected answer: domain-compromise proof affects the domain identity control plane and requires stricter evidence handling.

## domain-compromise-model

**Timing:** 6 minutes.

Walk the graph from credential material to validation and handoff. Stress the two main credential-material paths: DCSync and `NTDS.dit`. Then explain why Backup Operators belongs under the `NTDS.dit` path rather than as a separate peer category.

Transition: “Before we run anything, we need to define why these assets are Tier 0.”

## tier-zero

**Timing:** 6 minutes.

Explain Tier 0 as control-plane risk. Avoid a blue-team architecture lecture. Tie the model to specific M09 items: DCs, KRBTGT, replication rights, Backup Operators, and service keys.

Ask: “Which of these can affect more than one user or more than one workstation?”

Expected answer: all can, because they influence authentication, authorization, backup, replication, or service trust.

## dcsync

**Timing:** 8 minutes.

Introduce DCSync as replication-path credential material. Do not display working syntax. Move from the slide into the student-notes block:

```text
impacket-secretsdump -outputfile ~/M09/lospollos_hashes -just-dc LOSPOLLOS/superlab_svc:"MYpassword123#"@10.10.10.1
```

Require students to record output-file references rather than raw secrets.

## ntds

**Timing:** 7 minutes.

Draw the distinction between replication-path and database-at-rest exposure. Use the phrase “database plus supporting material” repeatedly. Do not teach database internals.

Ask: “Why might copying only `NTDS.dit` not be enough?”

Expected answer: matching supporting material is needed to process protected credential data reliably.

## backup-operators

**Timing:** 8 minutes.

Connect directly to `ehrmantraut`. Explain that Backup Operators is not Domain Admin, but backup-related access effective on the DC can expose domain-critical material.

Move students to the prepared diskshadow template and the workflow. Correct students who attempt to improvise alternate methods.

## domain-hashes

**Timing:** 6 minutes.

Explain output interpretation. The finding is the exposure path and domain-level implication, not the visual impact of many hashes. Reinforce masking and file-reference evidence.

Ask: “What is safer to put in the report: a complete hash value, or an output path plus masked sample and interpretation?”

Expected answer: output path plus masked sample and interpretation.

## golden-ticket

**Timing:** 8 minutes.

Teach golden ticket as forged TGT using KRBTGT material. Clarify that this is not pass-the-hash and not password reuse. Keep validation bounded.

Mention time synchronization and AES preference only as practical failure indicators, not as a deep Kerberos lecture.

## silver-ticket

**Timing:** 8 minutes.

Teach silver ticket as a narrower service-ticket proof. Use CIFS/SMB on `hermanos-dc` as the service context. Focus on key/SPN ownership alignment.

Optional expansion only if required core is complete and the cohort is on schedule.

## validation-handoff

**Timing:** 6 minutes.

State the approved default proof: Kerberos-authenticated SMB/CIFS validation against `hermanos-dc`. Make students write the sufficiency statement before moving to M10.

Closing line: “M09 proves and explains domain compromise. M10 continues with additional AD attack paths; M11 owns controlled pivoting, persistence awareness, cleanup, and final-state control.”
