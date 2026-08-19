---
id: CHEAT-12
title: WinRM and Evil-WinRM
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

# WinRM and Evil-WinRM

## Ports

```text
5985/tcp  WinRM over HTTP
5986/tcp  WinRM over HTTPS
```

Reachability:

```bash
nmap -n -Pn -p 5985,5986 <TARGET>
```

Windows listener:

```powershell
winrm enumerate winrm/config/listener
Get-WSManInstance -ResourceURI winrm/config/listener -Enumerate
```

## Credential Validation with NetExec

```bash
nxc winrm <TARGETS> \
  -d <DOMAIN> \
  -u '<USER>' \
  -p '<PASSWORD>'
```

Hash where supported:

```bash
nxc winrm <TARGETS> \
  -d <DOMAIN> \
  -u '<USER>' \
  -H '<NTLM_HASH>'
```

Valid SMB access does not guarantee WinRM authorization.

## Evil-WinRM

Password:

```bash
evil-winrm \
  -i <TARGET> \
  -u '<USER>' \
  -p '<PASSWORD>'
```

Domain identity is usually inferred by the target/account format; inspect installed help for domain-specific options.

Hash:

```bash
evil-winrm \
  -i <TARGET> \
  -u '<USER>' \
  -H '<NTLM_HASH>'
```

HTTPS:

```bash
evil-winrm \
  -i <TARGET> \
  -S \
  -u '<USER>' \
  -p '<PASSWORD>'
```

## Initial Session Checks

```powershell
whoami
whoami /all
hostname
Get-ComputerInfo | Select-Object WindowsProductName,WindowsVersion,OsBuildNumber
Get-NetIPConfiguration
```

Administrative context:

```powershell
whoami /groups
net localgroup Administrators
```

## File Transfer

Inside Evil-WinRM:

```text
upload <LOCAL_FILE> <REMOTE_PATH>
download <REMOTE_FILE> <LOCAL_PATH>
```

Confirm paths and integrity after transfer.

## PowerShell Enumeration

```powershell
Get-LocalUser
Get-LocalGroupMember Administrators
Get-CimInstance Win32_Service |
  Select-Object Name,StartName,State,PathName
Get-ScheduledTask
Get-ScheduledTaskInfo -TaskName '<TASK>'
```

## Script Loading

Use only course-authorized scripts. Keep a versioned local tools directory and log what was uploaded. Avoid loading broad tooling before native enumeration is complete.

## Troubleshooting

### Port open, authentication denied

Possible causes:

```text
User is not in Remote Management Users or Administrators
WinRM endpoint ACL denies access
Wrong local/domain context
Credential is valid only on another host
Endpoint control blocks the authentication mechanism
```

### Connection refused

```text
WinRM service stopped
Listener absent
Firewall blocks TCP/5985 or 5986
Wrong IP/hostname
```

### HTTPS certificate problem

Use the target FQDN where the certificate expects it. Trust the lab CA where appropriate rather than globally disabling certificate checks.

### Double-hop limitation

A remote WinRM session may not automatically delegate credentials to a second network service. Distinguish local access from access to remote UNC/LDAP resources.

## Evidence

Record:

```text
Credential context
Target host
NetExec result
Interactive session identity
Group memberships
Commands executed
Files uploaded/modified
Reset actions
```

## Cleanup

- Remove uploaded tools and temporary files.
- Restore modified scripts/configuration.
- Terminate sessions.
- Do not leave credentials in shell history.
