---
id: M11-FALLBACK-OUTPUT-MAP
title: M11 Fallback Output Map
type: fallback-output-map
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-09-22
tags: [fallback, pivoting, ligolo-ng, proxychains, port-forwarding, evidence]
module: M11
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-09-22
---

# M11 Fallback Output Map

> [!warning] Cadre use only
> Use this map when live M11 tooling drifts but the instructor still needs students to interpret the correct evidence model. It is not a substitute for validating LAB-03.

## Fallback Use Criteria

Use fallback output only when:

- the approved lab topology is understood but live tooling is unstable;
- the instructor can explain what failed and why;
- the output remains aligned to the approved source, pivot host, target, and validation endpoint; and
- the fallback decision is recorded in the cohort log.

Do not use fallback material to authorize broader activity.

## Ligolo-ng Fallback Evidence

Required fields:

```text
=== Date ===
<YYYY-MM-DD HH:MM classroom time>

=== Route to M11 target ===
172.16.0.1 dev ligolo ...

=== Ligolo validation ===
CODEC-M11-PIVOT-TARGET:OK
Target: 172.16.0.1/24
Purpose: controlled pivoted-reachability validation only
```

Student interpretation:

```text
The approved target route used the Ligolo tunnel interface and the health endpoint returned the expected M11 success indicator.
```

## Proxychains Fallback Evidence

Required fields:

```text
=== Proxychains configuration ===
strict_chain
proxy_dns
[ProxyList]
socks5 127.0.0.1 1080

=== SOCKS listener ===
127.0.0.1:1080 listener present

=== Proxied HTTP validation ===
CODEC-M11-PIVOT-TARGET:OK
Target: 172.16.0.1/24
Purpose: controlled pivoted-reachability validation only
```

Student interpretation:

```text
The approved tool traffic was forced through the local SOCKS listener. This proves per-tool TCP proxying, not route-based pivoting.
```

## Portproxy Fallback Evidence

Required fields:

```text
Listen on ipv4:             Connect to ipv4:
Address         Port        Address         Port
--------------- ----------  --------------- ----------
10.10.10.10     8081        172.16.0.1      80

=== Port-forwarded HTTP validation ===
CODEC-M11-PIVOT-TARGET:OK
Target: 172.16.0.1/24
Purpose: controlled pivoted-reachability validation only
```

Student interpretation:

```text
The approved pivot host exposed one selected listener that forwarded to one selected internal service.
```

## Persistence-Awareness Fallback Evidence

Required fields:

```text
Demonstration: Persistence awareness demonstration
Host: hermanos-dc
Indicator: instructor-selected user/group/task/registry marker
Interruption: instructor removed visible indicator
Observed behavior: indicator returned or scheduled behavior was observed
Boundary: no student script authoring, modification, or expansion
Final state: artifact removed or LAB-03 retired
```

Student interpretation:

```text
A durable mechanism can survive an interruption. The demonstration was bounded, evidenced, and removed or retired.
```

## Required Stop Note

Every fallback record must end with a stop note:

```text
No broad scanning, credential collection, lateral movement, AD CS reuse, relay, stealth, evasion, data exfiltration, or additional post-exploitation activity was performed.
```
