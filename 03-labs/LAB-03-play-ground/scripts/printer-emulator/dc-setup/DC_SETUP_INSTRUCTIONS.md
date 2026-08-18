---
id: LAB-03-PRINTER-DC-SETUP
title: LAB-03 Printer Emulator DC Setup
type: lab-script-instructions
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-12
tags: [lab-03, printer, active-directory, setup]
lab: LAB-03
modules: [M06]
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-17
---

# Domain Controller Setup for the LAB-03 Linux Printer Emulator

## Purpose

This package prepares the LOSPOLLOS Active Directory side of the LAB-03 Linux printer emulator.

It creates or validates:

- a dedicated `svc_printer` domain user;
- a dedicated `Printer Emulator` organizational unit;
- a pre-staged `LOS-PRINTER` computer account;
- a DNS A record for `los-printer.lospollos.local`; and
- delegated permissions allowing `svc_printer` to manage only the `LOS-PRINTER` computer object.

It does not add `svc_printer` to Domain Admins, Administrators, Account Operators, or other privileged groups.

## Files

```text
setup_printer_emulator_dc.ps1
DC_SETUP_INSTRUCTIONS.md
```

## Default Values

```powershell
$ServiceSam     = "svc_printer"
$ComputerName   = "LOS-PRINTER"
$PrinterDnsName = "los-printer"
$PrinterIP      = "10.10.10.50"
$OuName         = "Printer Emulator"
```

The value of `$ComputerName` must match the Linux appliance hostname used for domain membership.

## Requirements

Run the script directly on `hermanos-dc` in an elevated Windows PowerShell console.

Required Windows modules:

```text
ActiveDirectory
DnsServer
```

## Run the Script

```powershell
Set-ExecutionPolicy Bypass -Scope Process -Force
cd C:\Path\To\printer_emulator_dc_setup
.\setup_printer_emulator_dc.ps1
```

The script prompts for the `svc_printer` password using a masked secure-string prompt. Use the cadre credential value assigned for LAB-03; do not place that value in student material or screenshots.

## Objects Created

```text
Domain root
└── OU=Printer Emulator
    ├── svc_printer
    └── LOS-PRINTER
```

DNS record:

```text
los-printer.lospollos.local -> 10.10.10.50
```

## Printer Web Interface Values

| Field | Value |
|---|---|
| DC hostname | `hermanos-dc` |
| DC IP | `10.10.10.10` |
| DNS domain | `lospollos.local` |
| NetBIOS domain | `LOSPOLLOS` |
| AD username | `svc_printer` |
| LDAP transport | `LDAP` |
| LDAP port | `389` |
| LDAP base DN | `DC=lospollos,DC=local` |
| Appliance hostname | `los-printer` |
| Printer DNS name | `los-printer.lospollos.local` |

> [!warning] Exercise transport
> LDAP/389 is the LAB-03 passback exercise mode. LDAPS/636 is not the baseline for the passback demonstration and should be treated only as defensive/compatibility context.
