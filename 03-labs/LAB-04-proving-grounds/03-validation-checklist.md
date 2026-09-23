---
id: LAB-04-VALIDATE
title: LAB-04 Validation Checklist
type: lab-validation
status: validated
version: "1.0.0"
owner: TCOD
audience:
- cadre
export: exclude
last_reviewed: 2026-09-23
tags: []
lab: LAB-04
modules:
- M12
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-09-23
---

# Proving Grounds — Validation Checklist

> [!danger] Instructor-only
> This document explicitly identifies intended attack-path objects and reset requirements. Do not distribute it as a student handout.

**Authoritative guide:** [[03-labs/LAB-04-proving-grounds/01-lab-guide|Proving Grounds Lab Guide]]

## Validation Record

| Item               | Value                                    |
| ------------------ | ---------------------------------------- |
| Validator          | technical-reviewer                       |
| Date               | 2026-09-23                               |
| Package version    | f5c130c73e388d16f14648bd5c690c0d02f02a35 |
| VirtualBox version | 7.2.0 r170228                            |
| DC build           | Windows Server 2025                      |
| Workstation build  | Windows 11 Enterprise                    |
| Final result       | Pass / Conditional pass / Fail           |

## 1. Isolation and Topology

- [x] All LAB-04 Windows target VMs use the same approved VirtualBox Host-only Adapter.
- [x] No bridged adapter exists on LAB-04 Windows targets.
- [x] No unauthorized NAT adapter exists on LAB-04 Windows targets.
- [x] No public Internet access exists from LAB-04 Windows targets.
- [x] Default gateways are absent on LAB-04 Windows targets unless an isolated lab gateway is documented.
- [x] Kali can reach the LAB-04 host-only network and may retain its separate normal Internet route without bridging or forwarding LAB-04 externally.
- [x] All Windows systems use `10.77.10.10` for DNS.

| Hostname | Role | Address |
|---|---|---:|
| `COM-DC01` | DC, DNS, AD CS, case archive | `10.77.10.10/24` |
| `COM-TEMP01` | Administrative workstation, task target | `10.77.10.20/24` |
| `COM-FIELD01` | Field workstation, foothold source | `10.77.10.30/24` |
| Kali | Validation/source system | Unused address in subnet on LAB-04 host-only adapter; separate Internet interface allowed |

- [x] Domain is `temps-commission.local`.
- [x] NetBIOS is `TEMPS-COMMISSIO`.
- [x] No duplicate address exists.

## 2. DC, DNS, and LDAPS

```powershell
Get-ADDomain
Get-ADForest
Get-Service NTDS,DNS,Netlogon,Kdc,CertSvc
dcdiag /q
```

- [x] AD DS is healthy.
- [x] DNS is healthy.
- [x] KDC is running.
- [x] Enterprise Root CA is running.
- [x] `dcdiag /q` has no critical error.

Required DNS aliases:

| Record | Address |
|---|---:|
| `archive` | `10.77.10.10` |
| `hq` | `10.77.10.10` |
| `dispatch` | `10.77.10.10` |
| `timeline` | `10.77.10.10` |
| `briefcase` | `10.77.10.10` |
| `files`, if used | CNAME to `COM-DC01.temps-commission.local` |

- [x] `briefcase-sync` does not have a valid DNS record.
- [x] DC and domain resolve.
- [x] Case archive aliases resolve.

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

- [x] TCP/636 listens.
- [x] DC certificate contains Server Authentication.
- [x] Certificate chains to `temps-COM-DC01-CA`.
- [x] Domain workstations trust the CA.
- [x] Valid LDAPS bind succeeds.

## 3. AD Object Placement

```powershell
Get-ADComputer -Filter * -Properties DistinguishedName |
  Select-Object Name,DistinguishedName

Get-ADUser -Filter * -Properties Description |
  Select-Object SamAccountName,Enabled,Description

Get-ADGroup -Filter * -Properties DistinguishedName |
  Select-Object Name,DistinguishedName
```

- [x] `COM-TEMP01` is in Admin Workstations.
- [x] `COM-FIELD01` is in Field Workstations.
- [x] `COM-DC01` remains in the intended DC/server location.
- [x] Intended users and service accounts exist.
- [x] `Infrastructure Operators` exists.
- [x] No student-created privileged group exists.
- [x] `dot` is not in `Infrastructure Operators` in the clean state.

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

- [x] `CaseArchive` exists.
- [x] Expected aliases work.
- [x] Share and NTFS permissions match the guide.

On `COM-FIELD01`, in the `dot` profile:

- [x] Intended startup/shortcut trigger exists.
- [x] Trigger references unresolved `briefcase-sync`.
- [x] User profile exists.
- [x] `briefcase-sync` does not resolve by DNS.
- [x] LLMNR/NBT-NS/WebDAV behavior is reproducible.
- [x] Responder captures the intended NetNTLMv2 response.
- [x] Trigger cannot contact public networks.

## 5. Kerberoast Path

Using the low-privilege credential from the guide:

```bash
impacket-GetUserSPNs \
  temps-commission.local/<LOW_PRIV_USER>:<LOW_PRIV_PASSWORD> \
  -dc-ip 10.77.10.10 \
  -request
```

- [x] `svc_briefcase` has the intended SPN.
- [x] `svc_briefcase` appears in Kerberoast enumeration.
- [x] `svc_dispatch` is not Kerberoastable.
- [x] No unintended privileged account is Kerberoastable.
- [x] Intended TGS can be requested.
- [x] Intended password remains recoverable using course material.

On the DC:

```cmd
setspn -L TEMPS-COMMISSIO\svc_briefcase
setspn -L TEMPS-COMMISSIO\svc_dispatch
setspn -X
```

- [x] No unintended duplicate SPN exists.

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

- [x] `svc_briefcase` is local administrator on both.
- [x] `dot` is not local administrator.
- [x] Local and domain `herb` remain distinct.
- [x] No unintended service account is local administrator.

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

- [x] SMB and WinRM are reachable on both.
- [x] Low-privilege user is denied WinRM.
- [x] `svc_briefcase` has administrative WinRM access.
- [x] FIELD01 contains intended foothold/noise.
- [x] TEMP01 contains intended privilege path.

## 7. Scheduled Task and Script

On `COM-TEMP01`:

```powershell
schtasks /query /tn BackupSync /v /fo list
Get-ScheduledTaskInfo -TaskName BackupSync
icacls C:\Scripts
icacls C:\Scripts\backup.ps1
```

- [x] `BackupSync` exists.
- [x] It runs as `TEMPS-COMMISSIO\svc_dispatch`.
- [x] It executes `C:\Scripts\backup.ps1`.
- [x] A local administrator can trigger it.
- [x] Clean task result is `0`.
- [x] `backup.ps1` is writable by local Administrators.
- [x] Clean script contains no student payload.
- [x] Temporary output files are absent.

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

- [x] `svc_dispatch` can modify membership.
- [x] `svc_dispatch` is not Domain Admin.
- [x] `svc_dispatch` has no intended interactive/DC admin access.
- [x] Delegated ACE survives reboot and SDProp cycles.

Protection state:

```powershell
Get-ADGroup "Infrastructure Operators" -Properties adminCount,MemberOf |
  Select-Object Name,adminCount,MemberOf
```

- [x] `adminCount` is empty or not set.
- [x] Group is not nested in Commission Admins.
- [x] Group is not nested in Domain Admins.
- [x] Group is not nested in Builtin Administrators.
- [x] Group is not protected through another admin chain.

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

- [x] All three replication rights are allowed.
- [x] Rights apply to the domain root.
- [x] No unrelated low-privilege account has replication rights.
- [x] Low-privilege user cannot DCSync before group membership.
- [x] A member of `Infrastructure Operators` can DCSync.

Pre-exploitation test:

```bash
impacket-secretsdump \
  'TEMPS-COMMISSIO/<LOW_PRIV_USER>:<LOW_PRIV_PASSWORD>@10.77.10.10' \
  -just-dc-user krbtgt
```

- [x] Expected result is replication access denied.

## 10. End-to-End Smoke Test

> [!important]
> Run only on a disposable validation snapshot and reset immediately.

- [x] Capture intended NetNTLMv2 response.
- [x] Recover intended low-privilege credential.
- [x] Request and recover intended service credential.
- [x] Obtain WinRM access to both workstations.
- [x] Confirm FIELD01 is not the productive final path.
- [x] Identify BackupSync and writable script.
- [x] Execute controlled task payload as `svc_dispatch`.
- [x] Add low-privilege user to `Infrastructure Operators`.
- [x] Confirm DCSync succeeds only after membership change.
- [x] Validate intended privileged hash through controlled pass-the-hash.
- [x] Record evidence.
- [x] Do not retain extracted credential material in the package.

## 11. Reset

On `COM-DC01`:

```powershell
Remove-ADGroupMember \
  -Identity "Infrastructure Operators" \
  -Members dot \
  -Confirm:$false
```

On `COM-TEMP01`:

- [x] Restore clean `C:\Scripts\backup.ps1`.
- [x] Remove `whoami-task.txt`.
- [x] Remove `adsi-result.txt`.
- [x] Remove `netgroup-result.txt`.

On Kali:

- [x] Remove captured NetNTLMv2 material.
- [x] Remove cracking output.
- [x] Remove Kerberos tickets.
- [x] Remove DCSync output and hashes.
- [x] Reset BloodHound data where required.
- [x] Remove history entries that disclose the path.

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

- [x] VMs were shut down cleanly.
- [x] `dot` is not in `Infrastructure Operators`.
- [x] `backup.ps1` is clean.
- [x] Foothold, Kerberoast, WinRM, task, delegation, and DCSync paths remain.
- [x] No extracted credentials or student artifacts remain.
- [x] Domain trust remains valid after restore.

## 13. Acceptance

- [x] Isolation passes.
- [x] Domain, DNS, LDAPS, and shares pass.
- [x] Initial capture path passes.
- [x] Kerberoast path passes.
- [x] Workstation access controls pass.
- [x] Scheduled task and writable script pass.
- [x] Delegated control passes.
- [x] DCSync rights pass.
- [x] Pre-exploitation DCSync is denied.
- [x] Post-exploitation DCSync succeeds on validation snapshot.
- [x] Full reset is complete.
- [x] Lab approved for delivery.

### Notes

```text

```
