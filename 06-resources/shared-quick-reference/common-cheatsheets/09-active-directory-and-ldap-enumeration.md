---
id: CHEAT-09
title: Active Directory and LDAP Enumeration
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

# Active Directory and LDAP Enumeration

## Prerequisites

Confirm:

```text
DC IP and hostname
Domain FQDN
NetBIOS domain name
DNS points to the DC
Clock is synchronized
Credential context is known
```

SRV records:

```bash
dig @<DC_IP> _ldap._tcp.dc._msdcs.<DOMAIN_FQDN> SRV
dig @<DC_IP> _kerberos._tcp.<DOMAIN_FQDN> SRV
```

## LDAP Root DSE

Anonymous base query:

```bash
ldapsearch -x \
  -H ldap://<DC_IP> \
  -s base \
  namingContexts defaultNamingContext rootDomainNamingContext
```

Typical base DN conversion:

```text
example.local → DC=example,DC=local
```

## Authenticated `ldapsearch`

```bash
ldapsearch -x \
  -H ldap://<DC_IP> \
  -D '<USER>@<DOMAIN_FQDN>' \
  -w '<PASSWORD>' \
  -b '<BASE_DN>' \
  '<FILTER>' \
  <ATTRIBUTES>
```

LDAPS:

```bash
ldapsearch -x \
  -H ldaps://<DC_FQDN>:636 \
  -D '<USER>@<DOMAIN_FQDN>' \
  -w '<PASSWORD>' \
  -b '<BASE_DN>' \
  '<FILTER>'
```

## Useful LDAP Filters

Users:

```text
(&(objectCategory=person)(objectClass=user))
```

Enabled users excluding computers:

```text
(&(objectCategory=person)(objectClass=user)(!(userAccountControl:1.2.840.113556.1.4.803:=2)))
```

Computers:

```text
(objectClass=computer)
```

Groups:

```text
(objectClass=group)
```

Users with SPNs:

```text
(&(objectCategory=person)(objectClass=user)(servicePrincipalName=*))
```

Descriptions containing text:

```text
(&(objectCategory=person)(objectClass=user)(description=*))
```

Objects with `adminCount=1`:

```text
(adminCount=1)
```

## Useful Attributes

Users:

```text
sAMAccountName
userPrincipalName
description
displayName
memberOf
servicePrincipalName
userAccountControl
pwdLastSet
lastLogonTimestamp
adminCount
```

Computers:

```text
dNSHostName
operatingSystem
operatingSystemVersion
servicePrincipalName
memberOf
```

Groups:

```text
cn
member
memberOf
groupType
adminCount
```

## NetExec LDAP

```bash
nxc ldap <DC> \
  -d <DOMAIN_FQDN> \
  -u '<USER>' \
  -p '<PASSWORD>' \
  --users
```

```bash
nxc ldap <DC> \
  -d <DOMAIN_FQDN> \
  -u '<USER>' \
  -p '<PASSWORD>' \
  --groups
```

```bash
nxc ldap <DC> \
  -d <DOMAIN_FQDN> \
  -u '<USER>' \
  -p '<PASSWORD>' \
  --computers
```

## Native Windows AD PowerShell

```powershell
Get-ADDomain
Get-ADForest
Get-ADDomainController -Filter *
```

Users:

```powershell
Get-ADUser -Filter * -Properties *
Get-ADUser '<USER>' -Properties *
```

Groups:

```powershell
Get-ADGroup -Filter *
Get-ADGroup '<GROUP>' -Properties Member,MemberOf,adminCount
Get-ADGroupMember '<GROUP>' -Recursive
```

Computers:

```powershell
Get-ADComputer -Filter * -Properties OperatingSystem,IPv4Address,DistinguishedName
```

SPNs:

```cmd
setspn -T <DOMAIN_FQDN> -Q */*
setspn -L <DOMAIN>\<ACCOUNT>
setspn -X
```

## Password Policy

```bash
nxc smb <DC> \
  -d <DOMAIN> -u '<USER>' -p '<PASSWORD>' \
  --pass-pol
```

Windows:

```cmd
net accounts /domain
```

PowerShell:

```powershell
Get-ADDefaultDomainPasswordPolicy
```

## Trusts

PowerShell:

```powershell
Get-ADTrust -Filter *
```

Command Prompt:

```cmd
nltest /domain_trusts
```

## Identity Context

```text
DOMAIN\user       NetBIOS logon form
user@domain.tld   UPN
CN=...,DC=...     LDAP distinguished name
MACHINE\user      local account
```

## Enumeration Priorities

1. Domain and DC identity.
2. Users, groups, computers.
3. Password policy.
4. Descriptions and account metadata.
5. Service accounts and SPNs.
6. Privileged and protected groups.
7. Local-administrator relationships.
8. Delegated ACLs.
9. Certificate services.
10. Trusts and cross-domain relationships.

## Common Mistakes

- Binding with NetBIOS where UPN/FQDN is required.
- Using public DNS instead of the DC.
- Treating `lastLogonTimestamp` as exact real-time activity.
- Ignoring nested group membership.
- Reporting `adminCount=1` as current privilege without validating membership.
- Assuming all SPNs indicate exploitable accounts.
