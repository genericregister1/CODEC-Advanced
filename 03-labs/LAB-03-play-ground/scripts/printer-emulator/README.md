---
id: LAB-03-PRINTER-EMULATOR-README
title: LAB-03 Printer Emulator Scripts
type: lab-script-readme
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-12
tags: [lab-03, printer, passback, scripts]
lab: LAB-03
modules: [M06]
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-17
---

# LAB-03 Printer Emulator Scripts

This folder contains the Linux printer emulator support files for the LAB-03 M06 printer passback environment.

## Files

| File | Purpose |
|---|---|
| `install.sh` | Installs CUPS, Samba/Winbind, LDAP utilities, Flask, and the printer emulator service on the Debian VM |
| `app.py` | Flask-based local management interface for the printer emulator |
| `dc-setup/setup_printer_emulator_dc.ps1` | Prepares the LOSPOLLOS Active Directory side on `hermanos-dc` |
| `dc-setup/DC_SETUP_INSTRUCTIONS.md` | Cadre instructions for the domain-controller setup helper |

## LAB-03 Defaults

| Item | Value |
|---|---|
| Printer hostname | `los-printer` |
| Printer DNS name | `los-printer.lospollos.local` |
| Printer IP | `10.10.10.50/24` |
| Domain | `lospollos.local` |
| NetBIOS | `LOSPOLLOS` |
| DC | `hermanos-dc`, `10.10.10.10` |
| LDAP exercise transport | LDAP over TCP/389 |
| Service account | `svc_printer` |

LDAP/389 is the intentional passback exercise mode for LAB-03. LDAPS/636 is retained only as a defensive or compatibility discussion point.

## Execution Boundary

Run these scripts only inside the approved LAB-03 environment. Review the code before execution and record material changes in the lab guide or validation checklist.


# Linux Network Printer Emulator

A small Debian-based VirtualBox appliance that provides:

- A real CUPS network printer over IPP.
- CUPS-PDF output capture.
- A Flask configuration interface on TCP/8080.
- LDAP simple-bind testing with a stored AD service account.
- Samba/Winbind domain membership using RPC with Kerberos explicitly disabled.
- NTLMv2 credential validation through `ntlm_auth`.
- Optional SMB printer access through Samba.

## Intended environment

This package is designed for an isolated VirtualBox host-only lab. The Flask service runs as root because it must change the hostname, resolver, Samba configuration, CUPS queues, and system services.

The AD password is:

- entered through an HTML password field,
- never returned to the browser,
- stored in plaintext at `/etc/printer-emulator/config.json`,
- protected only by Linux file mode `0600`.

## Installation

1. Install Debian 12 minimal.
2. Temporarily attach a NAT adapter for package installation.
3. Copy `app.py` and `install.sh` to the VM.
4. Run:

```bash
chmod +x install.sh
sudo ./install.sh
```

5. Open `http://VM-IP:8080`.
6. Configure the AD and printer values.
7. Remove the temporary NAT adapter after installation.

## Network services

- TCP/8080: Flask configuration interface
- TCP/631: CUPS / IPP printer
- TCP/445: Samba print service
- LDAP/389 or LDAPS/636: outbound to the domain controller
- SMB/RPC/Netlogon ports: outbound to the domain controller for domain join and Winbind

## Important compatibility note

The domain membership uses:

```text
security = domain
net rpc join member --use-kerberos=off
```

This is deliberately a classic RPC/NTLM domain-member configuration. If a hardened domain blocks NTLM or legacy RPC domain joins, the join will fail by design. LDAP simple bind may also fail on TCP/389 when LDAP signing is required; select LDAPS/636 in the interface in that case.
