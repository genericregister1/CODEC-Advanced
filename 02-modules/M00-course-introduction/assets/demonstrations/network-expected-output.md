---
id: M00-ASSET-NETWORK-OUTPUT
title: M00 Network Expected Output
type: module-demonstration-output
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-03
tags: [m00, networking, expected-output]
module: M00
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-24
---

# M00 Network Expected Output

Outputs are illustrative and deliberately avoid asserting cohort interface names or addresses.

## Interface summary

```text
$ ip -brief address
lo               UNKNOWN        127.0.0.1/8 ::1/128
wlan0            UP             192.0.2.25/24 2001:db8:100::25/64
vboxnet0         UP             10.10.7.1/24
```

Teaching point: identify role from address, route, and cohort brief—not from interface name alone.

## Route selection

```text
$ ip route
10.10.7.0/24 dev vboxnet0 proto kernel scope link src 10.10.7.1
192.0.2.0/24 dev wlan0 proto kernel scope link src 192.0.2.25
default via 192.0.2.1 dev wlan0

$ ip route get 10.10.7.20
10.10.7.20 dev vboxnet0 src 10.10.7.1 uid 1000
```

## Neighbor state

```text
$ ip neigh show dev vboxnet0
10.10.7.20 lladdr 08:00:27:aa:bb:cc REACHABLE
```

## Socket state

```text
$ ss -lntup
Netid State  Local Address:Port  Peer Address:Port Process
udp   UNCONN 127.0.0.1:53        0.0.0.0:*
tcp   LISTEN 127.0.0.1:8080      0.0.0.0:*     users:(("java",pid=4242,fd=52))
```

## DNS

```text
$ getent ahostsv4 example.invalid
# no output

$ dig example.org A +short
93.184.216.34
```

Use an instructor-approved hostname during delivery. Do not rely on documentation addresses for live checks.
