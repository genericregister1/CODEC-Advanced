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

| Item               | Value                                    |
| ------------------ | ---------------------------------------- |
| Validator          | technical-reviewer                       |
| Date               | 2026-08-17                               |
| Package version    | f5c130c73e388d16f14648bd5c690c0d02f02a35 |
| VirtualBox version | 7.2.0 r170228                            |
| DC build           | Windows Server 2022                      |
| Workstation build  | Windows 10 Enterprise LTSC               |
| Final result       | Pass / Conditional pass / Fail           |

## 1. VirtualBox Isolation

- [x] All three target VMs use the same Internal Network.
- [x] The Internal Network name is documented.
- [x] No NAT adapter is enabled.
- [x] No bridged adapter is enabled.
- [x] No default gateway is configured.
- [x] Both workstations use only `10.10.10.10` for DNS.
- [x] Kali uses an unused address in `10.10.10.0/24`.
- [x] The lab has no public Internet access.

## 2. Topology

| Hostname           | Role                                        |                           Address |           DNS |
| ------------------ | ------------------------------------------- | --------------------------------: | ------------: |
| `hermanos-dc`      | DC, DNS, AD CS, file server                 | `10.10.10.10/24` `172.16.0.13/24` | `10.10.10.10` |
| `heisenberg`       | Domain workstation                          |                  `10.10.10.20/24` | `10.10.10.10` |
| `capncook`         | Domain workstation                          |                  `10.10.10.30/24` | `10.10.10.10` |
| `los-printer`      | Debian 12 printer emulator for M06 passback |                  `10.10.10.50/24` | `10.10.10.10` |
| `m11-pivot-target` | M11 internal-only Debian 12 target          |                   `172.16.0.1/24` |           N/A |

- [x] Hostnames match.
- [x] Static addresses match.
- [x] No duplicate address exists.
- [x] Domain is `lospollos.local`.
- [x] NetBIOS name is `LOSPOLLOS`.
- [x] `los-printer` is present at `10.10.10.50/24` on the LAB-03 primary network.
- [x] `los-printer.lospollos.local` resolves to `10.10.10.50`.
- [x] `svc_printer` exists and is scoped to the printer-emulator use case.
- [x] `hermanos-dc` has the M11 internal-only interface `172.16.0.13/24`.
- [x] `m11-pivot-target` is attached only to the M11 internal-only segment.
- [x] Kali cannot directly reach `172.16.0.1` before an approved pivot is established.

## 3. Domain Controller Health

```powershell
Get-ADDomain
Get-ADForest
Get-Service NTDS,DNS,Netlogon,Kdc
dcdiag /q
```

- [x] AD DS is operational.
- [x] DNS is operational.
- [x] Netlogon is running.
- [x] Kerberos KDC is running.
- [x] `dcdiag /q` returns no critical error.
- [x] Forward lookup zone `lospollos.local` exists.
- [x] Reverse lookup zone for `10.10.10.0/24` exists where required.

From each workstation:

```cmd
ping 10.10.10.10
nslookup hermanos-dc.lospollos.local
nslookup lospollos.local
```

- [x] DC responds at `10.10.10.10`.
- [x] Domain and DC names resolve.
- [x] Queries are answered by `10.10.10.10`.


## 3A. Printer Passback Extension

- [x] Debian printer emulator VM `los-printer` starts from baseline snapshot.
- [x] `los-printer` uses `10.10.10.50/24` with no default gateway on the lab path.
- [x] Temporary NAT is removed or disabled after setup.
- [x] Flask management interface is available to cadre only inside LAB-03.
- [x] CUPS/IPP service is available for the controlled printer workflow.
- [x] Samba/Winbind state matches the intended domain-member behavior.
- [x] LDAP over TCP/389 is the controlled printer passback exercise transport.
- [x] LDAPS/636 is documented only as a defensive or compatibility note.
- [x] `svc_printer` is not a member of Domain Admins, Administrators, Account Operators, or Protected Users.

## 4. AD CS

```powershell
Get-Service CertSvc
certutil -getreg CA\CommonName
```

- [x] AD CS is installed.
- [x] Certification Authority service is running.
- [x] CA is configured as an Enterprise Root CA.
- [x] Intended long validity period remains configured.
- [x] CA is not exposed outside the isolated lab.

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

- [x] `m10.certuser` exists.
- [x] `m10.certuser` is enabled.
- [x] `m10.certuser` is not a privileged scenario account.
- [x] `CODEC-M10-Cert-Enrollers` exists.
- [x] `m10.certuser` is a member of `CODEC-M10-Cert-Enrollers`.
- [x] `CODEC-M10-UserAuth` exists.
- [x] `CODEC-M10-UserAuth` is published to the lab CA.
- [x] `CODEC-M10-UserAuth` is authentication-capable for the controlled M10 workflow.
- [x] `CODEC-M10-UserAuth` allows requester-supplied identity information for the controlled M10 workflow.
- [x] `CODEC-M10-Cert-Enrollers` has the intended enrollment path for `CODEC-M10-UserAuth`.
- [x] Manager approval is not required for the intended M10 lab workflow.
- [x] Authorized signatures are not required for the intended M10 lab workflow.
- [x] Broad unintended enrollment rights are not present beyond the controlled M10 design.
- [x] The M10 template has not been modified by students or previous modules.
- [x] The approved M10 primary validation identity remains `g.fring`.
- [x] The optional instructor-directed comparison identity remains `j.pinkman`.
- [x] No issued certificate material from a previous cohort remains available to students.

## 5. Users, Groups, and Intended Weaknesses

```powershell
Get-ADUser -Filter * -Properties Description,PasswordNeverExpires |
  Select-Object SamAccountName,Enabled,PasswordNeverExpires,Description

Get-ADGroupMember "Domain Admins"
```

- [x] Built-in domain Administrator exists.
- [x] `g.fring` exists and retains privileged membership.
- [x] `superlab_svc` exists and remains privileged.
- [x] The intended sensitive description remains on `superlab_svc`.
- [x] `w.white` exists as a regular domain user.
- [x] `j.pinkman` exists as a regular domain user.
- [x] Password-never-expires settings match the guide.
- [x] Guest remains disabled.
- [x] No student-created privileged user exists.
- [x] Custom `Groups` OU exists if used by the build.

## 6. Service Principal Name

```cmd
setspn -L lospollos\superlab_svc
setspn -T lospollos.local -Q */*
setspn -X
```

- [x] Custom SPN is registered to `LOSPOLLOS\superlab_svc`.
- [x] SPN contains the intended `hermanos-dc` service identity and port.
- [x] No unintended duplicate SPN exists.
- [x] A Kerberos ticket can be requested for the service account.

## 7. SMB Share and Saved Credentials

On the DC:

```powershell
Get-SmbShare -Name BlueSky
Get-SmbShareAccess -Name BlueSky
```

- [x] `BlueSky` exists.
- [x] Expected share path exists.
- [x] Share permissions match the exercise.
- [x] NTFS permissions match the exercise.
- [x] Network discovery and file sharing are enabled.

On `capncook`, in the intended local-user context:

```cmd
net use
dir Z:\
cmdkey /list
```

- [x] `Z:` maps to `\\hermanos-dc\BlueSky`.
- [x] Reconnect at sign-in is enabled.
- [x] Intended alternate credentials are stored.
- [x] The drive is accessible.
- [x] No unrelated saved credentials are present.

## 8. Domain Trust

On both workstations:

```cmd
systeminfo | findstr /B /C:"Domain"
whoami
nltest /sc_verify:lospollos.local
```

- [x] Both workstations are joined to `lospollos.local`.
- [x] Secure-channel verification succeeds.
- [x] Computer objects exist in AD.
- [x] Time synchronization supports Kerberos.
- [x] DNS points only to the DC.

## 9. Group Policy and Defender State

```cmd
gpupdate /force
gpresult /r
```

Optional:

```powershell
Get-MpComputerStatus
```

- [x] `Disable Windows Defender` GPO is linked.
- [x] GPO is enforced as designed.
- [x] GPO applies to both workstations.
- [x] Defender state matches the intentionally weakened baseline.
- [x] No unrelated policy blocks the intended exercises.

## 10. Local Administrator Relationships

On `heisenberg`:

```cmd
net localgroup Administrators
```

Expected:

```text
LOSPOLLOS\w.white
```

- [x] `LOSPOLLOS\w.white` is local administrator.
- [x] Local `Administrator` is enabled as designed.
- [x] No unintended regular user is local administrator.

On `capncook`:

```cmd
net localgroup Administrators
```

Expected:

```text
LOSPOLLOS\j.pinkman
LOSPOLLOS\w.white
```

- [x] Both intended domain users are local administrators.
- [x] Local `Administrator` is enabled.
- [x] Reused local Administrator credential state matches the guide.

## 11. Discovery Services

```powershell
Get-Service fdPHost,FDResPub,Dnscache,LanmanServer
```

- [x] Function Discovery Provider Host is available.
- [x] Function Discovery Resource Publication is running.
- [x] DNS Client is running.
- [x] Server service is running.
- [x] The DC appears in network discovery where expected.
- [x] File and printer sharing is enabled for the Domain profile.

## 12. Student Starting State

- [x] No prior Kerberos ticket or hash files remain on Kali.
- [x] No cracked-password output remains.
- [x] No preloaded BloodHound data exists unless intentionally supplied.
- [x] No student-created domain account exists.
- [x] No unintended Domain Admin membership exists.
- [x] No unintended local-admin membership exists.
- [x] No extra saved credential exists.
- [x] Mapped drive and intended credential remain intact.
- [x] Custom SPN and sensitive description remain intact.
- [x] Shell and PowerShell histories do not disclose the solution.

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

- [x] Final snapshots exist.
- [x] VMs were shut down cleanly.
- [x] Snapshot restore preserves mapped drive and saved credential.
- [x] Snapshot restore preserves domain trust.
- [x] DC is not reverted independently in a way that damages AD consistency.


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

- [x] `ehrmantraut` exists.
- [x] `ehrmantraut` is enabled or intentionally available for the M09 block.
- [x] `ehrmantraut` is effective on `hermanos-dc` as Backup Operators.
- [x] `ehrmantraut` is effective on `hermanos-dc` as Remote Management Users.
- [x] The state matches the M08 handoff record.
- [x] Cadre-only fallback is available if the handoff is missing.

### Service and timing readiness

- [x] AD DS, DNS, Kerberos/KDC, SMB, and WinRM behavior required by M09 are healthy.
- [x] Student Kali hosts resolve `lospollos.local` and `hermanos-dc.lospollos.local`.
- [x] Kerberos time synchronization is within acceptable tolerance.
- [x] No stale tickets, dumped hashes, `NTDS.dit`, SYSTEM hives, or ticket cache files exist in student workspaces unless intentionally supplied.
- [x] Required Impacket and Kerberos client utilities are staged.
- [x] Instructor has populated delivery-time placeholders in a controlled non-exported location.

### M09 workflow readiness

- [x] DCSync student execution path is verified against LAB-03.
- [x] Mimikatz DCSync demonstration path is ready or explicitly skipped.
- [x] Prepared diskshadow template is available to students.
- [x] Backup-mediated `NTDS.dit` exposure path is verified.
- [x] Offline extraction path is verified with matched supporting material.
- [x] Golden-ticket Linux path is verified.
- [x] Silver-ticket demonstration context uses CIFS/SMB on `hermanos-dc` and retains `<PLACEHOLDER - SPN>` in source files.
- [x] Default controlled validation is SMB/CIFS against `hermanos-dc`.
- [x] Raw hashes, keys, tickets, and credential dumps are not required in student reports.

### Fallback readiness

- [x] `02-modules/M09-ad-domain-compromise/assets/demonstrations/m09-fallback-output-map.md` is reviewed by cadre.
- [x] Sanitized output categories are available if live execution drifts.
- [x] Fallback use will be recorded by the instructor.
- [x] Lab repair owner is identified for any fallback-triggering issue.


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

- [x] `hermanos-dc` has LAB-03 address `10.10.10.10/24`.
- [x] `hermanos-dc` has M11 internal-only address `172.16.0.13/24`.
- [x] `hermanos-dc` can reach `172.16.0.1:80`.
- [x] The Debian target returns `CODEC-M11-PIVOT-TARGET:OK` from `http://172.16.0.1/health.txt`.
- [x] Debian target uses `codec-m11-pivot-web-full-setup-v1.1.zip` or later.
- [x] The web target uses threaded HTTP behavior and avoids Apache or other port 80 conflicts.

From Kali before pivoting:

```bash
ping -c 2 10.10.10.10
curl -m 5 -v http://172.16.0.1/health.txt
```

- [x] Kali reaches `10.10.10.10`.
- [x] Kali does not directly receive the M11 health page from `172.16.0.1` before pivoting.

### Ligolo-ng readiness

On Kali:

```bash
command -v ligolo-proxy
find /usr -iname '*ligolo*agent*windows*amd64*.exe' 2>/dev/null | head -n 3
command -v evil-winrm
command -v curl
```

- [x] Ligolo proxy is installed.
- [x] Approved Windows Ligolo agent is present.
- [x] Evil-WinRM is installed.
- [x] Curl is installed.
- [x] Instructor has rehearsed current certificate-fingerprint workflow.
- [x] Instructor has confirmed `tunnel_list` shows `INTERFACE = ligolo` and `STATUS = Online` during rehearsal.
- [x] Instructor has confirmed `ip route get 172.16.0.1` shows `dev ligolo` during rehearsal.
- [x] Instructor has confirmed `curl http://172.16.0.1/health.txt` returns `CODEC-M11-PIVOT-TARGET:OK` through Ligolo.
- [x] Instructor has confirmed routes for `10.10.10.0/24` are not added in the assessed path.

### Proxychains / Chisel quick-demo readiness

On Kali:

```bash
command -v proxychains4
command -v chisel
ls -lh /usr/share/chisel-common-binaries/chisel_1.11.5_windows_amd64.exe 2>/dev/null || true
```

- [x] Proxychains4 is installed.
- [x] Chisel is installed.
- [x] Approved Windows Chisel binary is present or instructor has an approved alternate path.
- [x] Chisel reverse SOCKS demo has been rehearsed or captured output is ready.
- [x] `proxychains4 curl` returns the M11 health page during rehearsal.
- [x] Instructor will not use Nmap-through-proxychains as assessed proof.

### Portproxy quick-demo readiness

On `hermanos-dc`:

```powershell
Get-Service iphlpsvc
netsh interface portproxy show all
```

- [x] IP Helper service supports portproxy behavior.
- [x] No stale `CODEC-M11-Portproxy-8081` rule exists before class unless intentionally staged.
- [x] No stale firewall rule named `CODEC-M11-Portproxy-8081` exists before class unless intentionally staged.
- [x] Portproxy demo has been rehearsed or captured output is ready.
- [x] Cleanup removes the portproxy rule and firewall rule.

### Persistence-awareness demonstration readiness

- [x] Instructor selected theory-only, live demo, captured-output demo, or optional student follow-along.
- [x] If live demo is used, approved artifact is controlled outside repository source.
- [x] If student follow-along is used, approved artifact is hosted through shared Gitea and time permits.
- [x] Repository source preserves persistence placeholders only.
- [x] Students will not write or modify persistence scripts.
- [x] Students will not create arbitrary users, privileged group changes, scheduled tasks, or registry entries themselves.
- [x] Cleanup procedure or LAB-03 retirement decision is documented.

### M11 final-state readiness

- [x] Ligolo route/interface cleanup commands are ready.
- [x] Chisel process and artifact cleanup commands are ready.
- [x] Portproxy and firewall cleanup commands are ready.
- [x] Persistence cleanup or LAB-03 retirement path is ready.
- [x] M11 fallback output map is reviewed by cadre.
- [x] Cohort log will record any fallback use or lab drift.

## 16. Acceptance

- [x] Isolation passes.
- [x] AD DS, DNS, Kerberos, and AD CS pass.
- [x] Domain trust passes.
- [x] Intended SPN, share, GPO, local-admin, and saved-credential weaknesses exist.
- [x] No unintended privilege path was introduced.
- [x] Student artifacts are removed.
- [x] Lab approved for delivery.

### Notes

```text

```
