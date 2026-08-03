---
id: DOC-051
title: Evidence Requirements
type: evidence-requirements
status: in-review
version: "0.9.0"
owner: TCOD
audience: [student]
export: include
last_reviewed: 2026-08-03
tags: [evidence, reporting, traceability, handling]
---

# Evidence Requirements

Evidence must be minimal, relevant, attributable, exact, and sufficient to support the result. Do not collect unrelated data or create evidence merely to increase volume.

## Required Context

Record, as applicable:

- student or team identifier;
- module or activity;
- date and local time with timezone offset when practical;
- source system and relevant interface;
- approved target, service, account, application, object, or local-system context;
- objective;
- exact command or action;
- relevant output or raw-output reference;
- observation;
- hypothesis where relevant;
- interpretation;
- result;
- limitation or uncertainty;
- corrective action or next step;
- material assistance where relevant; and
- cleanup, reset, or final-state confirmation when the activity requires it.

## Evidence Filename

Use:

```text
DD-MM-YYYY_HH-mm_<SOURCE>_<TARGET>_<TOOL>_<PURPOSE>.<EXT>
```

Use `HH-mm` rather than a colon for filename portability.

Example:

```text
03-08-2026_14-25_kali-dc01_nmap_fulltcp.xml
```

## Output Capture

Prefer tool-native output options or:

```bash
<COMMAND> 2>&1 | tee <OUTPUT_FILE>
```

Preserve raw output exactly. A report may replace an irrelevant omitted section with `<SNIP>`, but the raw output file must not be altered.

## Text and Screenshots

Prefer text when exact, searchable output is available. Use screenshots for GUI state, spatial context, or a transient condition that text cannot represent adequately.

- Capture only the relevant region or window.
- Use PNG for text-heavy screenshots.
- Avoid unrelated personal information and unnecessary credentials.
- Annotate only a copy and only when useful.
- Preserve the original when evidentiary integrity matters.
- Avoid unnecessary screenshot accumulation.

## Analysis Terms

```text
Observation     What the evidence directly shows
Hypothesis      A possible explanation requiring validation
Interpretation  What the observation means in context
Result          What has or has not been established
Limitation      What remains uncertain or untested
```

Do not present an inference or hypothesis as an observed fact.

## Handling Marking

Formal evidence reports and the containing evidence folder or package use:

```text
CODEC Advanced — Controlled Training Material
```

Do not modify raw command output solely to insert the marking.

## Failures, Assistance, and Final State

Record failures when they materially affect reasoning, troubleshooting, outcome, target/service state, or the next decision. Do not record every typing error.

Record material assistance when it affects an observed performance decision. Record cleanup, reset, logout, file removal, listener/service stop, route/adapter restoration, or other final-state confirmation when required by the activity.

## Traceability Check

A qualified reader should be able to determine:

1. what was being attempted;
2. which source, target, path, and authorization applied;
3. the exact action taken;
4. what the evidence directly showed;
5. what conclusion was reached and why;
6. what remained uncertain;
7. what corrective action followed; and
8. whether the required final state was reached.
