---
id: EXT-001-OVERVIEW
title: EXT-001 croc Extension Overview
type: course-extension-overview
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
  - secure-transfer
  - cadre
extension: EXT-001-croc
phase_suitability:
  - phase-1
  - phase-2
  - post-course
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-17
---

# EXT-001 — croc Extension Overview

## Purpose

This extension introduces `croc` as an optional secure-transfer utility for moving approved files, directories, and short text values between authorized course systems. It exists to give students a practical fallback when standard shared folders, SCP, SMB, HTTP, or instructor-provided collection methods are unavailable or unsuitable for a specific lab condition, or other method for file transfer is preferred.

`croc` is useful in training because the sender can start a transfer, receive a single-use code phrase, and provide that code phrase to the receiver through an approved channel. The tool can use relay-assisted connectivity and supports private relay operation for environments that require tighter infrastructure control.

## Course Position

EXT-001-croc is not part of the core module sequence. It is not a lab baseline, assessment dependency, or guaranteed live-delivery item. It may be introduced as a short demonstration, a controlled student reference, or a post-course reading asset.

There is no presentation package for this extension.

## Appropriate Introduction Points

This extension is most suitable when students already understand:

- source system and target system boundaries;
- file integrity checks and evidence handling;
- approved communication channels for temporary codes;
- the difference between lab-only transfer activity and unauthorized data movement; and
- basic command-line execution on Linux and Windows.

Best-fit moments include:

| Course moment | Fit |
|---|---|
| Phase 1 | Useful as an optional secure-transfer reference after foundational file-transfer concepts are established |
| Phase 2 | Useful for approved evidence handoff, team coordination, and controlled package movement |
| Post-course reading | Useful as a practical secure-transfer technique students can later validate in their own approved environments |

## Prerequisites

- Active authorization for both sender and receiver.
- Confirmed benign transfer package.
- Approved route or relay path.
- `croc` installed from an approved source or supplied by the course toolset.
- Instructor decision on whether public relay use is blocked, allowed, or replaced by a private relay.

## Optional Lab and Environment Assumptions

The student quickstart uses placeholders rather than authoritative lab values. Cadre may map the workflow to any approved course environment where both endpoints can reach the selected relay path.

Common assumptions:

```text
Sender:     <APPROVED_SENDER_SYSTEM>
Receiver:   <APPROVED_RECEIVER_SYSTEM>
Relay:      <APPROVED_RELAY_HOST>:<APPROVED_RELAY_PORT>
Package:    <TRANSFER_PACKAGE>
Code:       <CODE_PHRASE>
```

## Student and Cadre Boundaries

Student-facing content contains safe installation notes, transfer workflow, relay usage with placeholders, verification, cleanup, evidence expectations, and troubleshooting.

Cadre-only content contains delivery decision points, environment preparation, recovery handling, export-review requirements, and relay-control decisions. Do not export cadre guidance or validation checklists.

## Safety and Stop-Work Boundaries

Stop the activity if any of the following occur:

- either endpoint is not explicitly approved;
- the transfer package may contain unrelated credentials, tokens, private keys, personal data, or real operational data;
- the receiver identity is uncertain;
- routing, DNS, relay selection, or network path is not understood;
- public relay or third-party infrastructure would be used without approval;
- monitoring, legal, or operational stakeholders have not approved the activity; or
- students attempt to use the technique outside the assigned course environment.

> [!danger] Scope control
> A secure transfer tool does not create authorization. Transfer only approved benign data between approved systems for an approved course purpose.
