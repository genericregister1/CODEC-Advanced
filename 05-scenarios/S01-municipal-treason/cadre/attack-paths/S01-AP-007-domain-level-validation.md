---
id: S01-DOC-112
title: S01-AP-007 — Domain-Level Validation
type: scenario-attack-path
status: in-review
version: "1.0.1"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-11-29
tags: [S01, attack-paths, pass2]
scenario: S01
---

# S01-AP-007 — Domain-Level Validation

## Control summary

The mayor-controlled delegated operations path leads to controlled domain-impact validation using a protected marker/flag as primary proof.

## Starting condition

S01-ST-120 reached and mayor evidence/context assembled.

## Student-visible observations

Delegation relationships showing `stefan.sykora` control over the non-protected operations/service identity `svc_backup_ops`, with `andrej.kovac` as the normal IT administrator identity and `adm.andrej.kovac` as the protected privileged administrator identity.

## Cadre-only truth

The mayor does not directly control protected Domain Admin objects. Stronger proof of equivalent domain capability can be accepted only by cadre adjudication.

## Intended state transition

S01-ST-120 → S01-ST-130 → S01-ST-140.

## Evidence and reporting hooks

Protected validation flag/marker, ACL/delegation reasoning, and reportable explanation of why the path demonstrates domain impact.

## Gates and negative controls

Arbitrary destructive changes, outages, uncontrolled persistence, and modification of unrelated objects are prohibited. Credential-database extraction is not the sole required proof.

## Intervention notes

Cadre may accept equivalent capability evidence when safe, but should drive students to the protected marker as the normal validation condition.

## 27 November 2026 implementation reconciliation

Native AD evidence validates one narrow mayor reset-password ACE on non-protected `svc_backup_ops`, its direct backup/replication role-group memberships and three replication extended rights on the domain root (6/6 assertions per forest). Protected marker `S01-Validation$` is readable by `svc_backup_ops` with add denied. Marker alone is **scoped proof**, not an executed reset/replication or independent full-domain compromise. Stronger authorized equivalent proof remains cadre-controlled; protected DA direct reset is not the path.
