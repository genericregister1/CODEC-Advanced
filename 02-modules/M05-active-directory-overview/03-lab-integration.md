---
id: M05-LABS
title: M05 Lab Integration
type: lab-integration
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-28
tags: [active-directory, lab-boundary, downstream-integration]
module: M05
labs: []
module_objectives: [M05-LO-01, M05-LO-02, M05-LO-03, M05-LO-04]
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-28
---

# M05 Lab Integration

## Authoritative Relationship

M05 has **no dedicated laboratory, live demonstration, student command sequence, or submitted evidence requirement**.

The authoritative POI classifies `P1-M05-01` as a 45-minute classroom foundation block. Diagrams, comparisons, and worked conceptual examples are the only required instructional mechanisms.

| Relationship | Status | Purpose |
|---|---|---|
| Dedicated M05 lab | None | M05 is theory-only |
| Live instructor demonstration | None | No system operation is required |
| Student practical activity | None | No commands or configuration |
| Scenario dependency | None | No Phase 2 scenario is required for delivery |
| Later practical reinforcement | LAB-03, LAB-04, Phase 2 | Students recognize and apply the concepts during later modules |

## Use of LAB-03 Context

M05 uses a simplified, student-safe subset of the LAB-03 naming context:

| Name | M05 use |
|---|---|
| `lospollos.local` | Example domain |
| `LOSPOLLOS` | Example short domain name |
| `hermanos-dc` | Example domain controller and DNS service |
| `heisenberg` | Example domain-joined workstation |
| `capncook` | Example domain-joined workstation |

This reuse supports the M05-to-M06 transition. It does not make LAB-03 a direct M05 laboratory.

M05 materials must not expose:

- credentials;
- vulnerable objects or relationships;
- attack-path answers;
- solution sequencing;
- commands;
- target validation output;
- privileged groups or compromise paths beyond generic instructional examples.

## Downstream Reinforcement

| Environment                                                                        | Modules             | M05 concepts reinforced                                                                                                         |
| ---------------------------------------------------------------------------------- | ------------------- | ------------------------------------------------------------------------------------------------------------------------------- |
| [[../../03-labs/LAB-03-play-ground/00-lab-overview\|LAB-03 — Play Ground]]         | M06–M11             | Domain identity, DNS, authentication, services, users, groups, computers, permissions, directory relationships, DC significance |
| [[../../03-labs/LAB-04-proving-grounds/00-lab-overview\|LAB-04 — Proving Grounds]] | M12<br>             | Independent recognition of AD architecture and access relationships<br>                                                         |
| Phase 2 range                                                                      | Integrated scenario | Operational communication and reasoning using consistent enterprise identity terminology                                        |

LAB-03 and LAB-04 procedures remain authoritative within their own module and lab documents. M05 must not duplicate or pre-teach their operational workflows.

## Required State

Only classroom delivery capability is required:

- M05 student notes available;
- M05 presentation package available;
- five local SVG diagrams render correctly;
- whiteboard or static-image fallback available.

No VM, network, account, DNS service, DC, snapshot, reset, target, source-system interface, or tool state is required.

## Expected Evidence and Observation

There is no student evidence artifact.

M05 readiness is observed through [[02-modules/M05-active-directory-overview/04-instructor-checks|four oral or immediate-feedback checks]]. Record only material remediation or delivery issues through the normal course observation and improvement processes.

## Fallback Activity

If the presentation cannot be displayed, use the student notes or redraw:

```text
Workgroup versus domain
DC and domain-member systems
Forest → domain → OU → object
Authentication → authorization
DNS → DC → resource ACL
```

This fallback preserves the complete M05 outcome without requiring infrastructure.

## Laboratory and Scenario Impact

No changes to LAB-03, LAB-04, their exports, or Phase 2 scenarios are required for M05 `1.0.0`.
