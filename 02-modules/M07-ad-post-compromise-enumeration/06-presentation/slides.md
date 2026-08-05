<!-- slide-id: title -->

# M07 — AD Post-Compromise Enumeration

From foothold to facts, evidence, and M08 questions

---

<!-- slide-id: boundary -->

## M06 → M07 → M08 Boundary

![M07 boundary model](assets/diagrams/m07-boundary-model.svg)

---

<!-- slide-id: enumeration-cycle -->

## Enumeration Is a Cycle

```text
New credential → new visibility
New host       → new local context
New group      → new permissions
New data       → new M08 question
```

The answer changes when the context changes.

---

<!-- slide-id: host-vs-domain -->

## Host vs Domain Enumeration

![Host vs domain enumeration](assets/diagrams/host-vs-domain-enumeration.svg)

---

<!-- slide-id: identity-context -->

## Identity Context Matters

| Evidence | What it proves |
|---|---|
| `whoami /all` | Current token, groups, privileges |
| `hostname` | Current host |
| `%USERDOMAIN%` | Local or domain context |
| `%LOGONSERVER%` | Domain logon path when present |
| NXC auth result | Where a credential is accepted |

---

<!-- slide-id: host-checklist -->

## Host Enumeration Checklist

- Current identity and token
- Hostname and domain context
- Local users and groups
- Administrator membership
- Network configuration
- Shares and mapped drives
- Services and scheduled tasks
- Session awareness as instructor demonstration

---

<!-- slide-id: domain-methods -->

## Domain Enumeration Methods

| Method | M07 role |
|---|---|
| NXC SMB/LDAP | Required student core |
| Impacket | Selected demo / optional practice |
| ldapdomaindump | Required static LDAP artifact set |
| BloodHound CE | Graph relationship analysis |
| SharpHound CE | Windows-side collector demo |

---

<!-- slide-id: ldapdomaindump-map -->

## ldapdomaindump Output Map

```text
domain_users.*
domain_groups.*
domain_computers.*
domain_policy.*
domain_trusts.*
domain_users_by_group.html
domain_computers_by_os.html
```

Use it for quick LDAP inventory and readable report artifacts.

---

<!-- slide-id: bloodhound-model -->

## BloodHound: Collection vs Analysis

```text
Collector runs
      ↓
ZIP / JSON output
      ↓
BloodHound CE ingest
      ↓
Search nodes and relationships
      ↓
Record bounded M08 question
```

Do not execute attack paths in M07.

---

<!-- slide-id: collector-selection -->

## Collector Selection

![BloodHound collector selection](assets/diagrams/bloodhound-collector-selection.svg)

---

<!-- slide-id: bloodhound-output -->

## Common BloodHound Output

```text
*_users.json
*_groups.json
*_computers.json
*_domains.json
*_gpos.json
*_ous.json
*_containers.json
```

Relationship data may include sessions, local group memberships, ACLs, trusts, GPO links, and remote-access rights depending on collection scope.

---

<!-- slide-id: evidence-handoff -->

## Evidence and M08 Handoff

Minimum M07 handoff:

- current user, host, domain, and DC context;
- NXC/LDAP and ldapdomaindump artifact references;
- BloodHound import confirmation;
- current user node;
- one bounded relationship; and
- one M08 candidate question.

---

<!-- slide-id: readiness -->

## M07 Readiness

You are ready for M08 when you can state:

```text
I know who I am, where I am, what domain I am in,
what data I collected, what BloodHound imported,
what relationship I observed, and what M08 should test next.
```
