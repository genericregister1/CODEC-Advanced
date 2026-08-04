<!-- slide-id: title -->

# M06 — AD Initial Attack Vectors

From an unauthenticated network position to a validated foothold

---

<!-- slide-id: scope-boundary -->

## Starting State and Boundary

- Bare-metal Kali on the isolated LAB-03 host-only network
- Not domain joined
- No initial domain credentials
- Instructor-directed triggers and approved targets only
- Validate one foothold or authentication outcome
- Stop before M07 post-compromise enumeration

---

<!-- slide-id: outcome-model -->

## Do Not Collapse the Outcomes

```text
Capture       → receive authentication material
Crack         → attempt offline password recovery
Relay         → forward authentication to an eligible service
Credential use→ authenticate with approved password or hash material
Shell         → validate a controlled foothold, then stop
```

---

<!-- slide-id: llmnr -->

## LLMNR Poisoning

```text
DNS/name failure
      ↓
Local fallback request
      ↓
Controlled lab response
      ↓
Authentication attempt
      ↓
NetNTLMv2-style challenge-response material
      ↓
Bounded offline cracking
```

Mitigation: reliable DNS, disable unnecessary fallback protocols, strong passwords, segmentation, and monitoring.

---

<!-- slide-id: smb-relay -->

## SMB Relay

```text
Incoming authentication
        +
Approved reachable target
        +
Relay-compatible signing state
        +
Required account rights
        ↓
Protected-data result, command proof, or interactive client
```

Relay uses authentication; it does not crack the password.

---

<!-- slide-id: shell-access -->

## Gaining Shell Access

| Method family | Credential form | Primary prerequisite |
|---|---|---|
| Metasploit path | Password | Reachable SMB path and required rights |
| Metasploit path | Approved hash material | Compatible authentication form and rights |
| PsExec path | Password | SMB/service-control path and administrative rights |
| PsExec path | Approved hash material | Compatible authentication form and rights |

Validate identity with the approved minimum check, then stop.

---

<!-- slide-id: ipv6 -->

## IPv6 DNS Takeover via mitm6

```text
Windows DHCPv6 behavior
        ↓
Controlled IPv6/DNS influence
        ↓
Authentication redirected to approved relay workflow
        ↓
Bounded LDAP result, directory artifact, or directed lab change
```

Run only during the instructor-controlled window. Stop immediately when directed.

---

<!-- slide-id: passback -->

## Passback — Printer Example

```text
Printer stores LDAP service settings
        ↓
Approved destination is changed
        ↓
Test bind is triggered
        ↓
Controlled listener observes service-account authentication
```

This is a device/application credential-control problem, not general web exploitation.

---

<!-- slide-id: mitigation-matrix -->

## Defensive Control Themes

| Technique | Primary control themes |
|---|---|
| LLMNR poisoning | Disable unnecessary fallback, DNS hygiene, strong passwords, monitoring |
| SMB relay | SMB signing, reduce NTLM exposure, tier accounts, restrict local admin |
| Remote shell | Limit administrative paths, rights, service exposure, and credential reuse |
| IPv6 relay | DHCPv6/RA controls, WPAD controls, LDAP signing/channel binding, monitoring |
| Passback | Least-privilege service accounts, protected admin interfaces, encrypted binds |

---

<!-- slide-id: strategy -->

## Initial Attack Strategy

```text
Scope and evidence
      ↓
Observe prerequisite conditions
      ↓
Select the least-disruptive approved method
      ↓
Execute the exact authorized step
      ↓
Interpret success, failure, or mitigation
      ↓
Preserve evidence
      ↓
Stop or hand off to M07
```

---

<!-- slide-id: readiness -->

## M06 Readiness

You are ready for M07 when you can:

- distinguish capture, cracking, relay, credential use, and shell access;
- show evidence for the prerequisite and result;
- identify the active account or output category;
- explain the relevant mitigation;
- confirm cleanup or snapshot dependency; and
- state the next enumeration question without beginning enumeration.
