---
id: DOC-041
title: Lab Index
type: lab-index
status: in-review
version: 0.9.0
owner: course-owner
audience:
  - cadre
export: exclude
last_reviewed: 2026-07-31
tags: []
---

# Labs Index

> [!abstract] Practical lab repository
> Central navigation for prepared VirtualBox appliances, manual deployment guides, lab-specific quick references, instructor validation checklists, and reusable common cheatsheets.

## Contents

- [[#Repository Navigation|Repository navigation]]
  - [[#Common Cheatsheets|Common cheatsheets]]
  - [[#Lab-Specific Documentation|Lab-specific documentation]]
  - [[#Scripts|Scripts]]
- [[#Lab Repository Overview|Lab repository overview]]
- [[#Downloads|Downloads]]
- [[#LAB-01 - File Transfers|LAB-01 File Transfers]]
- [[#LAB-02 - Scanning, Enumeration & Exploitation|LAB-02 Scanning, Enumeration & Exploitation]]
- [[#LAB-03 - Play Ground|LAB-03 Play Ground]]
- [[#LAB-04 - Proving Grounds|LAB-04 Proving Grounds]]
- [[#Using the Lab Packages|Using the lab packages]]
- [[#Manual Lab Deployment|Manual lab deployment]]

---

## Repository Navigation

### Common Cheatsheets

> [!tip] Cross-lab reference library
> [[03-labs/shared/common-cheatsheets/00-common-cheatsheets-index|Open the Common Cheatsheets Index]] for networking, scanning, service enumeration, file transfers, NetExec, Impacket, Active Directory, Kerberos, Responder, WinRM, BloodHound, ACL abuse, AD CS, host enumeration, packet analysis, and evidence handling.

### Lab-Specific Documentation

| Lab                                  | Manual build guide                                                              | Quick reference                                                                           | Validation checklist                                                                                |
| ------------------------------------ | ------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------- |
| File Transfers                       | [[03-labs/LAB-01-file-transfers/01-lab-guide\| Build guide]]                    | [[03-labs/LAB-01-file-transfers/02-quick-reference\| Quick_Reference]]                    | [[03-labs/LAB-01-file-transfers/03-validation-checklist\| Validation checklist]]                    |
| Scanning, Enumeration & Exploitation | [[03-labs/LAB-02-scanning-enumeration-exploitation/01-lab-guide\| Build guide]] | [[03-labs/LAB-02-scanning-enumeration-exploitation/02-quick-reference\| Quick reference]] | [[03-labs/LAB-02-scanning-enumeration-exploitation/03-validation-checklist\| Validation checklist]] |
| Play Ground                          | [[03-labs/LAB-03-play-ground/01-lab-guide\| Build guide]]                       | [[03-labs/LAB-03-play-ground/02-quick-reference\| Quick reference]]                       | [[03-labs/LAB-03-play-ground/03-validation-checklist\| Validation checklist]]                       |
| Proving Grounds                      | [[03-labs/LAB-04-proving-grounds/01-lab-guide\| Build guide]]                   | [[03-labs/LAB-04-proving-grounds/02-quick-reference\| Quick reference]]                   | [[03-labs/LAB-04-proving-grounds/03-validation-checklist\| Validation checklist]]                   |

### Scripts

The `labs/shared/scripts/` directory is reserved for reusable deployment, validation, reset, and supporting automation scripts referenced by the lab documentation.

---

## Lab Repository Overview

This directory provides the central entry point for the practical laboratories included in the course repository.

Each lab can be deployed in one of two ways:

1. **Prepared VirtualBox appliance or appliance bundle** — use the download links on this page.
2. **Manual reconstruction** — follow the complete build guide stored under `labs/shared/guides/`.

> [!warning] Isolated environments only
> The laboratories contain intentionally vulnerable services, weak credentials, permissive access controls, and systems intended for authorized security training. Use only the VirtualBox network type defined for the selected lab. Do not bridge these systems to a production, organizational, or public network.

### Recommended Progression

```text
File Transfers
      ↓
Scanning, Enumeration & Exploitation
      ↓
Play Ground
      ↓
Proving Grounds
```

| Lab                                  | Primary focus                                                                            |    Included targets |
| ------------------------------------ | ---------------------------------------------------------------------------------------- | ------------------: |
| File Transfers                       | Cross-platform file-transfer methods and supporting services                             |   2 VMs + Kali host |
| Scanning, Enumeration & Exploitation | Discovery, scanning, service enumeration, authentication testing, and basic exploitation | 3 target VMs + Kali |
| Play Ground                          | Introduction to Active Directory penetration testing                                     | 3 target VMs + Kali |
| Proving Grounds                      | Multi-stage Active Directory attack-path analysis and domain compromise                  | 3 target VMs + Kali |

---

## Downloads

Replace the placeholder targets below with the final storage URLs. For multi-machine labs, the link can point either to a single archive containing all OVAs or to a download page listing each appliance separately.

| Lab                                  | Prepared lab download                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | Additional files                                                                                                          | Manual build guide                                                              |
| ------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------- |
| File Transfers                       | [Download FT-ubuntu20_04_workstation OVA](https://e.pcloud.link/publink/show?code=XZMI3oZpiUDOfRKsG7zH900FVKI5u8qAaxV) <br>[Download FT-win10_file_transfer OVA](https://e.pcloud.link/publink/show?code=XZDI3oZFXTahmbrQ85WzWKI1A0xyjltLPO7)                                                                                                                                                                          | ---                                                                                                                       | [[03-labs/LAB-01-file-transfers/01-lab-guide\| Build guide]]                    |
| Scanning, Enumeration & Exploitation | [Download SEE-Kioptrix OVA](https://e.pcloud.link/publink/show?code=XZgTEoZzcO2PQvvBeYkm25Y9JJJdu8Cbpsk) <br>[Download SEE-linuxservices OVA](https://e.pcloud.link/publink/show?code=XZVgEoZ3KwdOL2mvUVJByMN1fPnYBEQYdKy) <br>[Download SEE-win_10_workstation OVA](https://e.pcloud.link/publink/show?code=XZngEoZpiIhRzJk9ef9hbPn6jyUuHeSbmxy)                                                                                                                                                                                                                                    | [Download supporting files for manual build](https://e.pcloud.link/publink/show?code=XZ2ECoZgcPxIquKSch32rF9jCNsQ4IVj2HX) | [[03-labs/LAB-02-scanning-enumeration-exploitation/01-lab-guide\| Build guide]] |
| Play Ground                          | [Download LOS-hermanos-dc OVA](https://e.pcloud.link/publink/show?code=XZGI3oZfSSSnzgapshKGbJOPRUFmYX0Ve2k) <br>[Download LOS-heisenberg OVA](https://e.pcloud.link/publink/show?code=XZkA3oZVlRHYbtyIo4zlSP4BaJ9L8BssUAy) <br>[Download LOS-capncook OVA](https://e.pcloud.link/publink/show?code=XZJA3oZW1r26Y28X1BBJ8R6m6aydzTMkhEV) | ---                                                                                                                       | [[03-labs/LAB-03-play-ground/01-lab-guide\| Build guide]]                       |
| Proving Grounds                      | [Download COM-DC01 OVA](https://e.pcloud.link/publink/show?code=XZ7PEoZyyCoDOxY6yBAyJHNL0xOqmfomAs7) <br>[Download COM-FIELD01 OVA](https://e.pcloud.link/publink/show?code=XZrgEoZ0TYbsKyYAtzGLtFSOlWxXXPe5sAX) <br>[Download COM-TEMP01 OVA](https://e.pcloud.link/publink/show?code=XZagEoZ21pfoOc5VokgeVoUWDqpz7hSvIUy)                                                                                                                                                                                                                                                          | ---                                                                                                                       | [[03-labs/LAB-04-proving-grounds/01-lab-guide\| Build guide]]                   |

### Integrity Information

#### LAB-01 File Transfers

| VM                             | Version | SHA-256                                                            |
| ------------------------------ | ------- | ------------------------------------------------------------------ |
| FT-ubuntu20_04_workstation.ova | `1.0.0` | `A44B7AC584891E302185956DA1D334976A7D3DF0B5D7ABE1B2D801990C3C0593` |
| FT-win10_file_transfer.ova     | `1.0.0` | `870D7EC9967446C476CF6ABB04E2D1DD305B3411365B156CD986BA6F1437BE83` |

#### LAB-02 Scanning, Enumeration & Exploitation

| VM                        | Version | SHA-256                                                            |
| ------------------------- | ------- | ------------------------------------------------------------------ |
| SEE-Kioptrix.ova          | `1.0.0` | `84A1743D64B68E4E776539F5FB5670C4865EDE859050B92042F73154CB186AC2` |
| SEE-linuxservices.ova     | `1.0.0` | `1061418E4E47B30F37A374B14225BC5345602A9F0EC47C945DC4671E5A40DBC7` |
| SEE-win10_workstation.ova | `1.0.0` | `71070CB91BF969F067EA5A2ADF162172F32D0DF4EF3BE2609F56C918E4DB6ECC` |


#### LAB-03 Play Ground

| VM                  | Version | SHA-256                                                            |
| ------------------- | ------- | ------------------------------------------------------------------ |
| LOS-hermanos-dc.ova | `1.0.0` | `C1A7B629BB01BBCED516B9400EE34E7E43F8065D6A86A72E3B592DB95B4FF8BE` |
| LOS-heisenberg.ova  | `1.0.0` | `08140FD0C19DF3337F997B642A7BC3F23529D59EFD344401523CBCD539B1A6CB` |
| LOS-hermanos-dc.ova | `1.0.0` | `DCEF32DB79814F6CF804BD3D2500B2CD6A552F94E106C947B5D7C08710C38D50` |


#### LAB-04 Proving Grounds

| VM              | Version | SHA-256                                                            |
| --------------- | ------- | ------------------------------------------------------------------ |
| COM-DC01.ova    | `1.0.0` | `3BCC5815432751CF746EB15EA7E26FA3DB784B1EED537A9E3AC4C6076F8DD5E9` |
| COM-TEMP01.ova  | `1.0.0` | `D3E9191021C10ABE876C92E32083876484ECA8B1301D6A0E3DE8F84C681D7A9C` |
| COM-FIELD01.ova | `1.0.0` | `6E7F9EE9726D1F5E23A09BD45D80A6E77A187A1B7D49668BEF0C37B13F69FB9D` |


---

## LAB-01 - File Transfers

![[03-labs/LAB-01-file-transfers/assets/cover.png]]

### Description

The **File Transfers** lab is a small, isolated environment for practicing file movement between Kali Linux, Ubuntu, and Windows.

It covers common administrative and penetration-testing transfer methods, including HTTP, HTTPS, SMB, FTP, WebDAV, SSH/SCP, Raven uploads, Netcat-style transfers, OpenSSL transfers, PowerShell web methods, BITS, Certutil, WinHTTP, MSXML, `wget`, `curl`, and Bash `/dev/tcp`.

### Environment

| Item | Value |
|---|---|
| Virtualization platform | Oracle VirtualBox on Kali Linux |
| VirtualBox network type | Host-only Adapter |
| Network | `10.10.8.0/24` |
| Default gateway | None |
| DNS server | None |
| DHCP | Disabled |
| Internet access | None in the final state |

### Machines Included

| System | Hostname | Operating system | Role | IPv4 address |
|---|---|---|---|---:|
| Kali host | Existing Kali hostname | Kali Linux | VirtualBox host, transfer server, capture platform, and validation system | `10.10.8.30/24` |
| Ubuntu VM | `ubu-ws` | Ubuntu 20.04 | Linux transfer target and server | `10.10.8.10/24` |
| Windows VM | `WINDOWS-TRANSFER` | Windows 10 Pro | Windows transfer target and server | `10.10.8.20/24` |

### Main Practice Areas

- Hosting and retrieving files over HTTP and HTTPS.
- Uploading and downloading through SMB, FTP, WebDAV, SSH, and SCP.
- Using native Windows transfer utilities.
- Using native Linux transfer utilities.
- Testing Raven, Netcat, and OpenSSL-based transfers.
- Comparing plaintext and encrypted traffic.
- Validating firewall rules, listeners, credentials, and transfer paths.

### Lab Access

- **Lab overview:** [[03-labs/LAB-01-file-transfers/00-lab-overview|00-lab-overview]]
- **Prepared lab:**
	- [Download FT-ubuntu20_04_workstation OVA](https://e.pcloud.link/publink/show?code=XZMI3oZpiUDOfRKsG7zH900FVKI5u8qAaxV)
	- [Download FT-win10_file_transfer OVA](https://e.pcloud.link/publink/show?code=XZDI3oZFXTahmbrQ85WzWKI1A0xyjltLPO7)
- **Manual reconstruction:** [[03-labs/LAB-01-file-transfers/01-lab-guide|01-lab-guide]]
- **Back to:** [[#Contents|Contents]]

---

## LAB-02 - Scanning, Enumeration & Exploitation

![[03-labs/LAB-02-scanning-enumeration-exploitation/assets/cover.png]]

### Description

The **Scanning, Enumeration & Exploitation** lab provides three deliberately exposed target systems for authorized network discovery, Nmap scanning, service enumeration, authentication testing, firewall-behavior analysis, and controlled introductory exploitation.

The environment combines a Windows target, a Linux multi-service target, and a legacy Kioptrix system so that students can compare different service stacks, response patterns, and attack surfaces.

### Environment

| Item | Value |
|---|---|
| Virtualization platform | Oracle VirtualBox |
| VirtualBox network type | Host-only Adapter |
| Network | `10.10.7.0/24` |
| Default gateway | None |
| DNS server | None |
| Internet access | None in the final state |
| Suggested Kali address | `10.10.7.50/24` |
| Suggested host adapter | `10.10.7.1/24` |

### Machines Included

| Target         | Hostname                  | Operating system or image       | Role                                                                      |                IPv4 address |
| -------------- | ------------------------- | ------------------------------- | ------------------------------------------------------------------------- | --------------------------: |
| Windows target | Defined during deployment | Windows 10 Pro                  | SMB, RPC, RDP, WinRM, discovery services, and demonstration share         |             `10.10.7.10/24` |
| Linux target   | `lin-services`            | Ubuntu Server 26.04 LTS         | FTP, SSH, SMTP, AuthLab HTTP, and TCP/8080 firewall analysis              |             `10.10.7.20/24` |
| Legacy target  | Kioptrix Level 1          | Modified Kioptrix Level 1 image | Intentionally vulnerable legacy Linux and Samba target                    |             `10.10.7.30/24` |
| Testing system | Existing Kali hostname    | Kali Linux                      | Discovery, scanning, enumeration, validation, and controlled exploitation | `10.10.7.50/24` recommended |

### Main Practice Areas

- Host discovery and reachability testing.
- Full TCP and selected UDP scanning.
- Windows RPC, NetBIOS, SMB, RDP, and WinRM enumeration.
- Linux FTP, SSH, SMTP, HTTP, and authentication analysis.
- Interpreting open, closed, and filtered ports.
- TCP flag and firewall-state analysis on port `8080`.
- Legacy Samba fingerprinting.
- Controlled exploitation of an intentionally vulnerable target.

### Lab Access

- **Lab overview:** [[03-labs/LAB-02-scanning-enumeration-exploitation/00-lab-overview|00-lab-overview]]
- **Prepared lab:**
	- [Download SEE-Kioptrix OVA](https://e.pcloud.link/publink/show?code=XZgTEoZzcO2PQvvBeYkm25Y9JJJdu8Cbpsk)
	- [Download SEE-linuxservices OVA](https://e.pcloud.link/publink/show?code=XZVgEoZ3KwdOL2mvUVJByMN1fPnYBEQYdKy)
	- [Download SEE-win_10_workstation OVA](https://e.pcloud.link/publink/show?code=XZngEoZpiIhRzJk9ef9hbPn6jyUuHeSbmxy)
- **Supporting files:** [Download supporting files for manual build](https://e.pcloud.link/publink/show?code=XZ2ECoZgcPxIquKSch32rF9jCNsQ4IVj2HX)
- **Manual reconstruction:** [[03-labs/LAB-02-scanning-enumeration-exploitation/01-lab-guide|01-lab-guide]]
- **Back to:** [[#Contents|Contents]]

---

## LAB-03 - Play Ground

![[03-labs/LAB-03-play-ground/assets/cover.png]]

### Description

The **Play Ground** lab is an introductory Active Directory penetration-testing environment built around the `lospollos.local` domain.

It is intended to introduce domain discovery, Windows and Active Directory enumeration, SMB access, Kerberos-related weaknesses, local administrator relationships, stored credentials, and common insecure enterprise configurations.

This lab directly supports practical activity for M06-M11. M05 has no dedicated lab, but its Active Directory concepts are reinforced during later LAB-03 activity.

### Environment

| Item | Value |
|---|---|
| Virtualization platform | Oracle VirtualBox |
| VirtualBox network type | Internal Network |
| Active Directory domain | `lospollos.local` |
| NetBIOS name | `LOSPOLLOS` |
| Network | `10.10.10.0/24` |
| DNS server | `10.10.10.10` |
| Default gateway | None |
| Internet access | None |

### Machines Included

| Hostname      | Operating system           | Role                                           |                          IPv4 address |
| ------------- | -------------------------- | ---------------------------------------------- | ------------------------------------: |
| `hermanos-dc` | Windows Server 2022        | Domain Controller, DNS, AD CS, and file server |                      `10.10.10.10/24` |
| `heisenberg`  | Windows 10 Enterprise LTSC | Domain workstation                             |                      `10.10.10.20/24` |
| `capncook`    | Windows 10 Enterprise LTSC | Domain workstation                             |                      `10.10.10.30/24` |
| Kali attacker | Kali Linux                 | Authorized domain enumeration and testing      | Any unused address in `10.10.10.0/24` |

### Main Practice Areas

- Discovering and identifying an Active Directory domain.
- Enumerating domain users, groups, computers, shares, and services.
- Understanding local accounts versus domain accounts.
- Identifying weak and reused passwords.
- Recognizing insecure Active Directory descriptions and stored credentials.
- Understanding service principal names and the basis of Kerberoasting.
- Assessing local administrator access across domain workstations.
- Reviewing mapped network drives and SMB exposure.
- Documenting an introductory Active Directory attack surface.

### Lab Access

- **Lab overview**: [[03-labs/LAB-03-play-ground/00-lab-overview|00-lab-overview]]
- **Prepared lab:**
	- [Download COM-DC01 OVA](https://e.pcloud.link/publink/show?code=XZ7PEoZyyCoDOxY6yBAyJHNL0xOqmfomAs7)
	- [Download COM-FIELD01 OVA](https://e.pcloud.link/publink/show?code=XZrgEoZ0TYbsKyYAtzGLtFSOlWxXXPe5sAX)
	- [Download COM-TEMP01 OVA](https://e.pcloud.link/publink/show?code=XZagEoZ21pfoOc5VokgeVoUWDqpz7hSvIUy)
- **Manual reconstruction:** [[03-labs/LAB-03-play-ground/01-lab-guide|01-lab-guide]]
- **Back to:** [[#Contents|Contents]]

---

## LAB-04 - Proving Grounds

![[03-labs/LAB-04-proving-grounds/assets/cover.png]]

### Description

The **Proving Grounds** lab is a structured Active Directory penetration-testing environment built around the `temps-commission.local` domain.

Unlike the introductory Play Ground environment, this lab follows a complete multi-stage attack path. Students progress from an initial credential-capture opportunity through domain enumeration, Kerberoasting, workstation access, scheduled-task abuse, delegated group-control abuse, DCSync rights, and final domain compromise validation.

### Environment

| Item                    | Value                                                  |
| ----------------------- | ------------------------------------------------------ |
| Virtualization platform | Oracle VirtualBox                                      |
| VirtualBox network type | Internal Network                                       |
| Active Directory domain | `temps-commission.local`                               |
| NetBIOS name            | `TEMPS-COMMISSIO`                                      |
| Network                 | `10.77.10.0/24`                                        |
| DNS server              | `10.77.10.10`                                          |
| Default gateway         | None or isolated lab gateway where explicitly required |
| Internet access         | None in the final state                                |

### Machines Included

| Hostname | Operating system | Role | IPv4 address |
|---|---|---|---:|
| `COM-DC01` | Windows Server 2025 | Domain Controller, DNS, file server, and case archive | `10.77.10.10/24` |
| `COM-TEMP01` | Windows 11 Enterprise | Domain-joined administrative workstation and scheduled-task target | `10.77.10.20/24` |
| `COM-FIELD01` | Windows 11 Enterprise | Domain-joined field workstation and initial foothold source | `10.77.10.30/24` |
| Kali attacker | Kali Linux | Capture, enumeration, attack-path analysis, and validation | Any unused address in `10.77.10.0/24` |

### Intended Progression

```text
Initial name-resolution credential capture
                    ↓
Low-privilege domain credential recovery
                    ↓
LDAP and domain enumeration
                    ↓
Kerberoasting of a service account
                    ↓
Workstation access through WinRM
                    ↓
Scheduled-task and writable-script discovery
                    ↓
Abuse of a delegated service identity
                    ↓
Membership control over Infrastructure Operators
                    ↓
DCSync replication rights
                    ↓
Domain credential extraction and compromise validation
```

### Main Practice Areas

- NetNTLMv2 capture and offline password recovery.
- Authenticated LDAP and Active Directory enumeration.
- Kerberoasting and service-account analysis.
- WinRM-based lateral movement.
- Scheduled-task and writable execution-path enumeration.
- Local account and domain account ambiguity.
- BloodHound collection and attack-path validation.
- Delegated group-control abuse.
- DCSync rights analysis and controlled validation.
- Demonstrating domain compromise without relying on LSASS dumping.

### Lab Access

- **Lab overview:** [[03-labs/LAB-04-proving-grounds/00-lab-overview|00-lab-overview]]
- **Prepared lab:**
	- [Download COM-DC01 OVA](https://e.pcloud.link/publink/show?code=XZ7PEoZyyCoDOxY6yBAyJHNL0xOqmfomAs7)
	- [Download COM-FIELD01 OVA](https://e.pcloud.link/publink/show?code=XZrgEoZ0TYbsKyYAtzGLtFSOlWxXXPe5sAX)
	- [Download COM-TEMP01 OVA](https://e.pcloud.link/publink/show?code=XZagEoZ21pfoOc5VokgeVoUWDqpz7hSvIUy)
- **Manual reconstruction:** [[03-labs/LAB-04-proving-grounds/01-lab-guide|01-lab-guide]]
- **Back to:** [[#Contents|Contents]]

---

## Using the Lab Packages

### Prepared OVA Workflow

1. Download the selected lab package.
2. Verify the published SHA-256 checksum.
3. Extract the package if it contains multiple appliances.
4. Import each OVA into VirtualBox.
5. Confirm that every adapter uses the network type specified in the lab section.
6. Confirm the expected static IP addresses.
7. Start the systems in the order documented by the relevant guide.
8. Create a local clean-state snapshot before beginning exercises.

### Multi-VM Download Packaging

A consistent package layout is recommended:

```text
LAB_NAME_VERSION/
├── README.md
├── SHA256SUMS
├── appliances/
│   ├── MACHINE_1.ova
│   ├── MACHINE_2.ova
│   └── MACHINE_3.ova
└── supporting-files/
```

---

## Manual Lab Deployment

The files in `labs/shared/guides/` are the authoritative reconstruction documents. Use them when:

- the prepared appliance cannot be imported;
- a lab must be rebuilt from installation media;
- the vulnerable configuration must be reviewed or modified;
- a platform update changes the deployment process;
- an instructor must validate the complete environment;
- a clean replacement appliance must be produced.

| Lab                                  | Manual deployment guide                                                         |
| ------------------------------------ | ------------------------------------------------------------------------------- |
| File Transfers                       | [[03-labs/LAB-01-file-transfers/01-lab-guide\| Build guide]]                    |
| Scanning, Enumeration & Exploitation | [[03-labs/LAB-02-scanning-enumeration-exploitation/01-lab-guide\| Build guide]] |
| Play Ground                          | [[03-labs/LAB-03-play-ground/01-lab-guide\| Build guide]]                       |
| Proving Grounds                      | [[03-labs/LAB-04-proving-grounds/01-lab-guide\| Build guide]]                   |
