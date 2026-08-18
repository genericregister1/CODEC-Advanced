---
id: DOC-013
title: Delivery and Teaching Method
type: delivery-method
status: validated
version: "1.0.0"
owner: TCOD
audience:
  - cadre
  - student
export: include
last_reviewed: 2026-08-17
tags:
  - delivery
  - teaching-method
  - practical-training
phase: course-wide
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-17
---

# Delivery and Teaching Method

## Delivery Philosophy

CODEC Advanced is an instructor-led, in-person, practical course. The principal learning mechanism is repeated application in approved labs and the Phase 2 range. Theory and demonstrations establish context and safe operating models; guided and independent practice develop usable capability.

The course prioritizes:

- authorized and safe execution;
- hands-on repetition;
- evidence-led decision-making;
- progressive independence;
- immediate instructor feedback;
- adaptation when expected workflows fail;
- concise technical communication; and
- collaboration during complex operations.

## Instructional Balance

The following allocation is a planning baseline rather than a rigid requirement:

| Method | Approximate share | Purpose |
|---|---:|---|
| Instructor explanation | 15% | Establish concepts, context, boundaries, and decision models |
| Demonstration | 15% | Show the complete workflow, expected output, and stop conditions |
| Guided practice | 35% | Build correct habits with active instructor support |
| Independent practice | 30% | Develop confidence, troubleshooting, and evidence-led adaptation |
| Assessment and debrief | 5% | Confirm understanding, capture observations, and consolidate learning |

The chief instructor may adjust the balance to cohort performance, lab stability, or exercise requirements. Practical work remains the priority.

## Instructional Loop

Each instructional topic or module normally follows this loop:

1. **Context and boundaries** — establish operational relevance, authorization, scope, risks, and expected evidence.
2. **Concept instruction** — explain the technical model and key decision points.
3. **Demonstration** — show the approved workflow, expected results, common errors, and stop conditions.
4. **Guided practice** — students repeat the workflow with instructor support.
5. **Independent activity** — students select, execute, troubleshoot, validate, and document the assigned task.
6. **Immediate-feedback checks** — instructors use questions and practical observations to identify misconceptions or blockers.
7. **Debrief** — compare approaches, explain failures, discuss operational and defensive implications, and reinforce evidence requirements.
8. **Evidence and cleanup review** — confirm required evidence and the directed final state of systems, tools, services, and sessions.

This loop may occur once or multiple times in one instructional day.

## Daily Rhythm

Every instructional day includes:

- a prior-day recap of at least 15 minutes;
- one or more instructional loops;
- flexible breaks coordinated by the chief instructor;
- a daily closeout or debrief of at least 10 minutes; and
- next-day preparation, unresolved-question review, and cadre coordination.

The first day replaces the prior-day recap with course opening, access checks, policy review, and operating-baseline confirmation. Cadre maintain detailed daily controls and instantiate them in the active cohort schedule.

## Progressive Independence

Instruction begins with explanation and guided performance. Instructor direction is deliberately reduced as students demonstrate competence.

- Early modules emphasize correct execution and safe habits.
- Later Phase 1 modules emphasize referenced performance and troubleshooting.
- M12 requires an individual end-to-end workflow using notes, references, documentation, and Internet research but no AI or code-generation tools.
- Phase 2 requires collaborative planning, shift management, deconfliction, adaptive execution, and reporting under scenario conditions.

Technical failure is treated as a learning and assessment opportunity when students can explain their decisions, preserve evidence, troubleshoot methodically, remain within scope, and identify an appropriate next action.

## Student-Support Escalation

When a student is blocked, instructors use the least-direct intervention that preserves learning and course flow:

1. Ask the student to explain the objective, current evidence, and working hypothesis.
2. Provide a conceptual hint.
3. Point to an appropriate course or tool reference.
4. Provide a command-level or configuration-level hint.
5. Demonstrate the blocked step.
6. Provide the complete solution when required for safety, learning, or exercise continuity.
7. Record material assistance or directed remediation when relevant to M12, Phase 2, or the final completion decision.

Full solutions are permitted in normal modules, M12, and Phase 2. They do not automatically produce an `Incomplete` outcome. Material assistance during M12 or Phase 2 is recorded qualitatively and considered by the cadre as an instructional observation rather than a numerical penalty.

## Instructor Organization

The course normally uses minimum of six cadre members for a ten-student cohort, including range and backend personnel. During practical blocks, the desired availability is approximately one student-facing cadre member for every two students. Dedicated range and backend personnel count toward total staffing but are not the primary student-support capacity.

Assistant instructors are encouraged to lead approved demonstrations or practical blocks. Cadre authorization and role requirements are controlled separately by the chief instructor and course owner.

## Adaptation Authority

The chief instructor may, after coordination with the cadre and supporting units:

- reorder modules when prerequisites remain satisfied;
- extend or shorten a module;
- omit enrichment content;
- substitute an approved alternative activity;
- change practical constraints;
- alter daily sequencing or delivery methods; and
- delay M12 or Phase 2 for safety, readiness, or operational reasons.

Cohort-specific changes do not change the TCOD-approved course baseline. Material execution changes must be recorded in the active POI and delivery revision log. Permanent objective, architecture, policy, or release changes require TCOD approval.

## Phase 2 Operating Method

The Phase 2 range may be available continuously, but individual students are not expected to operate continuously.

- Teams establish roles, shifts, handovers, communication procedures, and evidence responsibilities.
- The chief instructor may direct stand-down or rest periods for safety, performance, or exercise coordination.
- Fatigue never overrides scope, safety, evidence, or reporting requirements.
- Each team has a designated cadre coordinator who observes progress, supports deconfliction, and connects the team to scenario control.
- M13 and M14 are delivered during the Phase 2 window at a scenario-appropriate point. Scenario operations pause for instruction and practical activity, then resume. Delivery is mandatory in a normal course and is not dependent on one fixed scenario inject.

## Offensive and Defensive Context

Offensive capability remains the instructional priority. Detection, mitigation, and defensive implications are introduced when they improve operational understanding, clarify impact, or help students recognize observable consequences. A full defensive block is not required for every technique. Defensive context may appear in explanations, demonstrations, debriefs, student notes, and instructor notes.

## Tooling Policy

The course applies the following hierarchy:

1. Prefer FOSS and open-source tools when they meet the learning requirement.
2. Use freely available proprietary tools when necessary.
3. Use licensed proprietary systems or components when technically or operationally required and approved in the course tool manifest.
4. Document viable open alternatives where practical.
5. Never require students to purchase personal software or licences.

Approved exceptions may include Windows operating systems, virtualization components, web-testing tools, drivers, and range-platform dependencies. Tool versions and exceptions are controlled through module references, lab metadata, and the applicable release manifest rather than hard-coded into every course document.

## Safety and Authorization Controls

Before offensive activity, instructors must ensure that students understand:

- the approved source system and target scope;
- the permitted time window and technique set;
- expected impact and stop conditions;
- evidence and reporting requirements;
- escalation procedures; and
- cleanup or reset expectations.

Any cadre member may stop activity for a scope violation, safety hazard, policy violation, infrastructure risk, or emergency. Detailed rules are defined in [[00-course/course-policies|Course Policies]].
