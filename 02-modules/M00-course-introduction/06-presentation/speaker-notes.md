---
id: PRES-M00-NOTES
title: M00 Presentation Speaker Notes
type: presentation-notes
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-24
tags: [m00, presentation, speaker-notes]
module: M00
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-24
---

# M00 Speaker Notes

Use short speaking units for consecutive interpretation. The deck frames the day; complete commands, expected outputs, checks, and fallback actions are in [[../01-instructor-guide|M00 Instructor Guide]].

## title

**Timing:** 2 minutes.

Welcome students. Connect partner resilience, discipline, and readiness. State that M00 is a full technical-baseline day, not a short orientation.

Ask what makes technical capability professionally usable. Expected: authorization, purpose, evidence, safety, coordination.

## opening-message

**Timing:** 2 minutes.

Explain the opening sequence: resilience and professional contribution, discipline before capability, then the readiness challenge.

Do not over-brand later technical sections.

## objectives

**Timing:** 2 minutes.

Summarize the eight module objectives. Explain formative observation and reference use.

Ask students which objectives they expect to use on Day 2.

## course-flow

**Timing:** 2 minutes.

Explain M00–M11 foundation, M12 individual final practical, and Phase 2 team scenario.

Transition: Phase 1 and Phase 2 require different forms of performance.

## phase-one

**Timing:** 2 minutes.

Describe instruction, demonstration, guided practice, referenced performance, and individual integration.

Emphasize M12 is not a surprise; it integrates Phase 1.

## phase-two

**Timing:** 2 minutes.

Describe syndicates, shared range, adaptation, coordination, shifts, evidence, and reporting.

Clarify team activity does not remove individual accountability.

## expectations

**Timing:** 2 minutes.

State attendance and participation requirements and qualitative completion model.

Avoid presenting M00 as pass/fail.

## environment-model

**Timing:** 3 minutes.

Use the generic diagram. Insert cohort-specific services only from the completed brief.

Ask which component is normally the source system. Expected: bare-metal Kali.

## environment-questions

**Timing:** 2 minutes.

Read the questions as a reusable access checklist.

Transition to authorization.

## authorization-model

**Timing:** 3 minutes.

Explain source/target/path as separate controls. Use wrong-interface scenario.

Expected response: stop; preserve route output; notify cadre.

## stop-work

**Timing:** 3 minutes.

Teach the exact stop-work sequence and informal notification methods.

Emphasize uncertainty is enough.

## unexpected-data

**Timing:** 2 minutes.

Use unexpected PII/credential example. Do not invite students to inspect further.

Expected: stop, do not copy, preserve context, notify.

## prohibited-changes

**Timing:** 2 minutes.

State restrictions plainly. Explain root capability is not authorization.

Ask why full-upgrade is excluded during class.

## operating-model

**Timing:** 2 minutes.

Present the recurring M00 operating model.

Use it as transition into Linux.

## linux-model

**Timing:** 2 minutes.

Run identity/location commands live. Explain actual output.

Do not require identical shell or group output.

## linux-paths

**Timing:** 2 minutes.

Compare absolute/relative paths and key filesystem locations.

Ask students to predict cd results.

## linux-files

**Timing:** 3 minutes.

Demonstrate create, copy, move, and inspect.

Require prediction before execution.

## linux-removal

**Timing:** 2 minutes.

Demonstrate pwd and find before recursive removal.

Do not show destructive wildcards.

## linux-permissions

**Timing:** 3 minutes.

Explain owner/group/others and octal values.

Ask for 750 interpretation.

## linux-processes

**Timing:** 3 minutes.

Demonstrate a sleep job and service inspection.

Students do not change service state.

## linux-packages

**Timing:** 3 minutes.

Explain apt update versus upgrade and install cowsay.

Stop on repository error; do not modify sources.

## linux-pipeline

**Timing:** 3 minutes.

Walk through each stage and tee output.

Ask a student to explain the data transformation.

## linux-troubleshooting

**Timing:** 2 minutes.

Reinforce one-variable-at-a-time troubleshooting and escalation boundary.

Transition to networking.

## network-addressing

**Timing:** 3 minutes.

Explain address, prefix, network, broadcast. Use ipcalc.

No manual binary requirement.

## network-state

**Timing:** 3 minutes.

Run concise interface/address/route/neighbor/socket commands.

Roles come from state and brief, not name.

## route-selection

**Timing:** 3 minutes.

Demonstrate local and remote route get.

Wrong path is a stop condition.

## connectivity-ladder

**Timing:** 3 minutes.

Explain each ladder stage and last-confirmed-state reasoning.

Ask where DNS fits.

## tcp-udp

**Timing:** 2 minutes.

Explain TCP/UDP, clients, listeners, ports, and service distinction.

Avoid detailed TCP state machine.

## core-ports

**Timing:** 2 minutes.

Review core ports as recognition, not proof.

Actual observed service matters more than convention.

## layered-results

**Timing:** 3 minutes.

Use examples to prevent unsupported conclusions.

Ask what a TCP connect proves.

## dns

**Timing:** 3 minutes.

Demonstrate approved hostname resolution and direct-IP comparison.

Use alternatives if resolvectl absent.

## virtualbox-modes

**Timing:** 4 minutes.

Explain all four modes and why Host-only protects vulnerable local targets.

Unexpected Bridged/NAT target requires stop-work.

## workstation-readiness

**Timing:** 3 minutes.

Review readiness checklist and 20% storage threshold.

The cohort manifest owns versions.

## vm-boundary

**Timing:** 2 minutes.

Explain allowed inspection and prohibited repair/reconfiguration.

Missing VM goes to backend/range personnel.

## cyber-kill-chain

**Timing:** 2 minutes.

Attribute Lockheed Martin and state model limitations.

Transition through seven phases.

## kill-chain-phases

**Timing:** 6 minutes.

Give concise attacker intent, example, and defensive opportunity for each phase.

Use Installation refined wording and C2 canonical term.

## kill-chain-course-map

**Timing:** 3 minutes.

Explain non-exclusive mapping and recurring reconnaissance.

Ask whether M04 maps only to exploitation. Expected: no.

## defensive-disruption

**Timing:** 2 minutes.

Emphasize defenders can act at every phase.

Mention MITRE ATT&CK only as complementary.

## obsidian

**Timing:** 3 minutes.

Demonstrate student vault and essential Markdown.

No community-plugin dependency.

## screenshots

**Timing:** 3 minutes.

Demonstrate xfce4-screenshooter -r and validated Print Screen binding.

No external upload; regional PNG default.

## evidence-filename

**Timing:** 2 minutes.

Explain date/time format and portable hyphen in time.

Use actual values in live example.

## evidence-traceability

**Timing:** 3 minutes.

Walk from objective/context through final state.

Raw output stays unchanged.

## observation-interpretation

**Timing:** 3 minutes.

Use one route example to separate observation, hypothesis, interpretation, result, limitation.

Prevent output-only notes and unsupported conclusions.

## readiness-threshold

**Timing:** 2 minutes.

Explain independent safety requirements and supported technical baseline.

Infrastructure failure is not a student deficiency.

## day-two-handoff

**Timing:** 2 minutes.

Connect readiness to M01, M02, M03.

Identify any blockers and owners.

## summary

**Timing:** 2 minutes.

Ask students to reconstruct the operating baseline.

Do not duplicate POI daily closeout.
