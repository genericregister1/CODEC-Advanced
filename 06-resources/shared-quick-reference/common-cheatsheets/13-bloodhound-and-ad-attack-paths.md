---
id: CHEAT-13
title: BloodHound and AD Attack Paths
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

# BloodHound and AD Attack Paths

## Collection Prerequisites

```text
Valid domain credential
DC/domain DNS resolution
Correct domain FQDN
Time synchronization
Network access to LDAP/SMB and relevant hosts
```

## BloodHound Python Collection

```bash
bloodhound-python \
  -u '<USER>' \
  -p '<PASSWORD>' \
  -d <DOMAIN_FQDN> \
  -ns <DC_IP> \
  -c All \
  --zip
```

## NetExec Collection

```bash
nxc ldap <DC> \
  -d <DOMAIN_FQDN> \
  -u '<USER>' \
  -p '<PASSWORD>' \
  --bloodhound \
  --collection All \
  --dns-server <DC_IP>
```

Confirm exact options with the installed version.

## SharpHound

From a domain-joined Windows host:

```powershell
SharpHound.exe -c All --ZipFileName collection.zip
```

Collection capabilities and names can change by release; use `SharpHound.exe --help`.

## Core Concepts

```text
Node     user, group, computer, domain, OU, GPO, certificate object
Edge     relationship or control path between nodes
Owned    credential/control already obtained
High value  privileged target or critical object
```

## Common Edges to Understand

```text
MemberOf
AdminTo
CanRDP
CanPSRemote
HasSession
GenericAll
GenericWrite
WriteDacl
WriteOwner
AddMember
ForceChangePassword
ReadLAPSPassword
DCSync
AllowedToDelegate
AllowedToAct
```

An edge is a hypothesis until the underlying condition is validated.

## Analysis Workflow

```text
1. Import fresh data.
2. Mark only proven principals as owned.
3. Identify high-value targets.
4. Review shortest paths.
5. Inspect outbound control from owned principals.
6. Separate local-host control from domain-object control.
7. Validate the decisive edge with native tools.
8. Execute the minimum authorized change.
9. Recollect data after state changes if needed.
10. Reset modified objects.
```

## Useful Questions

- Which owned users control groups?
- Which accounts are Kerberoastable?
- Which users are local administrators on workstations?
- Which computers expose WinRM/RDP access?
- Which groups possess replication rights?
- Which objects have `adminCount=1`?
- Are there stale sessions that create misleading paths?
- Does an edge still exist after a reboot or SDProp cycle?

## Validate Group Membership

PowerShell:

```powershell
Get-ADGroupMember '<GROUP>' -Recursive
Get-ADGroup '<GROUP>' -Properties Member,MemberOf,adminCount
```

## Validate Local Administrator Rights

On target:

```cmd
net localgroup Administrators
```

From Kali:

```bash
nxc smb <TARGET> \
  -d <DOMAIN> -u '<USER>' -p '<PASSWORD>'
```

## Validate Object ACLs

PowerView:

```powershell
Get-DomainObjectAcl -Identity '<OBJECT>' -ResolveGUIDs
```

Native:

```cmd
dsacls "<DISTINGUISHED_NAME>"
```

## Protected Objects and SDProp

Indicators:

```powershell
Get-ADUser '<USER>' -Properties adminCount
Get-ADGroup '<GROUP>' -Properties adminCount,MemberOf
```

Protected membership can cause custom ACLs to be replaced by AdminSDHolder/SDProp behavior. Verify persistence after time and reboot.

## Data Hygiene

- Do not mix collections from unrelated snapshots.
- Clear stale graph data before validating a final baseline.
- Record collector version and time.
- Do not mark an account owned merely because its username is known.
- Do not distribute graph data containing sensitive attributes without review.

## Reporting an Attack Path

For each edge record:

```text
Source principal
Target object
Edge type
Underlying permission/configuration
Native validation command
Exploitability conditions
Security impact
Reset/remediation action
```
