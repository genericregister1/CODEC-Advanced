---
id: EXT-002-OVERVIEW
title: EXT-002 Magic Wormhole Extension Overview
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
  - magic-wormhole
  - secure-transfer
  - cadre
extension: EXT-002-wormhole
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

# EXT-002 — Magic Wormhole Extension Overview

## Purpose

This extension introduces Magic Wormhole as an optional secure-transfer utility for moving approved files, directories, and short text values between authorized course systems. It is useful for teaching one-time transfer codes, PAKE-based bootstrapping, rendezvous services, transit relays, and disciplined evidence movement.

Magic Wormhole uses the `wormhole` command. In the standard model, the sender runs `wormhole send`, receives a short single-use wormhole code, and provides that code to the receiver through an approved channel. The receiver uses `wormhole receive` to complete the transfer.

## Course Position

EXT-002-wormhole is not part of the core module sequence. It is not a lab baseline, assessment dependency, or guaranteed live-delivery item. It may be introduced as a short demonstration, a controlled student reference, or a post-course reading asset.

There is no presentation package for this extension.

## Appropriate Introduction Points

This extension is most useful after students understand:

- approved file movement and evidence handling;
- sender and receiver role separation;
- relay-assisted connectivity;
- why endpoint hints and direct-connection attempts matter in monitored environments; and
- the difference between optional tooling and core course requirements.

Best-fit moments include:

| Course moment | Fit |
|---|---|
| Phase 1 | Optional secure-transfer comparison after foundational file-transfer content |
| Phase 2 | Optional controlled handoff workflow for team evidence packages |
| Post-course reading | Useful for later validation in approved personal, lab, or organizational environments |

## Prerequisites

- Active authorization for both endpoints.
- Approved benign transfer package.
- Magic Wormhole installed from an approved source or staged by the course toolset.
- Cadre decision on default public services versus controlled Mailbox Server and Transit Relay.
- Clear stop-work criteria for unexpected routing, relay, endpoint, or file-content conditions.

## Optional Lab and Environment Assumptions

The student quickstart uses placeholders rather than authoritative lab values.

```text
Sender:          <APPROVED_SENDER_SYSTEM>
Receiver:        <APPROVED_RECEIVER_SYSTEM>
Mailbox Server:  <APPROVED_MAILBOX_HOST>:<APPROVED_MAILBOX_PORT>
Transit Relay:   <APPROVED_TRANSIT_HOST>:<APPROVED_TRANSIT_PORT>
Package:         <TRANSFER_PACKAGE>
Code:            <WORMHOLE_CODE>
```

## Student and Cadre Boundaries

Student-facing content contains the conceptual model, safe installation notes, approved transfer workflow, controlled relay usage with placeholders, verification, cleanup, common mistakes, and troubleshooting.

Cadre-only content contains delivery decision points, custom server preparation, recovery guidance, export review, and security notes that should not become student-facing unless explicitly approved.

## Safety and Stop-Work Boundaries

Stop the activity if any of the following occur:

- endpoint approval is unclear;
- the transfer package may contain unrelated credentials, tokens, private keys, personal data, or real operational data;
- the receiver identity is uncertain;
- public Mailbox Server or Transit Relay use is not authorized;
- route, DNS, relay, or direct-connection behavior is not understood;
- Tor or location-privacy options would be used without explicit written approval; or
- students attempt to apply the tool outside the assigned course environment.

> [!warning] Relay architecture does not replace governance
> Magic Wormhole can protect transfer contents, but authorization, scope, evidence handling, and cleanup remain mandatory course controls.
