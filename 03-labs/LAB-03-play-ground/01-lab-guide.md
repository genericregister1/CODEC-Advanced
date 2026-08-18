---
id: LAB-03-GUIDE
title: LAB-03 Lab Guide
type: lab-guide
status: validated
version: "1.0.0"
owner: TCOD
audience:
- cadre
export: exclude
last_reviewed: 2026-08-12
tags: [active-directory, lab-03, pivoting, persistence-awareness]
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
# Los Pollos Hermanos - Introduction to AD penetration testing lab

> **Purpose:** Isolated Active Directory lab for authorized security testing and training. Introduction to AD penetration testing.
>
> **Network isolation:** Run the LAB-03 AD systems on the approved isolated VirtualBox network with no Internet access. M11 adds a separate internal-only pivot segment between `hermanos-dc` and the Debian validation target. Do not reuse these credentials outside the lab.

---

## 1. Lab Overview

### Network

| Item                    | Value                               |
| ----------------------- | ----------------------------------- |
| Hypervisor              | Oracle VirtualBox on Kali Linux     |
| VirtualBox network type | Host-only Adapter                   |
| Host-only interface     | `vboxnet3`                          |
| Network                 | `10.10.10.0/24`                     |
| Netmask                 | `255.255.255.0`                     |
| Default gateway         | None                                |
| DNS server              | `10.10.10.10`                       |
| DHCP                    | Disabled                            |
| Attacker machine        | Kali Linux on same isolated network |

### Domain

| Item                    | Value             |
| ----------------------- | ----------------- |
| Active Directory domain | `lospollos.local` |
| NetBIOS domain name     | `LOSPOLLOS`       |

### Virtual Machines

| Hostname           | Operating system           | Role                                       |                      IPv4 address |           DNS | Gateway |
| ------------------ | -------------------------- | ------------------------------------------ | --------------------------------: | ------------: | ------- |
| `hermanos-dc`      | Windows Server 2022        | Domain Controller, DNS, AD CS, file server | `10.10.10.10/24` `172.16.0.13/24` | `10.10.10.10` | None    |
| `heisenberg`       | Windows 10 Enterprise LTSC | Domain workstation                         |                  `10.10.10.20/24` | `10.10.10.10` | None    |
| `capncook`         | Windows 10 Enterprise LTSC | Domain workstation                         |                  `10.10.10.30/24` | `10.10.10.10` | None    |
| `los-printer`      | Debian 12                  | Domain printer server emulation            |                  `10.10.10.50/24` | `10.10.10.10` | None    |
| `m11-pivot-target` | Debian 12                  | M11 internal-only pivot validation target  |                   `172.16.0.1/24` |           N/A | None    |

### M11 Internal-Only Pivot Segment

M11 requires an additional internal-only segment used only for controlled pivoting instruction:

| Item | Value |
|---|---|
| Segment purpose | M11 pivoting and reachability validation only |
| `hermanos-dc` M11-side address | `172.16.0.13/24` |
| Debian M11 target address | `172.16.0.1/24` |
| Approved validation URL | `http://172.16.0.1/health.txt` |
| Expected validation response | `CODEC-M11-PIVOT-TARGET:OK` |
| Required target package | `codec-m11-pivot-web-full-setup-v1.1.zip` or later |

Expected M11 starting condition:

```text
Kali can reach hermanos-dc.
hermanos-dc can reach the Debian target.
Kali cannot directly reach the Debian target.
```

The Debian web target must be the fixed threaded version. The v1.1 package uses HTTP/1.0 / connection-close behavior and avoids port 80 conflicts such as Apache.


---

## 2. Credential Inventory

### Domain Accounts

| Account                   | Display name / purpose        | Password                            | Privileges          | Password never expires |
| ------------------------- | ----------------------------- | ----------------------------------- | ------------------- | ---------------------- |
| `LOSPOLLOS\Administrator` | Built-in domain administrator | `P@$$w0rd!`                         | Domain Admin        | Not specified          |
| `LOSPOLLOS\g.fring`       | Gustavo Fring                 | `20.YouWillNotCrackThisPassword.26` | Domain Admin        | Yes                    |
| `LOSPOLLOS\superlab_svc`  | Service account               | `MYpassword123#`                    | Domain Admin        | Yes                    |
| `LOSPOLLOS\w.white`       | Walter White                  | `Password1`                         | Regular domain user | Yes                    |
| `LOSPOLLOS\j.pinkman`     | Jesse Pinkman                 | `Password2`                         | Regular domain user | Yes                    |


### Local Accounts

| Machine | Account | Password | Notes |
|---|---|---|---|
| `hermanos-dc` | Local `Administrator` during initial server setup | `P@$$w0rd!` | Becomes the domain Administrator account after domain promotion |
| `heisenberg` | `w.white` | `Password1` | Local account created during Windows installation |
| `heisenberg` | Local `Administrator` | `Password1!` | Enabled after domain join |
| `capncook` | `j.pinkman` | `Password1` | Local account created during Windows installation |
| `capncook` | Local `Administrator` | `Password1!` | Enabled after domain join |

### DSRM Credential

| Purpose | Password |
|---|---|
| Directory Services Restore Mode | `P@$$w0rd!` |

---

## 3. VirtualBox Network Configuration

1. Create or select an **Internal Network** in VirtualBox.
2. Attach all three VMs to the same Internal Network.
3. Do not attach a NAT or bridged adapter.
4. Configure static IPv4 addresses according to the topology table.
5. Set the DNS server on every machine to `10.10.10.10`.
6. Leave the default gateway blank.

Suggested internal network name:

```text
lospollos-lab
```

---

# Part I — Domain Controller

## 4. Install and Prepare `hermanos-dc`

### Initial Windows Server Setup

1. Install Windows Server 2022.
2. Set the local Administrator password:

```text
P@$$w0rd!
```

3. Install VirtualBox Guest Additions.
4. Configure the network adapter:

```text
IPv4 address: 10.10.10.10
Subnet mask:  255.255.255.0
Default gateway: blank
Preferred DNS: 10.10.10.10
```

5. Rename the computer:

```text
hermanos-dc
```

6. Reboot if prompted.

---

## 5. Install Active Directory Domain Services, DNS and NET framework 3.5

1. Open **Server Manager**.
2. Select **Add Roles and Features**.
3. Choose **Role-based or feature-based installation**.
4. Select the local server.
5. Install:
   - **Active Directory Domain Services**
   - **DNS Server**
   - **NET framework 3.5**
1. Complete the installation.
2. In Server Manager, click the notification flag.
3. Select **Promote this server to a domain controller**.
4. Choose **Add a new forest**.
5. Set the root domain name:

```text
lospollos.local
```

11. Set the DSRM password:

```text
P@$$w0rd!
```

12. Accept the remaining defaults and install.
13. Allow the server to reboot.
14. Log in using:

```text
Username: Administrator
Password: P@$$w0rd!
```

The fully qualified account name is:

```text
LOSPOLLOS\Administrator
```

---

## 6. Install Active Directory Certificate Services

1. Open **Server Manager**.
2. Select **Add Roles and Features**.
3. Install **Active Directory Certificate Services**.
4. After installation, click the notification flag.
5. Select **Configure Active Directory Certificate Services**.
6. Select the **Certification Authority** role service.
7. Configure the CA as:
   - Enterprise CA
   - Root CA
   - Create a new private key
   - SHA-256
   - Validity period: 99 years
8. Complete the configuration.
9. Reboot the server.

---

## 7. Configure DNS

### Verify the Forward Lookup Zone

1. Open **Server Manager → Tools → DNS**.
2. Expand the server.
3. Confirm that the `lospollos.local` forward lookup zone exists.

### Create a Reverse Lookup Zone

1. Right-click **Reverse Lookup Zones**.
2. Select **New Zone**.
3. Create an IPv4 reverse lookup zone.
4. Use the network ID:

```text
10.10.10
```

The resulting reverse zone should correspond to:

```text
10.10.10.0/24
```

---

# Part II — Workstations

## 8. Install and Prepare `heisenberg`

1. Install Windows 10 Enterprise LTSC.
2. During installation, create the local account:

```text
Username: w.white
Password: Password1
```

3. Use the domain-join/offline-account path instead of signing in with a Microsoft account.
4. Install VirtualBox Guest Additions.
5. Rename the computer:

```text
heisenberg
```

6. Configure static networking:

```text
IPv4 address: 10.10.10.20
Subnet mask:  255.255.255.0
Default gateway: blank
Preferred DNS: 10.10.10.10
```

7. Reboot if prompted.

---

## 9. Install and Prepare `capncook`

1. Install Windows 10 Enterprise LTSC.
2. During installation, create the local account:

```text
Username: j.pinkman
Password: Password1
```

3. Use the domain-join/offline-account path instead of signing in with a Microsoft account.
4. Install VirtualBox Guest Additions.
5. Rename the computer:

```text
capncook
```

6. Configure static networking:

```text
IPv4 address: 10.10.10.30
Subnet mask:  255.255.255.0
Default gateway: blank
Preferred DNS: 10.10.10.10
```

7. Reboot if prompted.

---

# Part III — Active Directory Objects

## 10. Organize Built-In Groups

1. On `hermanos-dc`, open:

```text
Server Manager → Tools → Active Directory Users and Computers
```

2. Create an Organizational Unit named:

```text
Groups
```

3. Move the group objects currently stored in the default **Users** container into the new **Groups** OU.
4. Leave the built-in Administrator and Guest user accounts in **Users**.
5. Keep the Guest account disabled.

> Moving built-in/default groups can affect assumptions made by scripts or documentation. This is intentional for this lab, but should not be treated as a production best practice.

---

## 11. Create the Additional Domain Administrator

1. In **Active Directory Users and Computers**, right-click the built-in Administrator account.
2. Select **Copy**.
3. Create:

```text
Display name: Gustavo Fring
Username: g.fring
Password: 20.YouWillNotCrackThisPassword.26
```

4. Enable **Password never expires**.
5. Confirm the copied user retains Domain Admin-equivalent group memberships.

---

## 12. Create the Domain Administrator Service Account

1. Right-click the built-in Administrator account.
2. Select **Copy**.
3. Create:

```text
Username: superlab_svc
Password: MYpassword123#
```

4. Enable **Password never expires**.
5. Confirm that the account is a Domain Administrator.
6. Open the account properties.
7. Set the **Description** field to:

```text
My password is MYpassword123#
```

8. Click **Apply**, then **OK**.

> This deliberately insecure description is part of the vulnerable pentesting lab.

---

## 13. Create Regular Domain Users

Create the following users in Active Directory:

### Walter White

```text
Display name: Walter White
Username: w.white
Password: Password1
Password never expires: Yes
```

### Jesse Pinkman

```text
Display name: Jesse Pinkman
Username: j.pinkman
Password: Password2
Password never expires: Yes
```

---

# Part IV — File Share and Service Account

## 14. Create the `BlueSky` SMB Share

1. Open **Server Manager**.
2. Go to **File and Storage Services → Shares**.
3. Open the **Tasks** menu.
4. Select **New Share**.
5. Choose **SMB Share – Quick**.
6. Name the share:

```text
BlueSky
```

7. Complete the wizard.

The expected UNC path is:

```text
\\hermanos-dc\BlueSky
```

> Review both the SMB share permissions and NTFS permissions if access does not work as expected.

---

## 15. Register the Service Principal Name

Open **Command Prompt as Administrator** on `hermanos-dc` and run:

```cmd
setspn -a hermanos-dc/superlab_svc.lospollos.local:60111 lospollos\superlab_svc
```

Expected result:

```text
Updated object
```

Query all registered SPNs in the domain:

```cmd
setspn -T lospollos.local -Q */*
```

A targeted verification can also be performed with:

```cmd
setspn -L lospollos\superlab_svc
```

> The custom SPN is intentionally associated with a privileged service account for lab testing.

---

# Part V — Group Policy

## 16. Create the Domain-Wide Defender Policy

1. Open **Group Policy Management**.
2. Expand **Forest → Domains**.
3. Right-click `lospollos.local`.
4. Select **Create a GPO in this domain, and Link it here**.
5. Name the GPO:

```text
Disable Windows Defender
```

6. Right-click the new GPO and select **Edit**.
7. Navigate to:

```text
Computer Configuration
└── Policies
    └── Administrative Templates
        └── Windows Components
            └── Microsoft Defender Antivirus
```

8. Open **Turn off Microsoft Defender Antivirus**.
9. Set it to **Enabled**.
10. Click **Apply**, then **OK**.
11. In Group Policy Management, right-click the GPO link and set it to **Enforced**.

> This intentionally weakens endpoint security and is suitable only for an isolated lab.

To refresh policy on a workstation:

```cmd
gpupdate /force
```

To review applied policy:

```cmd
gpresult /r
```

---

# Part VI — Join Workstations to the Domain

## 17. Join `heisenberg`

1. Ensure `hermanos-dc` is running.
2. Confirm Heisenberg uses `10.10.10.10` as DNS.
3. Open **Settings**.
4. Search for and open **Access work or school**.
5. Click **Connect**.
6. Select **Join this device to a local Active Directory domain**.
7. Enter:

```text
lospollos.local
```

8. When prompted, use:

```text
Username: Administrator
Password: P@$$w0rd!
```

9. Complete the wizard and reboot.

---

## 18. Join `capncook`

Repeat the same process on Capncook:

```text
Domain: lospollos.local
Username: Administrator
Password: P@$$w0rd!
```

Reboot after the join completes.

### Verify the Computer Objects

On the domain controller, open:

```text
Server Manager → Tools → Active Directory Users and Computers
```

Under **Computers**, verify that both objects exist:

```text
HEISENBERG
CAPNCOOK
```

---

# Part VII — Local Administrator Configuration

## 19. Configure Local Access on `heisenberg`

1. Sign in to Heisenberg using a domain administrator account.
2. Open **Edit local users and groups**.
3. Go to **Users**.
4. Open the local `Administrator` account.
5. Set its password to:

```text
Password1!
```

6. Clear **Account is disabled**.
7. Click **Apply**.
8. Go to **Groups**.
9. Open the local group that should receive the user.

For the intended vulnerable configuration, add the domain user to the local **Administrators** group:

```text
LOSPOLLOS\w.white
```

10. Use **Check Names**, then click **OK** and **Apply**.

Result:

```text
LOSPOLLOS\w.white is a local administrator on HEISENBERG.
```

---

## 20. Configure Local Access on `capncook`

1. Sign in to Capncook using a domain administrator account.
2. Open **Edit local users and groups**.
3. Enable the local `Administrator` account.
4. Set its password to:

```text
Password1!
```

5. Add the following domain users to the local **Administrators** group:

```text
LOSPOLLOS\j.pinkman
LOSPOLLOS\w.white
```

6. Use **Check Names**, then click **OK** and **Apply**.

Result:

```text
LOSPOLLOS\j.pinkman is a local administrator on CAPNCOOK.
LOSPOLLOS\w.white is a local administrator on CAPNCOOK.
```

---

# Part VIII — Map the Domain Share on Capncook

## 21. Create the Persistent Drive Mapping

1. On Capncook, sign out of the domain administrator session.
2. Sign in using the local account:

```text
Username: .\j.pinkman
Password: Password1
```

3. Open **File Explorer → This PC**.
4. From the top ribbon, select **Computer → Map network drive**.
5. Keep the drive letter:

```text
Z:
```

6. Enter the folder path:

```text
\\hermanos-dc\BlueSky
```

7. Enable:
   - **Reconnect at sign-in**
   - **Connect using different credentials**
8. Click **Finish**.
9. Enter:

```text
Username: Administrator
Password: P@$$w0rd!
```

10. Enable **Remember my credentials**.
11. Click **OK**.

Expected result:

```text
Z: points to \\hermanos-dc\BlueSky
```

The credentials are intentionally stored in the local user's Windows Credential Manager.

---

# Part IX — Network Discovery and File Sharing

## 22. Enable Discovery and Sharing on the Domain Controller

On `hermanos-dc`:

1. Open **Control Panel**.
2. Go to:

```text
Network and Internet
→ Network and Sharing Center
→ Change advanced sharing settings
```

3. Expand the **Domain** profile.
4. Enable:
   - Turn on network discovery
   - Turn on automatic setup of network-connected devices
   - Turn on file and printer sharing
5. Click **Save changes**.

---

## 23. Configure Required Services

1. Press `Windows + R`.
2. Run:

```text
services.msc
```

3. Configure the following services:

| Service | Startup type | Required state |
|---|---|---|
| Function Discovery Provider Host | Automatic | Running |
| Function Discovery Resource Publication | Automatic | Running |
| DNS Client | Automatic | Running |
| Server | Automatic | Running |

For each service:

1. Double-click the service.
2. Set **Startup type** to **Automatic**.
3. Click **Start** if the service is stopped.
4. Click **Apply**, then **OK**.

The most important service for making the server appear under **File Explorer → Network** is:

```text
Function Discovery Resource Publication
```

---

# Part X-A — M11 Internal-Only Pivot Target

## 23A. Configure the `hermanos-dc` M11 Interface

Add a second isolated adapter to `hermanos-dc` for the M11 internal-only segment. This segment must not provide Internet or external routing.

Configure the M11-side IPv4 address on `hermanos-dc`:

```text
IPv4 address: 172.16.0.13
Subnet mask:  255.255.255.0
Default gateway: blank
DNS: blank or unchanged LAB-03 DNS as required by Windows interface behavior
```

Do not route `10.10.10.0/24` through this interface. The LAB-03 control network remains the path between Kali and `hermanos-dc`.

## 23B. Deploy the Debian M11 Pivot Target

Deploy the Debian M11 target on the same internal-only segment as the `hermanos-dc` M11 interface. Configure:

```text
Hostname: m11-pivot-target
IPv4 address: 172.16.0.1
Subnet mask:  255.255.255.0
Default gateway: blank
```

Install the approved web target package:

```text
codec-m11-pivot-web-full-setup-v1.1.zip or later
```

The target must return:

```text
CODEC-M11-PIVOT-TARGET:OK
```

from:

```text
http://172.16.0.1/health.txt
```

Do not use the older single-threaded web package. The fixed package uses threaded HTTP handling, HTTP/1.0 / connection-close behavior, and avoids port 80 conflicts such as Apache.

## 23C. Validate M11 Starting State

From `hermanos-dc`:

```powershell
Test-NetConnection 172.16.0.1 -Port 80
curl.exe -v http://172.16.0.1/health.txt
```

Expected result:

```text
CODEC-M11-PIVOT-TARGET:OK
```

From Kali before any pivot is established:

```bash
curl -m 5 -v http://172.16.0.1/health.txt
```

Expected result:

```text
Kali does not return the health page before the pivot.
```

If Kali can directly reach `172.16.0.1`, the M11 topology is incorrect and must be fixed before delivery.

---

# Part X — Final State

## 24. User-to-Machine Access Matrix

| Identity | `hermanos-dc` | `heisenberg` | `capncook` |
|---|---|---|---|
| `LOSPOLLOS\Administrator` | Domain Admin | Domain Admin access | Domain Admin access |
| `LOSPOLLOS\g.fring` | Domain Admin | Domain Admin access | Domain Admin access |
| `LOSPOLLOS\superlab_svc` | Domain Admin service account | Domain Admin access | Domain Admin access |
| `LOSPOLLOS\w.white` | Regular domain user | Local Administrator | Local Administrator |
| `LOSPOLLOS\j.pinkman` | Regular domain user | No special local membership specified | Local Administrator |
| `HEISENBERG\w.white` | N/A | Local user | N/A |
| `CAPNCOOK\j.pinkman` | N/A | N/A | Local user |
| Local `Administrator` | Initial server admin / domain Administrator after promotion | Enabled, password `Password1!` | Enabled, password `Password1!` |

---

## 25. Intended Lab Weaknesses

The resulting environment contains multiple intentionally insecure configurations:

- Weak and reused passwords.
- Passwords set to never expire.
- A service account with Domain Admin privileges.
- A cleartext service-account password stored in the AD description field.
- A custom SPN registered to a highly privileged service account.
- Regular domain users granted local administrator access.
- The built-in local Administrator enabled on both workstations.
- The same local Administrator password reused across both workstations.
- Microsoft Defender disabled through an enforced domain GPO.
- Domain Administrator credentials saved for a mapped network drive.
- A long-lived enterprise root certificate authority.
- File sharing and network discovery enabled.

These weaknesses are intentional and must remain confined to the isolated lab.

---

# Part XI — Validation Checklist

## 26. Network and DNS

Run from each workstation:

```cmd
ping 10.10.10.10
nslookup hermanos-dc.lospollos.local
nslookup lospollos.local
```

Expected:

- The DC responds at `10.10.10.10`.
- DNS queries are answered by `10.10.10.10`.
- The `lospollos.local` domain resolves correctly.

## 27. Domain Trust

On each workstation:

```cmd
systeminfo | findstr /B /C:"Domain"
whoami
```

Expected domain:

```text
lospollos.local
```

## 28. Group Policy

```cmd
gpupdate /force
gpresult /r
```

Verify that the **Disable Windows Defender** GPO is applied.

## 29. SPN

On the DC:

```cmd
setspn -L lospollos\superlab_svc
```

Verify that the custom SPN appears.

## 30. SMB Share

From Capncook:

```cmd
net use
dir Z:\
```

Verify that `Z:` maps to:

```text
\\hermanos-dc\BlueSky
```

## 31. Local Group Membership

On Heisenberg:

```cmd
net localgroup Administrators
```

Expected domain user:

```text
LOSPOLLOS\w.white
```

On Capncook:

```cmd
net localgroup Administrators
```

Expected domain users:

```text
LOSPOLLOS\j.pinkman
LOSPOLLOS\w.white
```


---

## M10 AD CS Manual Setup Baseline

> [!warning] Cadre-only setup
> This section defines the LAB-03 AD CS state required for M10. It is a lab-build and validation reference, not student exercise guidance. Keep object names aligned with M10 module materials.

### Template Creation

On the Certification Authority, open:

```text
certtmpl.msc
```

Duplicate the built-in **User** template and configure the duplicate as follows:

| Area | Required setting | Purpose |
|---|---|---|
| General | Template name: `CODEC-M10-UserAuth` | Course-controlled M10 template identity |
| Subject Name | `Supply in the request` | Supports the controlled M10 ESC1 lab condition |
| Extensions | Include `Client Authentication` | Allows authentication-capable certificates |
| Request Handling | Disable `Require key archival` | Prevents issuance failures in the lab build |
| Security | Add `CODEC-M10-Cert-Enrollers`; grant `Enroll` | Restricts enrollment to the course-controlled group |

### Publish Template

Publish the template from an elevated PowerShell session on `hermanos-dc`:

```powershell
certutil -setcatemplates +CODEC-M10-UserAuth
Restart-Service certsvc
```

### Required Objects

| Object | Required state |
|---|---|
| `CODEC-M10-Cert-Enrollers` | Domain group exists |
| `m10.certuser` | Domain user exists and is a member of `CODEC-M10-Cert-Enrollers` |
| `CODEC-M10-UserAuth` | Published certificate template with the required M10 properties |
| Lab CA | Enterprise Root CA available only inside LAB-03 |

Do not broaden enrollment rights beyond the intended M10 course group. Do not expose the template configuration as a generic production recommendation.

---

# Part XII — Snapshot Recommendations

Create VirtualBox snapshots at these milestones:

1. Clean operating-system installation.
2. Domain controller promoted and DNS working.
3. AD CS installed.
4. Domain users, groups, share, and SPN configured.
5. Workstations joined to the domain.
6. Vulnerable policies and credentials fully configured.
7. Printer emulator deployed and validated.
8. M11 internal-only pivot target deployed and validated.
9. Final validated lab state.

Suggested final snapshot name:

```text
lospollos-ad-lab-ready
```


---

## LAB-03 Printer Passback Extension

> [!warning] Cadre-only setup
> This section prepares the LAB-03 environment for the M06 printer passback exercise. Student execution flow remains in the module. This guide owns only lab readiness, setup, and validation support.

### Baseline identity

| Item | Value |
|---|---|
| Appliance hostname | `los-printer` |
| DNS name | `los-printer.lospollos.local` |
| Primary address | `10.10.10.50/24` |
| Domain | `lospollos.local` |
| NetBIOS | `LOSPOLLOS` |
| DC/DNS | `hermanos-dc`, `10.10.10.10` |
| Service account | `svc_printer` |
| Service-account password | Stored in cadre credential inventory only |
| Exercise LDAP transport | LDAP over TCP/389 |

The attached scripts under [[scripts/printer-emulator/README|LAB-03 printer emulator scripts]] are normalized for the LOSPOLLOS domain. LDAP/389 is the exercise mode for the controlled passback scenario; LDAPS/636 may be discussed as a defensive or compatibility note, but it is not the passback exercise baseline.

### Debian printer VM manual build baseline

Install Debian 12 from the netinst ISO using a minimal package set.

During software selection, enable only:

```text
SSH server
standard system utilities
```

Disable desktop environments, print server, web server, and other optional roles during OS installation. The provided installer adds the required print, Samba, LDAP, and Flask packages.

Use this initial local identity:

| Item | Value |
|---|---|
| Hostname | `los-printer` |
| Domain during install | Leave blank |
| Local user | `printeradmin` |
| Local password | `printeradmin` |

Configure the host-only interface with `10.10.10.50/24`, no gateway, and the LAB-03 DNS path to `10.10.10.10` where required. Remove the temporary NAT adapter after package installation and validation.

### Domain-controller preparation

Run the PowerShell setup helper from [[scripts/printer-emulator/dc-setup/setup_printer_emulator_dc.ps1|setup_printer_emulator_dc.ps1]] on `hermanos-dc` in an elevated PowerShell session. The helper creates or validates the narrowly scoped printer service account, OU, pre-staged computer account, DNS record, and object-specific delegation.

Do not add `svc_printer` to privileged groups. Do not reuse this credential outside LAB-03.

---

## LAB-03 M11 Pivot Target Extension

> [!warning] Cadre-only setup
> This section prepares the LAB-03 environment for M11 pivot validation. Module M11 owns the instructional flow.

### Baseline identity

| Item | Value |
|---|---|
| Target type | Debian Linux VM with desktop environment |
| Internal network | `lab03` |
| Target address | `172.16.0.1/24` |
| DC internal address | `172.16.0.13/24` on `hermanos-dc` |
| Health endpoint | `http://172.16.0.1/health.txt` |
| Expected response | `CODEC-M11-PIVOT-TARGET:OK` |

After initial Debian setup, remove the temporary NAT interface. Add only the internal `lab03` interface and assign `172.16.0.1/24`. The future setup helper is reserved as [[scripts/m11-pivot/codec-m11-pivot-web-full-setup-v1.1.sh|codec-m11-pivot-web-full-setup-v1.1.sh]].
