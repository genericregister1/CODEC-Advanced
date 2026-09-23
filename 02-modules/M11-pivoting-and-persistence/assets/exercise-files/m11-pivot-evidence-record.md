---
id: M11-PIVOT-EVIDENCE-RECORD
title: M11 Pivot Evidence Record
type: evidence-template
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre, student]
export: include
last_reviewed: 2026-09-22
tags: [evidence, pivoting, ligolo-ng, proxychains, port-forwarding, persistence-awareness]
module: M11
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-09-22
---

# M11 Pivot Evidence Record

## Student / Team

```text
Name or team:
Date:
Source system:
Instructor:
```

## Approved Scope

| Field | Value |
|---|---|
| Approved source system |  |
| Approved pivot host |  |
| Approved internal target |  |
| Approved validation endpoint |  |
| Approved method | Ligolo-ng / proxychains demo / portproxy demo / persistence-awareness demo |
| Stop condition |  |

## Starting State

Record whether each statement is true before pivoting:

| Baseline condition | Evidence reference |
|---|---|
| Source can reach approved pivot host |  |
| Pivot host can reach approved internal target |  |
| Source cannot directly reach approved internal target |  |

## Ligolo-ng Evidence

| Evidence item | Record |
|---|---|
| Agent/session state |  |
| Tunnel interface state |  |
| Route to approved target |  |
| Health page output |  |
| Interpretation |  |
| Cleanup or final state |  |

Required interpretation language:

```text
The approved source reached the approved internal target through the Ligolo-ng route-based pivot. The activity validated reachability only and stopped.
```

## Proxychains Demonstration Evidence

| Evidence item | Record |
|---|---|
| Proxychains configuration |  |
| SOCKS listener proof |  |
| Proxied curl result |  |
| Interpretation |  |
| Cleanup or final state |  |

Required interpretation language:

```text
Proxychains forced an approved TCP tool through the configured SOCKS path. This demonstrated per-tool proxying, not route-based pivoting.
```

## Portproxy Demonstration Evidence

| Evidence item | Record |
|---|---|
| Forward rule |  |
| Forwarded curl result |  |
| Interpretation |  |
| Cleanup or final state |  |

Required interpretation language:

```text
The pivot host forwarded one selected service to the approved internal target. This demonstrated single-service access only.
```

## Persistence-Awareness Observation

| Evidence item | Record |
|---|---|
| Demonstration type | Persistence awareness demonstration |
| Host |  |
| Indicator observed |  |
| Interruption observed |  |
| Behavior observed |  |
| Student boundary | No script authoring, modification, or expansion |
| Cleanup or retirement state |  |

Required interpretation language:

```text
An instructor-directed demonstration showed that durable access can survive a selected interruption. The demonstration was bounded, evidenced, and cleaned up or retired with the lab.
```

## Non-Expansion Statement

```text
The pivoted path was not used for broad scanning, credential collection, lateral movement, AD CS reuse, relay, stealth, evasion, data exfiltration, persistence expansion, or additional post-exploitation activity.
```

## Final State

| Item | Complete | Evidence reference |
|---|---|---|
| Tunnel stopped | [ ] |  |
| Route/interface removed | [ ] |  |
| Proxy/Chisel stopped, if used | [ ] |  |
| Portproxy/firewall rule removed, if used | [ ] |  |
| Persistence artifact removed or LAB-03 retired, if demonstrated | [ ] |  |
| Stop condition recorded | [ ] |  |
