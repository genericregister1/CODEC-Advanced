<!-- slide-id: title -->

# M11 — Pivoting and Persistence

Controlled reachability, evidence, final state

---

<!-- slide-id: objectives -->

## Objectives

By the end of M11, you should be able to:

- explain access versus reachability;
- validate an approved single-hop pivot path;
- compare route-based pivoting, proxying, and forwarding;
- record sufficient evidence and cleanup state; and
- explain persistence risk and the M11 boundary.

---

<!-- slide-id: boundary -->

## Operating Boundary

M11 remains inside LAB-03.

Approved activity is limited to:

- assigned source system;
- assigned pivot host;
- assigned internal target;
- assigned validation service;
- minimum evidence; and
- stop condition.

No broad scanning, credential dumping, AD CS reuse, relay, stealth, evasion, data exfiltration, or persistence expansion.

---

<!-- slide-id: m10-handoff -->

## M10 → M11

```text
M10:
Understand additional AD attack paths and trust failures.

M11:
Control reachability and post-access behavior through approved pivots.
```

Access still needs a controlled path, evidence, and final-state handling.

---

<!-- slide-id: access-reachability -->

## Access Is Not Reachability

```text
Student source system
    |
    | direct approved access
    v
Approved intermediary / pivot host
    |
    | controlled pivoted reachability
    v
Approved internal target
```

A pivot solves a reachability problem. It does not expand authorization.

---

<!-- slide-id: topology -->

## LAB-03 M11 Topology

Expected starting condition:

```text
Kali can reach hermanos-dc.
hermanos-dc can reach the Debian target.
Kali cannot directly reach the Debian target.
```

Approved proof:

```text
http://<M11_INTERNAL_TARGET>/health.txt
CODEC-M11-PIVOT-TARGET:OK
```

---

<!-- slide-id: methods -->

## Three Reachability Methods

| Method | What changes | M11 treatment |
|---|---|---|
| Ligolo-ng | Route through tunnel interface | Required practical |
| Proxychains | Selected tool uses SOCKS proxy | Instructor quick demo |
| Port forwarding | One listener forwards one service | Instructor quick demo |

Different methods solve the same reachability problem differently.

---

<!-- slide-id: ligolo-model -->

## Ligolo-ng Model

```text
Kali source system
    |
    | Ligolo-ng control path
    v
Approved pivot host
    |
    | routed tunnel access
    v
Approved internal target
```

The required practical is single-hop only.

---

<!-- slide-id: ligolo-route-discipline -->

## Ligolo-ng Route Discipline

For M11:

```text
Route only the approved target.
Do not route the Ligolo control network.
Validate with HTTP/curl, not ping.
```

Evidence must show:

```text
route uses dev ligolo
health page returns CODEC-M11-PIVOT-TARGET:OK
```

---

<!-- slide-id: proxychains -->

## Proxychains

Proxychains is per-tool TCP proxying.

It does not automatically:

- change the host route table;
- make every protocol work;
- make every tool proxy-aware; or
- authorize broad internal scanning.

Curl is the authoritative validation for M11.

---

<!-- slide-id: port-forwarding -->

## Port Forwarding

Port forwarding is single-service access.

```text
Source -> pivot host listener -> approved internal service
```

Evidence should show:

- the forward exists;
- the local access path works;
- the health page is returned; and
- the forward is removed.

---

<!-- slide-id: comparison -->

## Method Selection

Ask:

```text
What target must be reached?
Is one service enough?
Does the tool support proxying?
Is routed access required?
What evidence proves the method?
Where do I stop?
```

Choose the smallest approved method.

---

<!-- slide-id: persistence-awareness -->

## Persistence Awareness

Persistence means durable access can survive an interruption.

Examples of interruption:

- logoff;
- session loss;
- reboot;
- process termination;
- cleanup; or
- credential change.

In M11, persistence is awareness and instructor-led demonstration only.

---

<!-- slide-id: persistence-boundary -->

## Persistence Boundary

Students do not:

- write persistence scripts;
- modify persistence scripts;
- create arbitrary users;
- modify privileged groups;
- create scheduled tasks;
- create registry entries; or
- use the demo to regain access.

Observe, validate indicators, record evidence, and stop.

---

<!-- slide-id: evidence -->

## Evidence Standard

Record:

- source system;
- pivot host;
- internal target;
- method;
- route/proxy/forward proof;
- validation output;
- interpretation;
- cleanup or retirement state; and
- stop note.

Do not paste secrets or reusable artifacts.

---

<!-- slide-id: cleanup -->

## Final State

M11 ends with:

```text
Tunnel stopped.
Routes removed.
Forwards removed.
Tool artifacts removed or documented.
Persistence artifact removed or LAB-03 retired.
No further action approved.
```

Final state is part of the evidence.

---

<!-- slide-id: summary -->

## Summary

M11 teaches controlled post-access operations.

```text
Post-access operations are governed by reachability,
authorization, evidence, and stop conditions.
```

A working pivot is not expanded scope.
