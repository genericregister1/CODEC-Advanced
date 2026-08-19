---
id: CHEAT-03
title: Service Enumeration Workflow
type: shared-quick-reference
status: validated
version: "1.0.0"
owner: TCOD
audience: [student]
export: include
last_reviewed: 2026-08-19
tags: []
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-19
---

# Service Enumeration Workflow

## Enumeration Loop

Apply the same loop to every open service:

```text
Identify → Connect → Authenticate → Enumerate → Validate → Record → Reassess
```

For each port, capture:

| Field | Question |
|---|---|
| Protocol | What actually speaks on this port? |
| Product/version | What evidence supports the fingerprint? |
| Encryption | Plaintext, opportunistic TLS, or mandatory TLS? |
| Authentication | Anonymous, local, domain, certificate, key, token? |
| Authorization | What can the authenticated identity access? |
| Misconfiguration | Default files, weak ACLs, unsafe methods, information leakage? |
| Relationships | Does this service reveal users, hosts, shares, SPNs, or credentials? |
| Evidence | Which command/output proves the conclusion? |

## Fast Banner Checks

TCP:

```bash
nc -nv <TARGET> <PORT>
```

TLS:

```bash
openssl s_client -connect <TARGET>:<PORT> -servername <HOSTNAME>
```

HTTP:

```bash
curl -i http://<TARGET>:<PORT>/
curl -k -i https://<TARGET>:<PORT>/
```

## Common Port Matrix

| Port | Service | First tools |
|---:|---|---|
| 21 | FTP | `ftp`, `curl`, Nmap FTP scripts |
| 22 | SSH | `ssh`, `scp`, `ssh-keyscan`, Nmap SSH scripts |
| 25 | SMTP | `nc`, `swaks`, Nmap SMTP scripts |
| 53 | DNS | `dig`, `host`, `nslookup` |
| 80/443 | HTTP/S | `curl`, browser, `ffuf`, `feroxbuster`, Nmap HTTP scripts |
| 88 | Kerberos | `nmap`, Impacket, Kerberos tools |
| 110/995 | POP3/S | `nc`, `openssl s_client` |
| 111 | rpcbind | `rpcinfo`, Nmap RPC scripts |
| 135 | MS RPC | Nmap, `rpcdump.py` |
| 139/445 | SMB | `smbclient`, NetExec, RPCClient, Nmap SMB scripts |
| 143/993 | IMAP/S | `nc`, `openssl s_client` |
| 389/636 | LDAP/S | `ldapsearch`, NetExec, Nmap LDAP scripts |
| 3268/3269 | Global Catalog | `ldapsearch`, NetExec |
| 3389 | RDP | `xfreerdp`, Nmap RDP scripts |
| 5985/5986 | WinRM | NetExec, Evil-WinRM |
| 8080/8443 | Alternate web | `curl`, browser, content discovery |

## Anonymous and Guest Checks

Use only where authorized:

```bash
ftp <TARGET>
smbclient -L //<TARGET>/ -N
ldapsearch -x -H ldap://<TARGET> -s base
curl -i http://<TARGET>/
```

Document whether access is:

```text
Anonymous
Guest-mapped
Authenticated
Authenticated but unauthorized
Blocked by network controls
```

## Authentication Matrix

Test a credential against every relevant host and protocol rather than only one endpoint:

| Credential | SMB | LDAP | WinRM | RDP | SSH | FTP | Web |
|---|---|---|---|---|---|---|---|
| `<USER>` |  |  |  |  |  |  |  |

Do not equate valid authentication with administrative access.

## Local vs Domain Context

```text
DOMAIN\user       domain principal
user@domain.tld   UPN/domain principal
MACHINE\user      local principal
.\user            local principal on current host
```

Wrong context is a common cause of false-negative authentication tests.

## Evidence Pattern

```bash
mkdir -p evidence/{nmap,protocols,screenshots,notes}
```

Save raw command output:

```bash
<COMMAND> | tee evidence/protocols/<TARGET>-<SERVICE>.txt
```

Record:

```text
Timestamp
Source host/interface
Target IP/FQDN
Exact command
Authentication context
Relevant output
Interpretation
Next action
```

## Stop Conditions

Pause and reassess when:

- Results contradict earlier scans.
- A service behaves differently by hostname and IP.
- Authentication succeeds but authorization does not.
- A tool reports an exploit without a verified version match.
- Legacy systems become unstable.
- A command would modify state before evidence is captured.
