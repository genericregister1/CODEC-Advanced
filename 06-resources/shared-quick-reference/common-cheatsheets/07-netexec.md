---
id: CHEAT-07
title: NetExec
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

# NetExec

> [!note]
> NetExec options can change between releases. Confirm available modules and switches with `nxc <PROTOCOL> --help` and `nxc <PROTOCOL> -L`.

## General Syntax

```bash
nxc <PROTOCOL> <TARGETS> [AUTHENTICATION] [ACTION]
```

Targets:

```text
Single IP
Hostname/FQDN
CIDR subnet
Space-separated targets
File containing one target per line
```

## SMB

Fingerprint:

```bash
nxc smb <TARGETS>
```

Domain password:

```bash
nxc smb <TARGETS> \
  -d <DOMAIN> \
  -u '<USER>' \
  -p '<PASSWORD>'
```

UPN/FQDN domain style:

```bash
nxc smb <TARGETS> \
  -d <DOMAIN_FQDN> \
  -u '<USER>' \
  -p '<PASSWORD>'
```

Local authentication:

```bash
nxc smb <TARGETS> \
  --local-auth \
  -u '<LOCAL_USER>' \
  -p '<PASSWORD>'
```

NTLM hash:

```bash
nxc smb <TARGETS> \
  -d <DOMAIN> \
  -u '<USER>' \
  -H '<NTLM_HASH>'
```

Shares:

```bash
nxc smb <TARGETS> \
  -d <DOMAIN> -u '<USER>' -p '<PASSWORD>' \
  --shares
```

Password policy:

```bash
nxc smb <DC> \
  -d <DOMAIN> -u '<USER>' -p '<PASSWORD>' \
  --pass-pol
```

RID brute force:

```bash
nxc smb <DC> \
  -d <DOMAIN> -u '<USER>' -p '<PASSWORD>' \
  --rid-brute
```

Sessions/logged-on users, subject to rights and version:

```bash
nxc smb <TARGETS> \
  -d <DOMAIN> -u '<USER>' -p '<PASSWORD>' \
  --sessions
```

## LDAP

Credential validation:

```bash
nxc ldap <DC> \
  -d <DOMAIN_FQDN> \
  -u '<USER>' \
  -p '<PASSWORD>'
```

Users:

```bash
nxc ldap <DC> \
  -d <DOMAIN_FQDN> -u '<USER>' -p '<PASSWORD>' \
  --users
```

Groups:

```bash
nxc ldap <DC> \
  -d <DOMAIN_FQDN> -u '<USER>' -p '<PASSWORD>' \
  --groups
```

Computers:

```bash
nxc ldap <DC> \
  -d <DOMAIN_FQDN> -u '<USER>' -p '<PASSWORD>' \
  --computers
```

LDAPS:

```bash
nxc ldap <DC_FQDN> \
  -d <DOMAIN> -u '<USER>' -p '<PASSWORD>' \
  --port 636
```

Some builds expose a dedicated LDAPS switch; verify with `--help`.

## WinRM

```bash
nxc winrm <TARGETS> \
  -d <DOMAIN> \
  -u '<USER>' \
  -p '<PASSWORD>'
```

Hash authentication where supported:

```bash
nxc winrm <TARGETS> \
  -d <DOMAIN> \
  -u '<USER>' \
  -H '<NTLM_HASH>'
```

## BloodHound Collection

```bash
nxc ldap <DC> \
  -d <DOMAIN_FQDN> \
  -u '<USER>' \
  -p '<PASSWORD>' \
  --bloodhound \
  --collection All \
  --dns-server <DC_IP>
```

Confirm exact collection syntax in the installed build.

## Kerberoasting

Some versions support direct LDAP Kerberoast output:

```bash
nxc ldap <DC> \
  -d <DOMAIN> -u '<USER>' -p '<PASSWORD>' \
  --kerberoasting <OUTPUT_FILE>
```

Use Impacket `GetUserSPNs` as a portable alternative.

## Interpreting Results

```text
Valid credentials ≠ administrator
SMB success ≠ WinRM success
Pwned/Pwn3d marker generally indicates administrative execution context
Different hosts can return different privilege results for the same credential
```

## Quoting Passwords

Use single quotes in Bash when passwords contain shell metacharacters:

```bash
-p '<PASSWORD_WITH_!_$&()>'
```

Never place secrets in shared shell histories or committed notes.

## Output and Target Files

```bash
nxc smb targets.txt \
  -d <DOMAIN> -u '<USER>' -p '<PASSWORD>' \
  | tee nxc-smb-results.txt
```

Validate that the file contains one clean target per line.

## Troubleshooting

```text
Only one host returns output → inspect target file formatting and reachability
LDAP fails but SMB works → DNS/domain/FQDN/TLS issue
Valid SMB but no WinRM → account not authorized for WinRM or firewall/listener absent
Local credential fails with domain context → add --local-auth
Password is parsed incorrectly → quote it safely
Tool option missing → version difference; inspect --help
```
