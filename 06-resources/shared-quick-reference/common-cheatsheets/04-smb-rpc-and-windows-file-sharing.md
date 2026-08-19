---
id: CHEAT-04
title: SMB, RPC and Windows File Sharing
type: shared-quick-reference
status: validated
version: "1.0.0"
owner: TCOD
audience: [student]
export: include
last_reviewed: 2026-08-12
tags: []
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-19
---

# SMB, RPC and Windows File Sharing

## Discovery

```bash
sudo nmap -n -Pn -sV -p 135,139,445 \
  --script 'smb-os-discovery,smb-protocols,smb2-time,smb-enum-shares' \
  <TARGET>
```

## `smbclient`

List shares anonymously:

```bash
smbclient -L //<TARGET>/ -N
```

Authenticated:

```bash
smbclient -L //<TARGET>/ -U '<USER>%<PASSWORD>'
```

Domain context:

```bash
smbclient -L //<TARGET>/ \
  -U '<DOMAIN>/<USER>%<PASSWORD>'
```

Connect:

```bash
smbclient //<TARGET>/<SHARE> \
  -U '<DOMAIN>/<USER>%<PASSWORD>'
```

Interactive commands:

```text
pwd
ls
cd <DIR>
lcd <LOCAL_DIR>
get <REMOTE_FILE>
put <LOCAL_FILE>
recurse ON
prompt OFF
mget *
mkdir <DIR>
exit
```

## NetExec SMB

Fingerprint:

```bash
nxc smb <TARGETS>
```

Credential validation:

```bash
nxc smb <TARGETS> \
  -d <DOMAIN> \
  -u '<USER>' \
  -p '<PASSWORD>'
```

Local account:

```bash
nxc smb <TARGETS> \
  --local-auth \
  -u '<LOCAL_USER>' \
  -p '<PASSWORD>'
```

Shares:

```bash
nxc smb <TARGETS> \
  -d <DOMAIN> -u '<USER>' -p '<PASSWORD>' \
  --shares
```

Sessions/logged-on users where permitted:

```bash
nxc smb <TARGETS> \
  -d <DOMAIN> -u '<USER>' -p '<PASSWORD>' \
  --sessions
```

## RPCClient

```bash
rpcclient \
  -U '<DOMAIN>/<USER>%<PASSWORD>' \
  <TARGET>
```

Useful commands:

```text
srvinfo
netshareenumall
netsharegetinfo <SHARE>
enumdomusers
enumdomgroups
queryuser <RID>
querygroup <RID>
querygroupmem <RID>
getdompwinfo
lsaquery
quit
```

Anonymous attempt:

```bash
rpcclient -U '' -N <TARGET>
```

## Windows Native Commands

List shares:

```cmd
net share
net view \\<TARGET>
```

Connect:

```cmd
net use Z: \\<TARGET>\<SHARE> /user:<DOMAIN>\<USER> <PASSWORD>
```

Delete connections:

```cmd
net use Z: /delete
net use * /delete /y
```

PowerShell:

```powershell
Get-SmbShare
Get-SmbMapping
Get-SmbConnection
```

## Administrative Shares

Common administrative shares:

```text
ADMIN$
C$
IPC$
```

Access requires appropriate administrative rights and does not prove domain-level privilege.

## Share vs NTFS Permissions

Effective access is constrained by both:

```text
SMB share permissions
NTFS permissions
```

The most restrictive combined result wins for remote access.

Windows review:

```powershell
Get-SmbShareAccess -Name '<SHARE>'
Get-Acl 'C:\Path\To\Share' | Format-List
```

## SMB Dialects

Do not enable SMB1 merely to create a finding.

Check Windows feature:

```powershell
Get-WindowsOptionalFeature -Online -FeatureName SMB1Protocol
```

Nmap:

```bash
nmap -n -Pn -p 445 --script smb-protocols <TARGET>
```

## Impacket SMB Server

Stop local Samba if it occupies TCP/445:

```bash
sudo systemctl stop smbd nmbd 2>/dev/null || true
```

Start authenticated SMB2 server:

```bash
sudo impacket-smbserver \
  <SHARE_NAME> \
  <LOCAL_DIRECTORY> \
  -smb2support \
  -user '<USER>' \
  -password '<PASSWORD>'
```

## Troubleshooting

Windows conflicting sessions:

```cmd
net use * /delete /y
```

Check TCP/445:

```bash
nmap -n -Pn -p 445 <TARGET>
```

Windows listener:

```powershell
Get-NetTCPConnection -LocalPort 445 -State Listen
Get-Service LanmanServer
```

Common causes:

```text
Wrong local/domain context
Cached SMB connection with different credentials
Share permission allows access but NTFS denies it
Firewall profile mismatch
SMB service disabled
Name resolves to the wrong IP
```
