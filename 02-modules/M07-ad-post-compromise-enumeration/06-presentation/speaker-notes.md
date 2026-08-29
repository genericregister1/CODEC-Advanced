---
id: PRES-M07-NOTES
title: M07 Presentation Speaker Notes
type: presentation-notes
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-29
tags: [presentation, active-directory, post-compromise, enumeration, speaker-notes]
module: M07
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-29
---

# M07 Speaker Notes

## title

**Timing:** 1 minute.

Frame M07 as the first systematic look after M06. Emphasize that the purpose is not to “go faster” after foothold. The purpose is to establish facts and preserve evidence before M08 decisions.

Transition: “M06 created a possible access context. M07 validates what that context can actually see.”

## boundary

**Timing:** 4 minutes.

Use the diagram to separate the modules:

- M06 validates a foothold or credential outcome.
- M07 enumerates and records facts.
- M08 decides which approved post-compromise action to test.

Ask: “What is the minimum action you take when BloodHound shows an interesting path?”

Expected answer: record the relationship and produce an M08 candidate question, not execute the path.

## enumeration-cycle

**Timing:** 5 minutes.

Teach enumeration as repeated context validation. New credentials, hosts, groups, sessions, or routes can change visibility. Correct the misconception that one BloodHound import or one NXC pass is “the truth forever.”

Transition to host enumeration: “Before the domain, confirm the current local context.”

## host-vs-domain

**Timing:** 5 minutes.

Use the diagram to distinguish local Windows context from domain context. Emphasize that a local administrator relationship is a fact to record, not an action to use in M07.

Ask students to give one example of a host fact and one example of a domain fact.

## identity-context

**Timing:** 5 minutes.

Use the table to reinforce local-versus-domain identity. Explain why `whoami`, `whoami /all`, `%USERDOMAIN%`, and NXC authentication outputs answer different questions.

Correct: students often treat any credential that works somewhere as universally valid everywhere.

## host-checklist

**Timing:** 8 minutes before practical.

Walk through the host enumeration checklist. Then move to live shell or fallback output. Keep the activity shallow and read-only. Instructor demonstrates session/logged-on-user commands; students interpret output category rather than acting on it.

Evidence requirement: current identity, host, domain/logon context, one local group or privilege observation, and one relevant host-context note.

## domain-methods

**Timing:** 7 minutes.

Classify tools before execution. NXC is core. Impacket is selected demonstration/reference. ldapdomaindump produces static LDAP artifacts. BloodHound performs graph relationship analysis after data collection. SharpHound is a Windows-side collector demonstration or optional expansion.

Warn students not to turn optional/reference tools into unsupervised activity.

## ldapdomaindump-map

**Timing:** 5 minutes before practical.

Explain that ldapdomaindump is excellent for readable static artifacts. Students must record the output directory and identify major file families.

If DNS or LDAP is unstable, use fallback excerpts and require students to record the live failure reason.

## bloodhound-model

**Timing:** 6 minutes.

Separate collection from analysis. Students collect using bloodhound-ce-python, upload into BloodHound CE, then perform bounded analysis.

Demonstrate first-time setup separately from the student practical path. Student stations should use preconfigured `bloodhound-start`. If the first-run setup appears on a student station, treat it as a preconfiguration issue.

## collector-selection

**Timing:** 6 minutes.

Use the diagram to explain collector choice:

- bloodhound-ce-python: required student Linux-side CE collector.
- NXC: convenient instructor demo if already using NXC.
- SharpHound: official Windows-side collector; useful from domain-joined Windows or jump host; may be detected.

Tie SharpHound staging back to M02 file-transfer skills and keep placeholders intact.

## bloodhound-output

**Timing:** 5 minutes.

Review file families and relationship categories. Emphasize that output varies by collector, version, and collection scope. Limited collection can miss relationship data.

Ask: “If a relationship is missing, what is one non-attack explanation?”

Expected responses: limited collection method, wrong collector, import failure, DNS/LDAP issue, permissions, or version mismatch.

## evidence-handoff

**Timing:** 8 minutes.

Have students open the evidence record and M08 handoff template. Require minimum entries before moving into M08.

Reject handoff notes that say “exploit this” or include secret credential values. Accept bounded questions such as: “Does this local administrator relationship support an approved M08 credential-use path?”

## readiness

**Timing:** 5 minutes.

Use this as the verbal exit check. Require each student or table group to state one current fact, one artifact path, one relationship, and one M08 candidate question.

Close: “M07 turned access into evidence. M08 will decide which evidence becomes action.”
