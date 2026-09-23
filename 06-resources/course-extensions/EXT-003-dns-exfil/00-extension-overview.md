---
id: EXT-003-OVERVIEW
title: EXT-003 DNS Exfiltration Extension Overview
type: course-extension-overview
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-09-23
tags: [course-extension, dns, dns-exfiltration, red-team, cadre]
extension: EXT-003-dns-exfil
phase_suitability: [phase-2, post-course]
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-09-23
---

# EXT-003 — DNS Exfiltration Extension Overview

## Purpose

This extension introduces DNS exfiltration as an optional red-team course extension for authorized adversary simulation, isolated cyber-range practice, and controlled assessment planning. The term **exfiltration** is used only in the controlled training sense: demonstrating how DNS can be abused as an egress channel inside an approved lab or assessment scope.

The extension exists because DNS egress is a recurring real-world risk area. Students need to understand how the technique works at the protocol and infrastructure level so they can operate safely during authorized red-team work, recognize telemetry implications, and avoid uncontrolled public-system interaction.

> [!danger] Authorization boundary
> This extension never expands course scope. DNS egress testing is allowed only when the instructor, course owner, and applicable rules of engagement explicitly approve the systems, domains, resolvers, data, logs, and time window.

## Course Position

EXT-003-dns-exfil is not part of the core module sequence. It is not a lab baseline, assessment dependency, or guaranteed live-delivery item. It may be introduced as a controlled instructor-led demonstration, a local `.test` lab activity, or post-course reading.

There is no presentation package for this extension.

## Dual-Track Model

The source material defines two tracks. This implementation preserves that model while enforcing student/cadre separation.

| Track | Use | Student handling |
|---|---|---|
| Local `.test` lab track | Safe classroom practice using lab-only DNS services, synthetic labels, and local logs | Student-facing and exportable |
| Real-world track | Authorized infrastructure planning using registered domains, authoritative DNS, delegation, glue records, and query logging | Cadre-controlled context unless separately approved |

> [!warning] Public infrastructure boundary
> Public DNS, registrar accounts, cloud servers, real domains, delegated name servers, or third-party infrastructure must not be used for student self-service work. Use the local `.test` track for normal classroom practice.

## Appropriate Introduction Points

This extension is most suitable after students understand:

- DNS name resolution and recursive versus authoritative behavior;
- command-line DNS lookup tools;
- lab scope and stop-work conditions;
- evidence handling and data classification;
- red-team egress testing as an authorized activity; and
- telemetry visibility across endpoint, resolver, network, and authoritative DNS layers.

Best-fit moments:

| Course moment | Fit |
|---|---|
| Phase 1 | Generally not recommended unless used only as conceptual awareness |
| Phase 2 | Appropriate as an optional red-team infrastructure and egress-awareness extension |
| Post-course reading | Appropriate as a governance-focused reference for approved environments |

## Learning Objectives

Students should be able to:

- explain how authoritative DNS infrastructure can observe delegated subdomain lookups;
- describe DNS exfiltration without treating it as an unsupervised tactic;
- explain why public DNS infrastructure changes require explicit authorization;
- perform benign local `.test` DNS query generation in an isolated range;
- observe or document DNS query logging for synthetic labels;
- identify where encoding, chunking, and tool-assisted transfer fit conceptually;
- explain operational limits such as label length, query length, resolver behavior, caching, and rate limits; and
- articulate red-team guardrails and stop-work conditions for DNS-based egress testing.

## Prerequisites

- Active isolated lab or instructor-approved cyber range.
- Instructor-approved lab DNS server and lab zone.
- Synthetic training labels only.
- No real credentials, customer data, tokens, private keys, source code, production files, or personal data.
- Confirmed evidence capture process.
- Cadre decision on whether the real-world track is discussion-only or demonstration-capable.

## Optional Lab and Environment Assumptions

The default student lab uses local-only DNS services:

```text
Lab zone:               training-dns.test
Authoritative DNS:      dns1.training-dns.test
Lab resolver:           resolver.training-dns.test
Student workstation:    student01.training-dns.test
Instructor host:        instructor.training-dns.test
Lab network:            10.10.50.0/24
DNS server IP:          10.10.50.10
Resolver IP:            10.10.50.11
```

These values are examples. Cadre may replace them with approved range values.

## Student and Cadre Boundaries

Student-facing content includes the concept overview, authorized-use boundary, local `.test` lab workflow, benign query generation, log-confirmation model, troubleshooting, cleanup, and evidence expectations.

Cadre-only content includes real-world infrastructure planning, public DNS delegation discussion, tool-assisted DNS exfiltration awareness, operational blocks, delivery decision points, and validation gates.

## Safety and Stop-Work Boundaries

Stop the activity if any of the following occur:

- public DNS, public resolvers, public registrars, or cloud infrastructure would be used without explicit approval;
- students attempt to embed real data in DNS labels;
- resolver path, authoritative server, zone, or query destination is uncertain;
- DNS queries leave the approved lab range unintentionally;
- monitoring or legal stakeholders have not approved the activity;
- generated query volume becomes excessive;
- a tool-assisted workflow is attempted outside an instructor-directed environment; or
- any participant treats encoding as permission to move sensitive data.

> [!warning] Secure behavior objective
> The training goal is not to normalize data movement through DNS. The training goal is to make the risk concrete, enforce authorization discipline, and build operational judgment around DNS egress testing.
