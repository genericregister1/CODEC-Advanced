---
id: LAB-04-VALIDATE
title: LAB-04 Validation Checklist
type: lab-validation
status: in-review
version: "0.9.0"
owner: TCOD
audience:
- cadre
export: exclude
last_reviewed: 2026-08-08
tags: []
lab: LAB-04
modules:
- M12
---

# Proving Grounds — Validation Checklist

> [!danger] Instructor-only
> This document explicitly identifies intended attack-path objects and reset requirements. Do not distribute it as a student handout.

**Authoritative guide:** [[03-labs/LAB-04-proving-grounds/01-lab-guide|Proving Grounds Lab Guide]]

## Validation Record

| Item | Value |
|---|---|
| Validator |  |
| Date |  |
| Package version |  |
| VirtualBox version |  |
| DC build | Windows Server 2025 |
| Workstation build | Windows 11 Enterprise |
| BloodHound version |  |
| Final result | Pass / Conditional pass / Fail |

## 1. Isolation and Topology

- [ ] All LAB-04 Windows target VMs use the same approved VirtualBox Host-only Adapter.
- [ ] No bridged adapter exists on LAB-04 Windows targets.
- [ ] No unauthorized NAT adapter exists on LAB-04 Windows targets.
- [ ] No public Internet access exists from LAB-04 Windows targets.
- [ ] Default gateways are absent on LAB-04 Windows targets unless an isolated lab gateway is documented.
- [ ] Kali can reach the LAB-04 host-only network and may retain its separate normal Internet route without bridging or forwarding LAB-04 externally.
- [ ] All Windows systems use `10.77.10.10` for DNS.

| Hostname | Role | Address |
|---|---|---:|
| `COM-DC01` | DC, DNS, AD CS, case archive | `10.77.10.10/24` |
| `COM-TEMP01` | Administrative workstation, task target | `10.77.10.20/24` |
| `COM-FIELD01` | Field workstation, foothold source | `10.77.10.30/24` |
| Kali | Validation/source system | Unused address in subnet on LAB-04 host-only adapter; separate Internet interface allowed |

- [ ] Domain is `temps-commission.local`.
- [ ] NetBIOS is `TEMPS-COMMISSIO`.
- [ ] No duplicate address exists.

## 2. DC, DNS, and LDAPS

```powershell
Get-ADDomain
Get-ADForest
Get-Service NTDS,DNS,Netlogon,Kdc,CertSvc
dcdiag /q
```

- [ ] AD DS is healthy.
- [ ] DNS is healthy.
- [ ] KDC is running.
- [ ] Enterprise Root CA is running.
- [ ] `dcdiag /q` has no critical error.

Required DNS aliases:

| Record | Address |
|---|---:|
| `archive` | `10.77.10.10` |
| `hq` | `10.77.10.10` |
| `dispatch` | `10.77.10.10` |
| `timeline` | `10.77.10.10` |
| `briefcase` | `10.77.10.10` |
| `files`, if used | CNAME to `COM-DC01.temps-commission.local` |

- [ ] `briefcase-sync` does not have a valid DNS record.
- [ ] DC and domain resolve.
- [ ] Case archive aliases resolve.

LDAPS:

```powershell
netstat -ano | findstr ":636"
Test-NetConnection COM-DC01.temps-commission.local -Port 636
certutil -store my
```

From Kali:

```bash
nmap -n -Pn -p 389,636 COM-DC01.temps-commission.local
```

- [ ] TCP/636 listens.
- [ ] DC certificate contains Server Authentication.
- [ ] Certificate chains to `temps-COM-DC01-CA`.
- [ ] Domain workstations trust the CA.
- [ ] Valid LDAPS bind succeeds.

## 3. AD Object Placement

```powershell
Get-ADComputer -Filter * -Properties DistinguishedName |
  Select-Object Name,DistinguishedName

Get-ADUser -Filter * -Properties Description |
  Select-Object SamAccountName,Enabled,Description

Get-ADGroup -Filter * -Properties DistinguishedName |
  Select-Object Name,DistinguishedName
```

- [ ] `COM-TEMP01` is in Admin Workstations.
- [ ] `COM-FIELD01` is in Field Workstations.
- [ ] `COM-DC01` remains in the intended DC/server location.
- [ ] Intended users and service accounts exist.
- [ ] `Infrastructure Operators` exists.
- [ ] No student-created privileged group exists.
- [ ] `dot` is not in `Infrastructure Operators` in the clean state.

```powershell
Get-ADGroupMember "Infrastructure Operators"
```

## 4. Shares and Initial Foothold

```powershell
Get-SmbShare -Name CaseArchive -ErrorAction SilentlyContinue
```

From a workstation:

```cmd
dir \\archive.temps-commission.local\CaseArchive
dir \\files.temps-commission.local\CaseArchive
dir \\COM-DC01\CaseArchive
```

- [ ] `CaseArchive` exists.
- [ ] Expected aliases work.
- [ ] Share and NTFS permissions match the guide.

On `COM-FIELD01`, in the `dot` profile:

- [ ] Intended startup/shortcut trigger exists.
- [ ] Trigger references unresolved `briefcase-sync`.
- [ ] User profile exists.
- [ ] `briefcase-sync` does not resolve by DNS.
- [ ] LLMNR/NBT-NS/WebDAV behavior is reproducible.
- [ ] Responder captures the intended NetNTLMv2 response.
- [ ] Trigger cannot contact public networks.

## 5. Kerberoast Path

Using the low-privilege credential from the guide:

```bash
impacket-GetUserSPNs \
  temps-commission.local/<LOW_PRIV_USER>:<LOW_PRIV_PASSWORD> \
  -dc-ip 10.77.10.10 \
  -request
```

- [ ] `svc_briefcase` has the intended SPN.
- [ ] `svc_briefcase` appears in Kerberoast enumeration.
- [ ] `svc_dispatch` is not Kerberoastable.
- [ ] No unintended privileged account is Kerberoastable.
- [ ] Intended TGS can be requested.
- [ ] Intended password remains recoverable using course material.

On the DC:

```cmd
setspn -L TEMPS-COMMISSIO\svc_briefcase
setspn -L TEMPS-COMMISSIO\svc_dispatch
setspn -X
```

- [ ] No unintended duplicate SPN exists.

## 6. Workstation Access

On `COM-FIELD01`:

```cmd
net localgroup Administrators
```

Expected:

```text
TEMPS-COMMISSIO\svc_briefcase
TEMPS-COMMISSIO\Domain Admins
```

On `COM-TEMP01`:

```cmd
net localgroup Administrators
```

Expected:

```text
TEMPS-COMMISSIO\svc_briefcase
TEMPS-COMMISSIO\Domain Admins
COM-TEMP01\herb, if configured
```

- [ ] `svc_briefcase` is local administrator on both.
- [ ] `dot` is not local administrator.
- [ ] Local and domain `herb` remain distinct.
- [ ] No unintended service account is local administrator.

From Kali:

```bash
nmap -n -Pn -p 445,5985 10.77.10.20 10.77.10.30
```

Credential checks:

```bash
nxc winrm 10.77.10.20 10.77.10.30 \
  -d TEMPS-COMMISSIO \
  -u <LOW_PRIV_USER> \
  -p '<LOW_PRIV_PASSWORD>'

nxc winrm 10.77.10.20 10.77.10.30 \
  -d TEMPS-COMMISSIO \
  -u svc_briefcase \
  -p '<SVC_BRIEFCASE_PASSWORD>'
```

- [ ] SMB and WinRM are reachable on both.
- [ ] Low-privilege user is denied WinRM.
- [ ] `svc_briefcase` has administrative WinRM access.
- [ ] FIELD01 contains intended foothold/noise.
- [ ] TEMP01 contains intended privilege path.

## 7. Scheduled Task and Script

On `COM-TEMP01`:

```powershell
schtasks /query /tn BackupSync /v /fo list
Get-ScheduledTaskInfo -TaskName BackupSync
icacls C:\Scripts
icacls C:\Scripts\backup.ps1
```

- [ ] `BackupSync` exists.
- [ ] It runs as `TEMPS-COMMISSIO\svc_dispatch`.
- [ ] It executes `C:\Scripts\backup.ps1`.
- [ ] A local administrator can trigger it.
- [ ] Clean task result is `0`.
- [ ] `backup.ps1` is writable by local Administrators.
- [ ] Clean script contains no student payload.
- [ ] Temporary output files are absent.

Expected absent files:

```text
C:\Scripts\whoami-task.txt
C:\Scripts\adsi-result.txt
C:\Scripts\netgroup-result.txt
```

## 8. Delegated Control

Inspect:

```text
ADUC > View > Advanced Features
Infrastructure Operators > Properties > Security > Advanced
```

Expected:

```text
svc_dispatch: Full Control / GenericAll over Infrastructure Operators
```

- [ ] `svc_dispatch` can modify membership.
- [ ] `svc_dispatch` is not Domain Admin.
- [ ] `svc_dispatch` has no intended interactive/DC admin access.
- [ ] Delegated ACE survives reboot and SDProp cycles.

Protection state:

```powershell
Get-ADGroup "Infrastructure Operators" -Properties adminCount,MemberOf |
  Select-Object Name,adminCount,MemberOf
```

- [ ] `adminCount` is empty or not set.
- [ ] Group is not nested in Commission Admins.
- [ ] Group is not nested in Domain Admins.
- [ ] Group is not nested in Builtin Administrators.
- [ ] Group is not protected through another admin chain.

## 9. DCSync Rights

Inspect domain root security:

```text
temps-commission.local > Properties > Security > Advanced
```

Expected for `Infrastructure Operators`:

```text
Replicating Directory Changes
Replicating Directory Changes All
Replicating Directory Changes In Filtered Set
Applies to: This object only
```

- [ ] All three replication rights are allowed.
- [ ] Rights apply to the domain root.
- [ ] No unrelated low-privilege account has replication rights.
- [ ] Low-privilege user cannot DCSync before group membership.
- [ ] A member of `Infrastructure Operators` can DCSync.

Pre-exploitation test:

```bash
impacket-secretsdump \
  'TEMPS-COMMISSIO/<LOW_PRIV_USER>:<LOW_PRIV_PASSWORD>@10.77.10.10' \
  -just-dc-user krbtgt
```

- [ ] Expected result is replication access denied.

## 10. End-to-End Smoke Test

> [!important]
> Run only on a disposable validation snapshot and reset immediately.

- [ ] Capture intended NetNTLMv2 response.
- [ ] Recover intended low-privilege credential.
- [ ] Request and recover intended service credential.
- [ ] Obtain WinRM access to both workstations.
- [ ] Confirm FIELD01 is not the productive final path.
- [ ] Identify BackupSync and writable script.
- [ ] Execute controlled task payload as `svc_dispatch`.
- [ ] Add low-privilege user to `Infrastructure Operators`.
- [ ] Confirm DCSync succeeds only after membership change.
- [ ] Validate intended privileged hash through controlled pass-the-hash.
- [ ] Record evidence.
- [ ] Do not retain extracted credential material in the package.

## 11. Reset

On `COM-DC01`:

```powershell
Remove-ADGroupMember \
  -Identity "Infrastructure Operators" \
  -Members dot \
  -Confirm:$false
```

On `COM-TEMP01`:

- [ ] Restore clean `C:\Scripts\backup.ps1`.
- [ ] Remove `whoami-task.txt`.
- [ ] Remove `adsi-result.txt`.
- [ ] Remove `netgroup-result.txt`.

On Kali:

- [ ] Remove captured NetNTLMv2 material.
- [ ] Remove cracking output.
- [ ] Remove Kerberos tickets.
- [ ] Remove DCSync output and hashes.
- [ ] Reset BloodHound data where required.
- [ ] Remove history entries that disclose the path.

Do not remove:

```text
svc_dispatch delegated control
Infrastructure Operators replication rights
svc_briefcase SPN
Initial name-resolution trigger
```

## 12. Snapshots

Suggested:

```text
COM-DC01_TEMPS_READY
COM-TEMP01_BACKUPSYNC_READY
COM-FIELD01_FOOTHOLD_READY
KALI_TEMPS_TOOLING_READY
temps-commission-ad-lab-ready
```

- [ ] VMs were shut down cleanly.
- [ ] `dot` is not in `Infrastructure Operators`.
- [ ] `backup.ps1` is clean.
- [ ] Foothold, Kerberoast, WinRM, task, delegation, and DCSync paths remain.
- [ ] No extracted credentials or student artifacts remain.
- [ ] Domain trust remains valid after restore.

## 13. Acceptance

- [ ] Isolation passes.
- [ ] Domain, DNS, LDAPS, and shares pass.
- [ ] Initial capture path passes.
- [ ] Kerberoast path passes.
- [ ] Workstation access controls pass.
- [ ] Scheduled task and writable script pass.
- [ ] Delegated control passes.
- [ ] DCSync rights pass.
- [ ] Pre-exploitation DCSync is denied.
- [ ] Post-exploitation DCSync succeeds on validation snapshot.
- [ ] Full reset is complete.
- [ ] Lab approved for delivery.

### Notes

```text

```
