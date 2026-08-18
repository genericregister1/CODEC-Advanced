---
id: EXT-001-CADRE
title: EXT-001 croc Cadre Guide
type: course-extension-cadre-guide
status: validated
version: "1.0.0"
owner: TCOD
audience:
  - cadre
export: exclude
last_reviewed: 2026-08-14
tags:
  - course-extension
  - croc
  - cadre-only
  - secure-transfer
extension: EXT-001-croc
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-17
---

# EXT-001 — croc Cadre Guide

> [!danger] Cadre-only
> This guide supports instructor delivery, environment preparation, validation, and recovery. Do not export it to students.

## Delivery Intent

Use `croc` to demonstrate a controlled secure-transfer workflow, not an uncontrolled data-removal technique. The target learning outcome is disciplined file movement: scope confirmation, packaging, code handling, transfer path selection, integrity verification, evidence logging, and cleanup.

## When to Use

Use this extension when one or more conditions apply:

- students need a reliable alternative for moving approved evidence packages;
- standard shared folders or network shares are unavailable;
- the cohort needs a short comparison between transfer mechanisms;
- Phase 2 team operations require a documented handoff pattern;
- a private relay can demonstrate controlled infrastructure governance; or
- students are ready for optional tooling beyond the core file-transfer module.

## When Not to Use

Do not introduce this extension when:

- required module time is at risk;
- students have not internalized scope and evidence-handling boundaries;
- the transfer path or relay ownership is uncertain;
- public relay use would conflict with the rules of engagement;
- files may contain real credentials, secrets, personal data, or unrelated host data;
- monitoring stakeholders have not approved the expected traffic; or
- the extension would create an implied assessment requirement.

## Suggested Delivery Pattern

| Segment | Time | Instructor action |
|---|---:|---|
| Boundary framing | 5 minutes | Explain that secure transfer does not create authorization |
| Tool model | 5 minutes | Explain sender, receiver, one-time code phrase, relay, and verification |
| Demonstration | 10 minutes | Transfer a benign file between two approved systems |
| Controlled relay note | 5 minutes | Show the private-relay command pattern with placeholders |
| Student practice | 10–15 minutes | Optional transfer of a prepared benign package |
| Debrief | 5 minutes | Review hash, log entry, cleanup, and mistakes |

Shorter version: demonstrate only sender, receiver, verification, and cleanup in 10–15 minutes.

## Environment Preparation

Before delivery:

1. Select approved sender and receiver systems.
2. Decide whether public relay use is forbidden, permitted, or replaced by a private relay.
3. Install or stage `croc` binaries from an approved source.
4. Record binary version and hash if portable tooling is used.
5. Prepare a benign transfer file such as `approved-transfer-test.txt`.
6. Prepare a small folder-transfer example if directory transfer will be shown.
7. Confirm firewall, DNS, proxy, and routing expectations.
8. Confirm telemetry stakeholders understand the demonstration if monitoring is active.
9. Confirm students will not receive relay credentials unless explicitly required.

## Instructor Decision Points

| Decision | Recommended default |
|---|---|
| Public relay allowed? | No, unless explicitly approved for the cohort |
| Private relay required? | Yes for controlled enterprise-style delivery |
| Student relay operation? | No, unless the exercise objective includes infrastructure operation |
| `--no-local` required? | Yes when deterministic routing or reduced local discovery is required |
| Browser receive option? | Do not teach unless specifically approved |
| Evidence package content | Benign files only; no secrets or personal data |

## Demonstration Controls

Use placeholder-safe commands when displaying slides, notes, or exported artifacts. Resolve real values only in live delivery or cadre-only operational notes.

Safe demonstration package:

```bash
mkdir transfer-package
printf 'approved course transfer test\n' > transfer-package/approved-transfer-test.txt
sha256sum transfer-package/approved-transfer-test.txt
zip -r transfer-package.zip transfer-package/
```

Basic demo:

```bash
croc send transfer-package.zip
```

Controlled relay demo:

```bash
croc --relay "<APPROVED_RELAY_HOST>:<APPROVED_RELAY_PORT>" send --no-local transfer-package.zip
```

Receiver:

```bash
croc --relay "<APPROVED_RELAY_HOST>:<APPROVED_RELAY_PORT>"
```

## Private Relay Notes

If hosting a relay, keep the relay under course-owner control. Restrict inbound access to approved ranges where feasible. Avoid embedding relay passwords in student-facing material, screenshots, or shell history.

Docker model with placeholders:

```bash
docker run -d   -p 9009-9013:9009-9013   -e CROC_PASS='<APPROVED_RELAY_PASSWORD>'   docker.io/schollz/croc
```

Do not publish real relay hostnames, passwords, or cloud account details in repository content.

## Troubleshooting and Recovery

| Symptom | Likely cause | Cadre response |
|---|---|---|
| Command not found | Binary missing or PATH issue | Validate install path and version |
| Receiver cannot connect | Relay/DNS/firewall mismatch | Confirm both endpoints use same approved relay path |
| Transfer stalls | Proxy, firewall, or relay reachability issue | Move to private relay or use an approved alternate transfer method |
| Wrong file received | Incorrect working directory or package | Stop, delete test artifact, rebuild package, document the correction |
| Code phrase leaked | Uncontrolled disclosure | Stop transfer, cancel/restart with a new code, document incident if needed |

## Export Review Requirements

Before release, manually inspect student export output and confirm:

- only `01-student-quickstart.md` is exported for EXT-001;
- no cadre guide, validation checklist, script directory, relay credential, live hostname, or solution path is exported;
- placeholders remain placeholders;
- code examples use benign transfer packages; and
- no public-system targeting or third-party-infrastructure dependency is created.

## Final-State Expectations

After delivery:

- temporary packages are removed or retained only under evidence policy;
- relay services are stopped if they were temporary;
- relay logs are handled according to course policy;
- students have recorded filename, hash, sender, receiver, purpose, and cleanup state; and
- any delivery issue is added to the improvement backlog or relevant review notes.
