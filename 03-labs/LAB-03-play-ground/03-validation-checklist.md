---
id: LAB-03-VALIDATE
title: LAB-03 Validation Checklist
type: lab-validation
status: validated
version: "1.0.0"
owner: TCOD
audience:
- cadre
export: exclude
last_reviewed: 2026-08-12
tags: [active-directory, lab-03, validation, pivoting]
lab: LAB-03
modules:
- M06
- M07
- M08
- M09
- M10
- M11
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-17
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

| Hostname           | Role                                        |                           Address |           DNS |
| ------------------ | ------------------------------------------- | --------------------------------: | ------------: |
| `hermanos-dc`      | DC, DNS, AD CS, file server                 | `10.10.10.10/24` `172.16.0.13/24` | `10.10.10.10` |
| `heisenberg`       | Domain workstation                          |                  `10.10.10.20/24` | `10.10.10.10` |
| `capncook`         | Domain workstation                          |                  `10.10.10.30/24` | `10.10.10.10` |
| `los-printer`      | Debian 12 printer emulator for M06 passback |                  `10.10.10.50/24` | `10.10.10.10` |
| `m11-pivot-target` | M11 internal-only Debian 12 target          |                   `172.16.0.1/24` |           N/A |

- [ ] Hostnames match.
- [ ] Static addresses match.
- [ ] No duplicate address exists.
- [ ] Domain is `lospollos.local`.
- [ ] NetBIOS name is `LOSPOLLOS`.
- [ ] `los-printer` is present at `10.10.10.50/24` on the LAB-03 primary network.
- [ ] `los-printer.lospollos.local` resolves to `10.10.10.50`.
- [ ] `svc_printer` exists and is scoped to the printer-emulator use case.
- [ ] `hermanos-dc` has the M11 internal-only interface `172.16.0.13/24`.
- [ ] `m11-pivot-target` is attached only to the M11 internal-only segment.
- [ ] Kali cannot directly reach `172.16.0.1` before an approved pivot is established.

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


## 3A. Printer Passback Extension

- [ ] Debian printer emulator VM `los-printer` starts from baseline snapshot.
- [ ] `los-printer` uses `10.10.10.50/24` with no default gateway on the lab path.
- [ ] Temporary NAT is removed or disabled after setup.
- [ ] Flask management interface is available to cadre only inside LAB-03.
- [ ] CUPS/IPP service is available for the controlled printer workflow.
- [ ] Samba/Winbind state matches the intended domain-member behavior.
- [ ] LDAP over TCP/389 is the controlled printer passback exercise transport.
- [ ] LDAPS/636 is documented only as a defensive or compatibility note.
- [ ] `svc_printer` is not a member of Domain Admins, Administrators, Account Operators, or Protected Users.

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


## 15. M11 Pivoting and Persistence Preflight

> [!danger] Cadre-only M11 controls
> This section validates the LAB-03 state required for M11 pivoting and persistence-awareness instruction. It does not authorize broad scanning, credential dumping, AD CS reuse, relay, stealth, evasion, unrestricted lateral movement, or unrestricted persistence.

### Internal-only target state

On `hermanos-dc`:

```powershell
ipconfig
Test-NetConnection 172.16.0.1 -Port 80
curl.exe -v http://172.16.0.1/health.txt
```

- [ ] `hermanos-dc` has LAB-03 address `10.10.10.10/24`.
- [ ] `hermanos-dc` has M11 internal-only address `172.16.0.13/24`.
- [ ] `hermanos-dc` can reach `172.16.0.1:80`.
- [ ] The Debian target returns `CODEC-M11-PIVOT-TARGET:OK` from `http://172.16.0.1/health.txt`.
- [ ] Debian target uses `codec-m11-pivot-web-full-setup-v1.1.zip` or later.
- [ ] The web target uses threaded HTTP behavior and avoids Apache or other port 80 conflicts.

From Kali before pivoting:

```bash
ping -c 2 10.10.10.10
curl -m 5 -v http://172.16.0.1/health.txt
```

- [ ] Kali reaches `10.10.10.10`.
- [ ] Kali does not directly receive the M11 health page from `172.16.0.1` before pivoting.

### Ligolo-ng readiness

On Kali:

```bash
command -v ligolo-proxy
find /usr -iname '*ligolo*agent*windows*amd64*.exe' 2>/dev/null | head -n 3
command -v evil-winrm
command -v curl
```

- [ ] Ligolo proxy is installed.
- [ ] Approved Windows Ligolo agent is present.
- [ ] Evil-WinRM is installed.
- [ ] Curl is installed.
- [ ] Instructor has rehearsed current certificate-fingerprint workflow.
- [ ] Instructor has confirmed `tunnel_list` shows `INTERFACE = ligolo` and `STATUS = Online` during rehearsal.
- [ ] Instructor has confirmed `ip route get 172.16.0.1` shows `dev ligolo` during rehearsal.
- [ ] Instructor has confirmed `curl http://172.16.0.1/health.txt` returns `CODEC-M11-PIVOT-TARGET:OK` through Ligolo.
- [ ] Instructor has confirmed routes for `10.10.10.0/24` are not added in the assessed path.

### Proxychains / Chisel quick-demo readiness

On Kali:

```bash
command -v proxychains4
command -v chisel
ls -lh /usr/share/chisel-common-binaries/chisel_1.11.5_windows_amd64.exe 2>/dev/null || true
```

- [ ] Proxychains4 is installed.
- [ ] Chisel is installed.
- [ ] Approved Windows Chisel binary is present or instructor has an approved alternate path.
- [ ] Chisel reverse SOCKS demo has been rehearsed or captured output is ready.
- [ ] `proxychains4 curl` returns the M11 health page during rehearsal.
- [ ] Instructor will not use Nmap-through-proxychains as assessed proof.

### Portproxy quick-demo readiness

On `hermanos-dc`:

```powershell
Get-Service iphlpsvc
netsh interface portproxy show all
```

- [ ] IP Helper service supports portproxy behavior.
- [ ] No stale `CODEC-M11-Portproxy-8081` rule exists before class unless intentionally staged.
- [ ] No stale firewall rule named `CODEC-M11-Portproxy-8081` exists before class unless intentionally staged.
- [ ] Portproxy demo has been rehearsed or captured output is ready.
- [ ] Cleanup removes the portproxy rule and firewall rule.

### Persistence-awareness demonstration readiness

- [ ] Instructor selected theory-only, live demo, captured-output demo, or optional student follow-along.
- [ ] If live demo is used, approved artifact is controlled outside repository source.
- [ ] If student follow-along is used, approved artifact is hosted through shared Gitea and time permits.
- [ ] Repository source preserves persistence placeholders only.
- [ ] Students will not write or modify persistence scripts.
- [ ] Students will not create arbitrary users, privileged group changes, scheduled tasks, or registry entries themselves.
- [ ] Cleanup procedure or LAB-03 retirement decision is documented.

### M11 final-state readiness

- [ ] Ligolo route/interface cleanup commands are ready.
- [ ] Chisel process and artifact cleanup commands are ready.
- [ ] Portproxy and firewall cleanup commands are ready.
- [ ] Persistence cleanup or LAB-03 retirement path is ready.
- [ ] M11 fallback output map is reviewed by cadre.
- [ ] Cohort log will record any fallback use or lab drift.

## 16. Acceptance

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
