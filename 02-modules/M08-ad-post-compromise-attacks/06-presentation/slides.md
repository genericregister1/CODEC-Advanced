<!-- slide-id: title -->

# M08 — AD Post-Compromise Attacks

From M07 evidence to controlled LAB-03 attack validation

---

<!-- slide-id: boundary -->

## M08 Boundary

```text
M06 initial access
→ M07 enumeration evidence
→ M08 controlled post-compromise attacks
→ M09 domain-compromise depth
```

M08 proves selected attack outcomes. It does not become persistence, evasion, unrestricted lateral movement, or full domain compromise.

---

<!-- slide-id: decision-model -->

## Decision Model

1. What material do we have?
2. Which approved target can it test?
3. What result proves identity, privilege, or impact?
4. What evidence is sufficient?
5. Where do we stop?

---

<!-- slide-id: pass-password -->

## Pass the Password

- Use approved plaintext credentials.
- Test only assigned LAB-03 hosts or subnet.
- Interpret authentication success separately from authorization.
- `Pwn3d!` is an administrative-access indicator for that observed host/protocol context.

---

<!-- slide-id: pass-hash -->

## Pass the Hash

NTLM can authenticate with proof derived from the NT hash.

```text
Password → NT hash → NTLM response
```

The hash can be password-equivalent credential material. It still only grants the account’s actual privileges.

---

<!-- slide-id: sam-lsa-lsass -->

## SAM, LSA, LSASS

```text
SAM   = local account store
LSA   = security decision and policy authority
LSASS = process hosting LSA and active session state
```

Different sources can expose different credential material. Handle all of it as sensitive.

---

<!-- slide-id: dumping-cracking -->

## Dumping and Cracking

- Use only approved lab-generated material.
- Record tool, host, account context, material category, and result.
- Cracking failure can be valid evidence.
- Do not overexpose secrets in notes.

---

<!-- slide-id: kerberoasting -->

## Kerberoasting

```text
Authenticated user → request SPN service ticket
→ offline cracking attempt → service-account impact
```

The lab shows why service accounts should not be highly privileged. M09 owns what comes next after high privilege.

---

<!-- slide-id: token-impersonation -->

## Token Impersonation

- Tokens depend on host access and session state.
- A token is not a reusable password.
- Metasploit/Incognito is the controlled M08 path.
- Bounded proof creates or validates `ehrmantraut` as Backup Operators handoff state.
- Preserve for M09 or clean up/reset when directed.

---

<!-- slide-id: lnk-attacks -->

## LNK File Attacks

```text
Place approved artifact → listener ready → controlled trigger → capture or absence
```

This is a lab-controlled trigger, not real-user coercion or social engineering.

---

<!-- slide-id: gpp-mimikatz -->

## GPP and Mimikatz

- GPP `cPassword`: awareness only; old SYSVOL artifacts can still matter.
- Mimikatz: controlled lab workflow only.
- Normal endpoint protection may detect Mimikatz-like behavior.
- No bypass, evasion, obfuscation, or stealth.

---

<!-- slide-id: strategy-handoff -->

## Strategy and M09 Handoff

Record:

- validated material;
- technique outcomes;
- highest observed impact;
- evidence paths;
- sensitive-output handling;
- cleanup/reset status;
- next M09 question.
