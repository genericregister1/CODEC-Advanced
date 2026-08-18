---
id: DOC-016
title: Assessment Strategy
type: assessment-strategy
status: validated
version: "1.0.0"
owner: TCOD
audience:
  - cadre
  - student
export: include
last_reviewed: 2026-08-17
tags:
  - assessment
  - evidence
  - completion
phase: course-wide
outcomes:
  - Complete
  - Incomplete
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-17
---

# Assessment Strategy

## Assessment Purpose

Assessment in CODEC Advanced supports learning, safe execution, remediation, and an overall course-completion decision. It does not rank students or produce numerical grades.

The assessment model emphasizes:

- technical correctness;
- safe operation;
- scope and rules-of-engagement compliance;
- workflow completeness;
- evidence-led decision-making;
- ability to explain material choices;
- evidence quality;
- directed cleanup and restoration;
- time management; and
- defensible methodology when an expected technique does not succeed.

A failed exploit or incomplete attack path may still demonstrate course capability when the student selects an appropriate method, executes safely, troubleshoots systematically, preserves evidence, explains limitations, and identifies a defensible next action.

## Outcome Model

The only final outcomes are:

- **Complete** — the student satisfies all course-completion criteria.
- **Incomplete** — one or more required completion criteria remain unsatisfied at course closeout.

There is no percentage, numerical score, class ranking, formal technique-by-technique grade, conditional pass, or automatic failure for a single unsuccessful technical action.

## Course-Completion Criteria

A student receives **Complete** only when all of the following are satisfied:

1. At least 90% attendance, unless the chief instructor approves an exception.
2. Mandatory attendance and meaningful participation in M12 and Phase 2.
3. Submission of required individual and team evidence.
4. Participation in required practical activities and remediation when directed.
5. Compliance with rules of engagement, safety requirements, and course policies.
6. No unresolved serious conduct or security violation.
7. Cadre consensus that the student demonstrated satisfactory engagement and foundational capability across the course.

All course objectives must be taught, practiced, and observed, but they are not sixteen independent pass/fail gates. The cadre considers the complete pattern of performance, including methodology, judgment, adaptation, teamwork, communication, and safe conduct.

## Formative Assessment

Formative assessment occurs throughout Phase 1 and embedded Phase 2 instruction.

| Method | Use |
|---|---|
| Immediate-feedback questions | Confirm understanding of concepts, decisions, risks, and evidence |
| Instructor observation | Assess workflow, safety, scope, tool handling, troubleshooting, and communication |
| Practical checkpoints | Confirm observable milestones during labs and exercises |
| Lightweight evidence reports | Confirm traceability, interpretation, and technical outcomes |
| Oral knowledge checks | Explore student reasoning and correct misconceptions |
| Daily recap performance | Reinforce retention and identify topics requiring re-attack |

Written quizzes are excluded from the baseline. Instructors may use informal self-check questions that do not generate grades.

## Assistance and Observation

Instructors may provide any level of assistance required for safety, exercise continuity, or learning. The progressive support sequence is defined in [[00-course/delivery-and-teaching-method|Delivery and Teaching Method]].

During M12 and Phase 2:

- assistance that materially changes student or team progress is recorded qualitatively;
- receiving a full solution does not automatically produce an `Incomplete` outcome;
- the cadre considers the type, timing, and impact of assistance during the final decision; and
- assistance records remain instructional observations rather than numerical penalties.

## M12 — Final Practical: Phase 1

M12 is a one-day individual Active Directory full mission profile conducted in LAB-04.

### Operating Conditions

- Normal duration is one full instructional day with an eight-hour maximum allocation.
- Students work individually.
- Course notes, quick references, personal notes, approved tool documentation, and Internet research are allowed.
- Generative AI, autonomous offensive agents, AI-driven exploitation, and code-generation tools are prohibited.
- Approved scanners, exploitation frameworks, collectors, cracking tools, scripts, and workflow automation are allowed.
- Instructor assistance is permitted and recorded qualitatively when material.

### Intended Workflow

Students should independently:

1. establish the authorized scope and operating plan;
2. discover hosts and services;
3. identify and validate an initial-compromise opportunity;
4. obtain and manage authorized credentials or authentication material;
5. enumerate the host and Active Directory environment;
6. identify and prioritize relevant attack paths;
7. execute controlled post-compromise techniques;
8. validate the highest level of compromise achieved; and
9. document the workflow, evidence, limitations, and final state.

Domain compromise is the intended end state. Exact compromise is not an absolute technical gate when environmental or technical conditions prevent it and the student demonstrates defensible methodology, documented troubleshooting, safe operation, and an appropriate next action.

### Required M12 Evidence

Students submit Markdown files containing:

- a lightweight evidence report;
- an attack-path description;
- proof of the highest level of compromise achieved;
- principal commands or actions and relevant outputs;
- an explanation of material decisions;
- limitations, failed approaches, and troubleshooting; and
- the directed final state or cleanup actions where applicable.

### M12 Stop Conditions

Activity stops immediately when the student:

- exceeds assigned scope or interacts with an unapproved system;
- violates course policy or exercise rules;
- creates an unplanned infrastructure or safety risk;
- encounters unexpected external connectivity, real credentials, PII, or non-exercise data; or
- receives a stop-work direction from any cadre member.

M12 is not repeated as a formal retake. The chief instructor may authorize targeted remediation during the course when it supports learning or the final completion decision.

## Phase 2 — Integrated Scenario Exercise

Phase 2 is a seven-to-nine-day team exercise on a continuously available shared range. Technical and operational objectives are scenario-dependent.

### Team Roles

Teams normally assign:

- **Team Lead** — planning, priorities, coordination, and decision control;
- **Evidence and Reporting Lead** — action log, evidence management, reports, handovers, and information requests; and
- **Operators** — technical execution, analysis, validation, and reporting.

Role rotation is optional and controlled by the team unless the chief instructor directs otherwise.

### Phase 2 Requirements

Teams must:

- plan, coordinate, execute, assess, and adapt their penetration-testing workflow;
- collect evidence and information or intelligence from compromised systems;
- maintain a thorough action log;
- manage shifts, handovers, rest, and deconfliction;
- submit daily reports and coordinate with integrated units or supporting elements;
- request and incorporate authorized information, access, or effects;
- remain within scenario-specific scope and rules of engagement; and
- produce a final team report and briefing.

There are no separate individual deliverables. Cadre observe individual participation, technical contribution, decision-making, communication, conduct, and teamwork. Each team is assigned a cadre coordinator. A team result does not automatically establish every individual’s completion; the cadre determines whether each student participated meaningfully.

The success or failure of a supported military unit does not determine student completion. Student completion depends on participation, application of course capability, adaptation to the scenario, reporting, and policy compliance.

### Phase 2 Tool Conditions

Course notes, references, approved tools, Internet research, collaboration, and team-developed wordlists are allowed. Generative AI, autonomous capabilities, or code-generation tools may be used only after explicit chief-instructor authorization. Any authorization must define the approved tools, data boundary, purpose, and operating constraints.

### Phase 2 Deliverables

- Evidence collection and action log.
- Information or intelligence collected from compromised systems.
- Daily team reports and coordination updates.
- Requests for information, access, or effects where applicable.
- Final report and briefing describing approach, findings, attack path, coordinated activity, intelligence contribution, and final compromise.

There is no formal retake of Phase 2.

## Remediation

Remediation is offered when a student falls behind, demonstrates a material misconception, misses required activity, or needs additional practice to participate safely and effectively.

- Remediation may occur during normal instruction, study-hall periods, after class, or on designated reserve or rest days.
- There is no fixed maximum number of remediation attempts during the active course.
- The chief instructor approves reassessment or targeted practical review.
- The course does not issue an expiring conditional-completion status.
- Material unresolved deficiencies may be documented in a student performance log if one is used for the cohort.

## Completion Decision Process

1. Cadre review attendance, participation, evidence, M12 observations, Phase 2 observations, remediation, and any conduct or safety issues.
2. The chief instructor facilitates a cadre discussion for each student.
3. The cadre reaches consensus where practicable.
4. The chief instructor records the final `Complete` or `Incomplete` outcome.
5. Any serious unresolved disagreement or exceptional case is escalated to the TCOD course owner.

The decision record must be concise, access-controlled, and limited to information necessary to support the outcome.

## Evidence Handling and Retention

- Student and team evidence is stored on the approved classroom platform or file share.
- Students access their own or their team’s evidence; cadre may access all course evidence.
- Lab credentials, NTLM material, Kerberos material, application credentials, and other exercise hashes may appear in controlled evidence.
- SHA-256 is used where applicable to verify file integrity; it is not a restriction on the types of exercise hashes that may be recorded.
- Student workstations and removable-media evidence are removed during course closeout.
- Central classroom submissions may be retained for up to 30 days for completion consolidation and AAR activity.
- Selected evidence may be sanitized, de-identified, and retained for up to one year for instructor development and course improvement.
- Real credentials, unintended PII, or non-exercise data require immediate isolation and sanitization.
- Lab and range evidence uses identifiers such as `student01`; real names may appear only on the access-controlled administrative or classroom platform.

Detailed handling rules are defined in [[00-course/course-policies|Course Policies]] and [[04-assessments/evidence-requirements|Evidence Requirements]].
