<!-- slide-id: title -->

# M10 — Additional AD Attacks

AD CS ESC1 and patch-state awareness

---

<!-- slide-id: objectives -->

## Objectives

By the end of M10, you should be able to:

- explain why certificates can become identity material;
- identify the ESC1 risk pattern;
- validate one approved certificate-based identity proof;
- record evidence without reusable authentication material; and
- explain how patch state changes vulnerability applicability.

---

<!-- slide-id: handoff -->

## M09 → M10

```text
M09:
Use exposed or forged authentication material.

M10:
Get the environment to issue new authentication material.
```

This is why AD CS matters.

---

<!-- slide-id: boundary -->

## Operating Boundary

M10 is narrow by design:

- assigned LAB-03 environment only;
- assigned requester only;
- approved identity only;
- one approved validation action;
- evidence captured; and
- stop.

No arbitrary certificate requests, relay, persistence, pivoting, or broad post-exploitation.

---

<!-- slide-id: certificate-identity -->

## Certificate as Identity Material

```text
A certificate can be identity material.
```

If domain services trust certificate mapping, certificate-based authentication can become equivalent to acting as that identity.

AD CS is therefore part of the Active Directory identity control plane.

---

<!-- slide-id: esc-labels -->

## What ESC Means

`ESC` is a certificate-service escalation classification label.

It is not:

- “escape one”;
- a specific tool; or
- a guarantee of full CA compromise.

For M10:

```text
ESC1 = unsafe certificate template enrollment.
```

---

<!-- slide-id: esc1-properties -->

## ESC1 Properties

An ESC1-style issue is the combination of:

| Condition | Why it matters |
|---|---|
| Authentication-capable template | Certificate can become identity material |
| Requester-supplied identity | Requester can ask for another identity |
| Low-privileged enrollment path | Wrong requester can obtain the certificate |

---

<!-- slide-id: lab-objects -->

## LAB-03 M10 Objects

```text
Requester:          m10.certuser
Enrollment group:   CODEC-M10-Cert-Enrollers
Template:           CODEC-M10-UserAuth
Primary identity:   g.fring
Optional identity:  j.pinkman
```

The object names are course-control names, not normal scenario identities.

---

<!-- slide-id: validation-point -->

## Why `g.fring` Matters

The proof is not password cracking.

```text
We did not know g.fring's password.
We did not crack g.fring's hash.
We did not reuse g.fring's existing credential material.
We did not forge a ticket from M09 material.
```

The certificate infrastructure issued authentication material.

---

<!-- slide-id: workflow -->

## Controlled ESC1 Workflow

```text
1. Confirm requester context.
2. Review the assigned template.
3. Request certificate for the approved identity.
4. Authenticate using issued certificate material.
5. Perform one approved validation action.
6. Record evidence.
7. Stop.
```

---

<!-- slide-id: placeholders -->

## Student Placeholders

```text
<PLACEHOLDER - CONFIRM M10 CERT REQUESTER CONTEXT>
<PLACEHOLDER - ENUMERATE OR DISPLAY CODEC-M10-USERAUTH TEMPLATE>
<PLACEHOLDER - REQUEST CERTIFICATE FOR APPROVED IDENTITY>
<PLACEHOLDER - AUTHENTICATE USING ISSUED CERTIFICATE MATERIAL>
<PLACEHOLDER - APPROVED G.FRING VALIDATION ACTION>
```

Your instructor resolves the live workflow.

---

<!-- slide-id: evidence -->

## Evidence Standard

Record:

- source system;
- requester;
- template;
- requested identity;
- validation target category;
- identity-context proof;
- sensitive artifact reference; and
- stop note.

Never paste reusable authentication material into general notes.

---

<!-- slide-id: part2 -->

## Part 2 — Patch-State Awareness

Part 2 is informational.

It does not include:

- public PoC execution;
- downgrades;
- domain-controller weakening;
- denial-of-service testing; or
- local privilege-escalation testing.

Patch state changes exploitability.

---

<!-- slide-id: patch-model -->

## Patch-State Model

Ask:

```text
Component: what is affected?
Exposure: can we reach it?
Precondition: what must be true?
Impact: what could happen?
Patch/hardening: what changes the result?
Evidence: what proves applicability safely?
Boundary: where do we stop?
```

---

<!-- slide-id: examples -->

## Briefing Examples

Reference examples may include:

- Netlogon vulnerabilities and hardening;
- Kerberos PAC validation changes;
- certificate-authentication hardening;
- YellowKey;
- RoguePlanet;
- LegacyHive; and
- historical anchors like noPac, Zerologon, and PrintNightmare.

These are not exploit tasks in M10.

---

<!-- slide-id: method-selection -->

## Method Selection

| Failure type | Course example | Core question |
|---|---|---|
| Credential | M06/M08 | Can existing material be used? |
| Directory exposure | M09 | Can domain material be extracted? |
| Ticket | M09 | Can Kerberos trust be forged? |
| Certificate | M10 | Can the CA issue identity material incorrectly? |
| Patch state | M10 | Does current environment state create risk? |
| Operational reachability | M11 | Can access be extended? |

---

<!-- slide-id: handoff-m11 -->

## M11 Handoff

```text
M10:
What other AD attack paths exist, and what evidence decides whether they apply?

M11:
How do we operate after access exists, especially when reachability is limited?
```

M10 stops before pivoting, persistence, tunneling, and broad post-exploitation.

---

<!-- slide-id: summary -->

## Summary

Active Directory security is not only about passwords.

It is about every system that can:

- issue identity;
- validate identity;
- transform identity;
- trust identity; or
- expose identity.
