---
id: CHEAT-00
title: Common Cheatsheets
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

# Common Cheatsheets

> [!abstract] Purpose
> Reusable technical references shared across multiple labs. These notes contain general methodology, syntax, and validation patterns. They do not replace a lab guide, quick reference, validation checklist, or walkthrough.

> [!warning] Authorized use only
> Use all offensive-security commands only in systems and networks for which explicit authorization has been granted.

## Contents

1. [[06-resources/shared-quick-reference/common-cheatsheets/01-lab-networking-and-connectivity|Lab Networking and Connectivity]]
2. [[06-resources/shared-quick-reference/common-cheatsheets/02-nmap-scanning|Nmap Scanning]]
3. [[06-resources/shared-quick-reference/common-cheatsheets/03-service-enumeration-workflow|Service Enumeration Workflow]]
4. [[06-resources/shared-quick-reference/common-cheatsheets/04-smb-rpc-and-windows-file-sharing|SMB, RPC and Windows File Sharing]]
5. [[06-resources/shared-quick-reference/common-cheatsheets/05-http-https-and-webdav|HTTP, HTTPS and WebDAV]]
6. [[06-resources/shared-quick-reference/common-cheatsheets/06-ftp-ssh-scp-and-raw-transfers|FTP, SSH, SCP and Raw Transfers]]
7. [[06-resources/shared-quick-reference/common-cheatsheets/07-netexec|NetExec]]
8. [[06-resources/shared-quick-reference/common-cheatsheets/08-impacket|Impacket]]
9. [[06-resources/shared-quick-reference/common-cheatsheets/09-active-directory-and-ldap-enumeration|Active Directory and LDAP Enumeration]]
10. [[06-resources/shared-quick-reference/common-cheatsheets/10-kerberos-kerberoasting-and-hashcat|Kerberos, Kerberoasting and Hashcat]]
11. [[06-resources/shared-quick-reference/common-cheatsheets/11-responder-ntlm-and-name-resolution|Responder, NTLM and Name Resolution]]
12. [[06-resources/shared-quick-reference/common-cheatsheets/12-winrm-and-evil-winrm|WinRM and Evil-WinRM]]
13. [[06-resources/shared-quick-reference/common-cheatsheets/13-bloodhound-and-ad-attack-paths|BloodHound and AD Attack Paths]]
14. [[06-resources/shared-quick-reference/common-cheatsheets/14-ad-acls-delegation-and-dcsync|AD ACLs, Delegation and DCSync]]
15. [[06-resources/shared-quick-reference/common-cheatsheets/15-adcs-certificates-and-ldaps|AD CS, Certificates and LDAPS]]
16. [[06-resources/shared-quick-reference/common-cheatsheets/16-windows-host-enumeration|Windows Host Enumeration]]
17. [[06-resources/shared-quick-reference/common-cheatsheets/17-linux-host-and-service-enumeration|Linux Host and Service Enumeration]]
18. [[06-resources/shared-quick-reference/common-cheatsheets/18-packet-capture-and-traffic-analysis|Packet Capture and Traffic Analysis]]
19. [[06-resources/shared-quick-reference/common-cheatsheets/19-evidence-handling-reporting-and-reset|Evidence Handling, Reporting and Reset]]

## Document Boundaries

| Document type | Responsibility |
|---|---|
| Lab guide | Build, configure, troubleshoot, validate, and reset a specific lab |
| Quick reference | Lab-specific commands and operational reminders |
| Validation checklist | Prove that a lab starts in the intended state |
| Common cheatsheet | Reusable tool or technique reference across multiple labs |
| Walkthrough | Exact solution path and answers; keep separate |

## Usage Pattern

```text
Read the lab brief
        ↓
Use the lab quick reference
        ↓
Open a common cheatsheet for tool syntax
        ↓
Capture evidence and record conclusions
        ↓
Use the validation/reset documents when finished
```

## Maintenance Rules

- Keep commands generic by using placeholders such as `<TARGET>`, `<DOMAIN>`, and `<USER>`.
- Do not embed lab credentials or exact solution paths.
- Prefer commands that save output to files.
- Verify version-sensitive switches with `--help` before use.
- Record material behavioral changes when tools are updated.
- Use FQDN, NetBIOS name, local account notation, and IP addresses deliberately.
