---
id: LAB-03-VALIDATE
title: LAB-03 Validation Checklist
type: lab-validation
status: in-review
version: "0.9.0"
owner: course-owner
audience:
- cadre
export: exclude
last_reviewed: '2026-07-31'
tags: []
lab: LAB-03
modules:
- M06
- M07
- M08
- M09
- M10
- M11
---

# Play Ground — Validation Checklist

> [!danger] Instructor-only
> This document explicitly identifies intended attack-path objects and reset requirements. Do not distribute it as a student handout.

**Authoritative guide:** [[03-labs/LAB-03-play-ground/01-lab-guide|Play Ground Lab Guide]]

## Validation Record

| Item | Value |
|---|---|
| Validator |  |
| Date |  |
| Package version |  |
| VirtualBox version |  |
| DC build | Windows Server 2022 |
| Workstation build | Windows 10 Enterprise LTSC |
| Final result | Pass / Conditional pass / Fail |

## 1. VirtualBox Isolation

- [ ] All three target VMs use the same Internal Network.
- [ ] The Internal Network name is documented.
- [ ] No NAT adapter is enabled.
- [ ] No bridged adapter is enabled.
- [ ] No default gateway is configured.
- [ ] Both workstations use only `10.10.10.10` for DNS.
- [ ] Kali uses an unused address in `10.10.10.0/24`.
- [ ] The lab has no public Internet access.

## 2. Topology

| Hostname | Role | Address | DNS |
|---|---|---:|---:|
| `hermanos-dc` | DC, DNS, AD CS, file server | `10.10.10.10/24` | `10.10.10.10` |
| `heisenberg` | Domain workstation | `10.10.10.20/24` | `10.10.10.10` |
| `capncook` | Domain workstation | `10.10.10.30/24` | `10.10.10.10` |

- [ ] Hostnames match.
- [ ] Static addresses match.
- [ ] No duplicate address exists.
- [ ] Domain is `lospollos.local`.
- [ ] NetBIOS name is `LOSPOLLOS`.

## 3. Domain Controller Health

```powershell
Get-ADDomain
Get-ADForest
Get-Service NTDS,DNS,Netlogon,Kdc
dcdiag /q
```

- [ ] AD DS is operational.
- [ ] DNS is operational.
- [ ] Netlogon is running.
- [ ] Kerberos KDC is running.
- [ ] `dcdiag /q` returns no critical error.
- [ ] Forward lookup zone `lospollos.local` exists.
- [ ] Reverse lookup zone for `10.10.10.0/24` exists where required.

From each workstation:

```cmd
ping 10.10.10.10
nslookup hermanos-dc.lospollos.local
nslookup lospollos.local
```

- [ ] DC responds at `10.10.10.10`.
- [ ] Domain and DC names resolve.
- [ ] Queries are answered by `10.10.10.10`.

## 4. AD CS

```powershell
Get-Service CertSvc
certutil -getreg CA\CommonName
```

- [ ] AD CS is installed.
- [ ] Certification Authority service is running.
- [ ] CA is configured as an Enterprise Root CA.
- [ ] Intended long validity period remains configured.
- [ ] CA is not exposed outside the isolated lab.

### M10 AD CS ESC1 Course-Control Objects

> [!warning]
> These objects are intentionally present for M10 but must not be introduced to students before the M10 block.

```powershell
Get-ADUser m10.certuser -Properties Enabled,MemberOf,Description
Get-ADGroup "CODEC-M10-Cert-Enrollers"
Get-ADGroupMember "CODEC-M10-Cert-Enrollers"
certutil -template CODEC-M10-UserAuth
certutil -catemplates
```

- [ ] `m10.certuser` exists.
- [ ] `m10.certuser` is enabled.
- [ ] `m10.certuser` is not a privileged scenario account.
- [ ] `CODEC-M10-Cert-Enrollers` exists.
- [ ] `m10.certuser` is a member of `CODEC-M10-Cert-Enrollers`.
- [ ] `CODEC-M10-UserAuth` exists.
- [ ] `CODEC-M10-UserAuth` is published to the lab CA.
- [ ] `CODEC-M10-UserAuth` is authentication-capable for the controlled M10 workflow.
- [ ] `CODEC-M10-UserAuth` allows requester-supplied identity information for the controlled M10 workflow.
- [ ] `CODEC-M10-Cert-Enrollers` has the intended enrollment path for `CODEC-M10-UserAuth`.
- [ ] Manager approval is not required for the intended M10 lab workflow.
- [ ] Authorized signatures are not required for the intended M10 lab workflow.
- [ ] Broad unintended enrollment rights are not present beyond the controlled M10 design.
- [ ] The M10 template has not been modified by students or previous modules.
- [ ] The approved M10 primary validation identity remains `g.fring`.
- [ ] The optional instructor-directed comparison identity remains `j.pinkman`.
- [ ] No issued certificate material from a previous cohort remains available to students.

## 5. Users, Groups, and Intended Weaknesses

```powershell
Get-ADUser -Filter * -Properties Description,PasswordNeverExpires |
  Select-Object SamAccountName,Enabled,PasswordNeverExpires,Description

Get-ADGroupMember "Domain Admins"
```

- [ ] Built-in domain Administrator exists.
- [ ] `g.fring` exists and retains privileged membership.
- [ ] `superlab_svc` exists and remains privileged.
- [ ] The intended sensitive description remains on `superlab_svc`.
- [ ] `w.white` exists as a regular domain user.
- [ ] `j.pinkman` exists as a regular domain user.
- [ ] Password-never-expires settings match the guide.
- [ ] Guest remains disabled.
- [ ] No student-created privileged user exists.
- [ ] Custom `Groups` OU exists if used by the build.

## 6. Service Principal Name

```cmd
setspn -L lospollos\superlab_svc
setspn -T lospollos.local -Q */*
setspn -X
```

- [ ] Custom SPN is registered to `LOSPOLLOS\superlab_svc`.
- [ ] SPN contains the intended `hermanos-dc` service identity and port.
- [ ] No unintended duplicate SPN exists.
- [ ] A Kerberos ticket can be requested for the service account.

## 7. SMB Share and Saved Credentials

On the DC:

```powershell
Get-SmbShare -Name BlueSky
Get-SmbShareAccess -Name BlueSky
```

- [ ] `BlueSky` exists.
- [ ] Expected share path exists.
- [ ] Share permissions match the exercise.
- [ ] NTFS permissions match the exercise.
- [ ] Network discovery and file sharing are enabled.

On `capncook`, in the intended local-user context:

```cmd
net use
dir Z:\
cmdkey /list
```

- [ ] `Z:` maps to `\\hermanos-dc\BlueSky`.
- [ ] Reconnect at sign-in is enabled.
- [ ] Intended alternate credentials are stored.
- [ ] The drive is accessible.
- [ ] No unrelated saved credentials are present.

## 8. Domain Trust

On both workstations:

```cmd
systeminfo | findstr /B /C:"Domain"
whoami
nltest /sc_verify:lospollos.local
```

- [ ] Both workstations are joined to `lospollos.local`.
- [ ] Secure-channel verification succeeds.
- [ ] Computer objects exist in AD.
- [ ] Time synchronization supports Kerberos.
- [ ] DNS points only to the DC.

## 9. Group Policy and Defender State

```cmd
gpupdate /force
gpresult /r
```

Optional:

```powershell
Get-MpComputerStatus
```

- [ ] `Disable Windows Defender` GPO is linked.
- [ ] GPO is enforced as designed.
- [ ] GPO applies to both workstations.
- [ ] Defender state matches the intentionally weakened baseline.
- [ ] No unrelated policy blocks the intended exercises.

## 10. Local Administrator Relationships

On `heisenberg`:

```cmd
net localgroup Administrators
```

Expected:

```text
LOSPOLLOS\w.white
```

- [ ] `LOSPOLLOS\w.white` is local administrator.
- [ ] Local `Administrator` is enabled as designed.
- [ ] No unintended regular user is local administrator.

On `capncook`:

```cmd
net localgroup Administrators
```

Expected:

```text
LOSPOLLOS\j.pinkman
LOSPOLLOS\w.white
```

- [ ] Both intended domain users are local administrators.
- [ ] Local `Administrator` is enabled.
- [ ] Reused local Administrator credential state matches the guide.

## 11. Discovery Services

```powershell
Get-Service fdPHost,FDResPub,Dnscache,LanmanServer
```

- [ ] Function Discovery Provider Host is available.
- [ ] Function Discovery Resource Publication is running.
- [ ] DNS Client is running.
- [ ] Server service is running.
- [ ] The DC appears in network discovery where expected.
- [ ] File and printer sharing is enabled for the Domain profile.

## 12. Student Starting State

- [ ] No prior Kerberos ticket or hash files remain on Kali.
- [ ] No cracked-password output remains.
- [ ] No preloaded BloodHound data exists unless intentionally supplied.
- [ ] No student-created domain account exists.
- [ ] No unintended Domain Admin membership exists.
- [ ] No unintended local-admin membership exists.
- [ ] No extra saved credential exists.
- [ ] Mapped drive and intended credential remain intact.
- [ ] Custom SPN and sensitive description remain intact.
- [ ] Shell and PowerShell histories do not disclose the solution.

## 13. Snapshots

Suggested sequence:

```text
1. Clean OS installation
2. DC promoted and DNS working
3. AD CS installed
4. Users, groups, share, and SPN configured
5. Workstations joined
6. Vulnerable policies and credentials configured
7. lospollos-ad-lab-ready
```

- [ ] Final snapshots exist.
- [ ] VMs were shut down cleanly.
- [ ] Snapshot restore preserves mapped drive and saved credential.
- [ ] Snapshot restore preserves domain trust.
- [ ] DC is not reverted independently in a way that damages AD consistency.


## 14. M09 Domain Compromise Preflight

> [!danger] Cadre-only M09 controls
> This section validates the LAB-03 state required for M09 domain-compromise instruction. It does not authorize persistence, pivoting, AD CS compromise, recovery, evasion, or activity outside the assigned lab.

### M08 handoff state

On `hermanos-dc`, verify `ehrmantraut` effective membership:

```powershell
Get-ADUser ehrmantraut -Properties Enabled,MemberOf
Get-ADGroupMember "Backup Operators"
Get-ADGroupMember "Remote Management Users"
```

- [ ] `ehrmantraut` exists.
- [ ] `ehrmantraut` is enabled or intentionally available for the M09 block.
- [ ] `ehrmantraut` is effective on `hermanos-dc` as Backup Operators.
- [ ] `ehrmantraut` is effective on `hermanos-dc` as Remote Management Users.
- [ ] The state matches the M08 handoff record.
- [ ] Cadre-only fallback is available if the handoff is missing.

### Service and timing readiness

- [ ] AD DS, DNS, Kerberos/KDC, SMB, and WinRM behavior required by M09 are healthy.
- [ ] Student Kali hosts resolve `lospollos.local` and `hermanos-dc.lospollos.local`.
- [ ] Kerberos time synchronization is within acceptable tolerance.
- [ ] No stale tickets, dumped hashes, `NTDS.dit`, SYSTEM hives, or ticket cache files exist in student workspaces unless intentionally supplied.
- [ ] Required Impacket and Kerberos client utilities are staged.
- [ ] Instructor has populated delivery-time placeholders in a controlled non-exported location.

### M09 workflow readiness

- [ ] DCSync student execution path is verified against LAB-03.
- [ ] Mimikatz DCSync demonstration path is ready or explicitly skipped.
- [ ] Prepared diskshadow template is available to students.
- [ ] Backup-mediated `NTDS.dit` exposure path is verified.
- [ ] Offline extraction path is verified with matched supporting material.
- [ ] Golden-ticket Linux path is verified.
- [ ] Silver-ticket demonstration context uses CIFS/SMB on `hermanos-dc` and retains `<PLACEHOLDER - SPN>` in source files.
- [ ] Default controlled validation is SMB/CIFS against `hermanos-dc`.
- [ ] Raw hashes, keys, tickets, and credential dumps are not required in student reports.

### Fallback readiness

- [ ] `02-modules/M09-ad-domain-compromise/assets/demonstrations/m09-fallback-output-map.md` is reviewed by cadre.
- [ ] Sanitized output categories are available if live execution drifts.
- [ ] Fallback use will be recorded by the instructor.
- [ ] Lab repair owner is identified for any fallback-triggering issue.

## 15. Acceptance

- [ ] Isolation passes.
- [ ] AD DS, DNS, Kerberos, and AD CS pass.
- [ ] Domain trust passes.
- [ ] Intended SPN, share, GPO, local-admin, and saved-credential weaknesses exist.
- [ ] No unintended privilege path was introduced.
- [ ] Student artifacts are removed.
- [ ] Lab approved for delivery.

### Notes

```text

```
