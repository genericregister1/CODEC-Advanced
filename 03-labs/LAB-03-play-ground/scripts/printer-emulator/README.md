---
id: LAB-03-PRINTER-EMULATOR-README
title: LAB-03 Printer Emulator Scripts
type: lab-script-readme
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-12
tags: [lab-03, printer, passback, scripts]
lab: LAB-03
modules: [M06]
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
