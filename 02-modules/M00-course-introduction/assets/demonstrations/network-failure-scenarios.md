---
id: M00-ASSET-NETWORK-SCENARIOS
title: M00 Network Failure Scenarios
type: module-demonstration-scenarios
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-24
tags: [m00, networking, troubleshooting]
module: M00
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-24
---

# M00 Network Failure Scenarios

Use one or more scenarios for immediate-feedback checks.

| Scenario | Observed facts | Expected next checks | Unsupported conclusion to prevent |
|---|---|---|---|
| Interface down | Lab interface is `DOWN`; no connected route | Link state, cable/VirtualBox host-only state, instructor escalation | “The target is offline” |
| No selected route | `ip route get` returns unreachable | Address/prefix, connected route, approved adapter state | “DNS is broken” |
| Neighbor incomplete | Route is local; `ip neigh` shows `INCOMPLETE` | Target power, adapter network, local prefix, ARP visibility | “Port is closed” |
| Ping succeeds, TCP fails | ICMP response; `nc -vz` fails | Listener/service state, firewall, correct port | “The application works” |
| TCP connects, HTTP fails | Port accepts TCP; `curl` receives invalid/empty response | Protocol, TLS, virtual host, application health | “Authentication failed” |
| IP works, name fails | Direct IP connects; hostname does not resolve | Hosts file, resolver config, DNS query/server | “The network is down” |
| Authentication rejected | Service banner and connection work; credentials rejected | Account, password, lockout, allowed auth method | “The host is unreachable” |
