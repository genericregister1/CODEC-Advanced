---
id: EXT-002-CADRE
title: EXT-002 Magic Wormhole Cadre Guide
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
  - magic-wormhole
  - cadre-only
  - secure-transfer
extension: EXT-002-wormhole
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-17
---

# EXT-002 — Magic Wormhole Cadre Guide

> [!danger] Cadre-only
> This guide supports instructor delivery, environment preparation, validation, and recovery. Do not export it to students.

## Delivery Intent

Use Magic Wormhole to teach controlled secure transfer, one-time codes, relay architecture, and operational discipline. The target outcome is not simply “move a file.” Students should understand how sender/receiver roles, Mailbox Server, Transit Relay, direct connection behavior, integrity validation, and cleanup fit into a governed workflow.

## When to Use

Use this extension when:

- students are ready for a comparison to `croc` or other transfer tools;
- a controlled handoff workflow would help Phase 2 operations;
- you want to explain rendezvous versus bulk-data relay roles;
- a prepared relay path can be demonstrated safely;
- students need a post-course reference for secure ad hoc transfer; or
- a short optional extension will not disrupt required delivery.

## When Not to Use

Do not introduce this extension when:

- the cohort is behind on required module objectives;
- endpoint approval, relay ownership, or route behavior is uncertain;
- default public services would violate policy;
- the files may contain real credentials, tokens, personal data, or unrelated host data;
- students are likely to treat the tool as an unsupervised external-transfer method;
- Tor options would become a distraction or policy concern; or
- Magic Wormhole version posture has not been reviewed for the environment.

## Suggested Delivery Pattern

| Segment | Time | Instructor action |
|---|---:|---|
| Boundary framing | 5 minutes | Reinforce approved files, endpoints, relay path, and documentation |
| Architecture model | 10 minutes | Explain one-time code, Mailbox Server, Transit Relay, direct/fallback behavior |
| Basic demonstration | 10 minutes | Transfer a benign file between approved endpoints |
| Controlled relay demonstration | 10 minutes | Show custom Mailbox and Transit options with placeholders or prepared lab values |
| Optional student practice | 10–15 minutes | Students transfer a prepared benign package |
| Debrief | 5 minutes | Review hash, evidence log, cleanup, and common errors |

Shorter version: demonstrate only `wormhole send`, `wormhole receive`, hash validation, and cleanup.

## Environment Preparation

Before delivery:

1. Select approved sender and receiver systems.
2. Decide whether default public services are forbidden, permitted, or replaced by controlled services.
3. Install or stage Magic Wormhole from an approved source.
4. Record version and source.
5. Review any current version-specific advisories before delivery.
6. Prepare a benign transfer file and optional directory-transfer package.
7. Confirm direct connection behavior is acceptable or require `--no-listen`.
8. Confirm Mailbox Server and Transit Relay addresses if demonstrating controlled services.
9. Confirm monitoring stakeholders understand expected traffic if monitoring is active.
10. Confirm students will not receive infrastructure-management instructions unless assigned.

## Instructor Decision Points

| Decision | Recommended default |
|---|---|
| Default public Mailbox/Transit services allowed? | No, unless explicitly approved |
| Controlled Mailbox and Transit required? | Yes for enterprise-style course delivery |
| `--no-listen` required? | Yes when local listener exposure is not desired |
| Student infrastructure operation? | No, unless explicitly part of an advanced optional block |
| Tor options discussed? | Only as a boundary note, not a live demonstration without written approval |
| Receiver-allocates-code workflow? | Optional; useful for receiver-requested file handoff |

## Demonstration Controls

Prepare a benign package:

```bash
mkdir transfer-package
printf 'approved Magic Wormhole transfer test\n' > transfer-package/approved-transfer-test.txt
sha256sum transfer-package/approved-transfer-test.txt
zip -r transfer-package.zip transfer-package/
```

Basic sender:

```bash
wormhole send transfer-package.zip
```

Basic receiver:

```bash
wormhole receive <WORMHOLE_CODE>
```

Controlled relay sender:

```bash
wormhole   --relay-url=ws://<APPROVED_MAILBOX_HOST>:<APPROVED_MAILBOX_PORT>/v1   --transit-helper=tcp:<APPROVED_TRANSIT_HOST>:<APPROVED_TRANSIT_PORT>   --no-listen   send transfer-package.zip
```

Controlled relay receiver:

```bash
wormhole   --relay-url=ws://<APPROVED_MAILBOX_HOST>:<APPROVED_MAILBOX_PORT>/v1   --transit-helper=tcp:<APPROVED_TRANSIT_HOST>:<APPROVED_TRANSIT_PORT>   --no-listen   receive
```

## Custom Server Notes

Mailbox Server basic setup model:

```bash
python3 -m venv /opt/wormhole-mailbox/venv
source /opt/wormhole-mailbox/venv/bin/activate
python -m pip install --upgrade pip
python -m pip install magic-wormhole-mailbox-server
twist wormhole-mailbox --usage-db=usage.sqlite
```

Transit Relay basic setup model:

```bash
sudo apt update
sudo apt install python3-pip python3-twisted
python3 -m pip install --user magic-wormhole-transit-relay
twistd3 transitrelay
```

Keep custom service hostnames, firewall rules, logs, and usage databases under course-owner governance.

## Troubleshooting and Recovery

| Symptom | Likely cause | Cadre response |
|---|---|---|
| Command not found | Package missing or PATH issue | Validate install and binary path |
| Version mismatch | Repository package is stale | Use approved course binary or venv package |
| Sender and receiver do not connect | Different Mailbox Server settings or code typo | Confirm exact command line and code |
| Transfer falls back unexpectedly | Direct connection blocked | Use controlled Transit Relay and document behavior |
| Local listener concern | Direct-listen behavior is not approved | Add `--no-listen` or switch tools |
| Tor attempted | Student copied unsupported option | Stop activity and restate network policy |

## Version-Specific Review

Before live delivery, review the current package version and any relevant upstream or distribution security notes. Do not rely on stale package-manager metadata if the extension will be used for assessment-adjacent evidence movement.

Minimum cadre record:

```text
Platform:
Install source:
Installed version:
Review date:
Known issues reviewed:
Approved for delivery: yes/no
```

## Export Review Requirements

Before release, manually inspect student export output and confirm:

- only `01-student-quickstart.md` exports for EXT-002;
- no cadre guide, validation checklist, script directory, internal relay host, usage database, or solution path exports;
- placeholders remain placeholders;
- Tor is framed as written-approval-only boundary content;
- code examples use benign transfer packages; and
- no public-system targeting or third-party-infrastructure dependency is created.

## Final-State Expectations

After delivery:

- temporary packages are removed or retained only under evidence policy;
- custom Mailbox/Transit services are stopped if temporary;
- logs and usage databases are handled according to course policy;
- students have recorded filename, hash, sender, receiver, purpose, and cleanup state; and
- delivery issues are tracked for future revision.
