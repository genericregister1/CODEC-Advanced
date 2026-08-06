
<!-- slide-id: title -->

# M09 — AD Domain Compromise

From post-compromise credential use to enterprise-scale identity control

---

<!-- slide-id: handoff -->

## From M08 to M09

```text
M08 credential/material outcomes
+ ehrmantraut handoff on hermanos-dc
+ LAB-03 scope confirmation
→ M09 domain-compromise proof
```

- Preserve evidence
- Handle secrets minimally
- Prove impact
- Stop at the boundary

---

<!-- slide-id: domain-compromise-model -->

## Domain Compromise Model

```mermaid
flowchart TD
    A[Domain Compromise] --> B[Credential Material]
    B --> C1[DCSync]
    B --> C2[NTDS.dit]
    C2 --> C3[Backup Operators]
    C1 --> D[Identity Forgery]
    C2 --> D
    D --> E1[Golden Ticket]
    D --> E2[Silver Ticket]
    E1 --> F[Controlled Validation]
    E2 --> F
    F --> G[Evidence and M10 Transition]
```

---

<!-- slide-id: tier-zero -->

## Tier 0 Risk

- Domain controllers
- KRBTGT material
- Replication rights
- Domain Admins and equivalent groups
- Backup Operators effective over DC material
- Sensitive service and machine account keys
- Systems that administer, back up, restore, or replicate AD

---

<!-- slide-id: dcsync -->

## DCSync

**Model:** replication-path credential material

```text
Replication-capable identity → domain controller → domain credential material
```

Evidence focus:

- source identity
- target DC
- output-file reference
- sensitive-handling decision
- interpretation

---

<!-- slide-id: ntds -->

## `NTDS.dit` Exposure

**Model:** database-at-rest credential material

```text
Domain database + supporting material → offline processing → credential-material output
```

DCSync asks through replication.

`NTDS.dit` exposure obtains or processes the database or a copy.

---

<!-- slide-id: backup-operators -->

## Backup-Mediated Exposure

```text
ehrmantraut
→ Backup Operators + Remote Management Users on hermanos-dc
→ approved backup workflow
→ NTDS.dit + supporting material
```

Backup Operators is not the same as Domain Admin.

It can still become domain-compromise relevant when it exposes DC credential material.

---

<!-- slide-id: domain-hashes -->

## Domain Hash Exposure

The result is not “a command worked.”

The result is:

- what material was exposed;
- which path exposed it;
- why it affects the domain identity layer;
- which evidence proves it; and
- how sensitive output was protected.

---

<!-- slide-id: golden-ticket -->

## Golden Ticket

**Forged TGT** using KRBTGT material

Required input categories:

- domain name
- domain SID
- impersonated identity
- KRBTGT material

Proves domain Kerberos trust impact when accepted in the approved validation context.

---

<!-- slide-id: silver-ticket -->

## Silver Ticket

**Forged service ticket** using the key that owns the target SPN

M09 context:

```text
<PLACEHOLDER - SPN>
```

- Service-specific scope
- CIFS/SMB on `hermanos-dc`
- Key/SPN alignment is mandatory

---

<!-- slide-id: validation-handoff -->

## Validate, Evidence, Stop

Default proof:

```text
Kerberos-authenticated SMB/CIFS validation against hermanos-dc
```

Record:

- source, target, identity
- technique and output reference
- result and interpretation
- sensitive handling
- M10 handoff note

Stop before M10 and M11 activity.
