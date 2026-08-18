---
id: EXT-002-STUDENT
title: EXT-002 Magic Wormhole Student Standalone Guide
type: course-extension-student-quickstart
status: validated
version: "1.0.0"
owner: TCOD
audience:
  - student
export: include
last_reviewed: 2026-08-17
tags:
  - course-extension
  - magic-wormhole
  - secure-transfer
  - student
extension: EXT-002-wormhole
delivery_required: false
student_self_study: true
student_export_depth: standalone
presentation_required: false
sensitivity: standard
student_execution_boundary: approved-course-scope
cadre_controlled_components:
  - mailbox-server-operation
  - transit-relay-operation
  - tor-mode-approval
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-17
---
# EXT-002 — Magic Wormhole Student Standalone Guide

> [!abstract] What this is
> Magic Wormhole is a command-line utility for transferring approved files, directories, and short text messages between authorized systems. The sender receives a short single-use wormhole code, and the receiver uses that code to complete the encrypted transfer.

> [!danger] Authorized use only
> Use this workflow only inside approved course environments and only for files the instructor or rules of engagement allow you to move. Do not use Magic Wormhole to conceal data movement, bypass monitoring, or transfer data from public, third-party, corporate, or unapproved systems.

> [!info] How to use this extension
> This extension may or may not be delivered live during the course. It remains part of the student package so you can study the workflow later and apply it only in approved lab, cyber-range, or rules-of-engagement scope.

## How to Use This Extension

This guide is a standalone student reference, not a short reminder card. It explains the operating model, approved-use boundary, transfer workflow, controlled relay options, troubleshooting, cleanup, and evidence expectations.

Use it in one of three ways:

| Situation | How to use this guide |
|---|---|
| Delivered live by cadre | Follow the assigned workflow and use the guide to validate commands, roles, and evidence. |
| Not delivered live | Work through the concept sections first, then practice only inside an approved lab with benign files. |
| Used after the course | Treat the material as a controlled workflow for authorized environments, not as permission to transfer data elsewhere. |

> [!warning] No implied authorization
> Possessing the guide does not approve use of public services, Tor, standalone executables, or external transfers. The active lab plan, rules of engagement, or instructor direction must approve the sender, receiver, data, and route.

## Standalone Learning Path

For self-study, move through the material in this order:

```text
1. Understand the sender/receiver code model.
2. Understand Mailbox Server and Transit Relay roles.
3. Confirm the approved-use boundary.
4. Validate the installed client.
5. Practice a small benign file transfer.
6. Add integrity verification and evidence logging.
7. Review controlled relay behavior and local-listener constraints.
8. Practice cleanup and troubleshooting.
```

By the end, you should be able to explain Magic Wormhole's transfer architecture, identify which service roles are involved, complete a scoped transfer, verify the result, and document the activity without expanding authorization.

## 1. Concept Overview

Magic Wormhole uses the `wormhole` command.

Standard workflow:

```text
Sender prepares approved package
        ↓
Sender runs wormhole send
        ↓
Magic Wormhole generates a one-time code
        ↓
Receiver runs wormhole receive with that code
        ↓
Receiver validates file integrity and records evidence
```

Magic Wormhole has two important service roles:

| Role | Purpose |
|---|---|
| Mailbox Server | Initial rendezvous, code exchange, and control messages |
| Transit Relay | Bulk transfer assistance when direct connectivity is unavailable |

The tool normally attempts direct connectivity and may fall back to a transit relay. In controlled course or enterprise settings, use the relay path the instructor approves.


### Transfer Architecture

```mermaid
flowchart LR
    A[Sender: approved system] --> B[wormhole send]
    B --> C[Single-use wormhole code]
    C --> D[Approved communication channel]
    D --> E[Receiver: wormhole receive]
    B -. rendezvous/control .-> M[Mailbox Server]
    E -. rendezvous/control .-> M
    B -. direct or relay-assisted bulk data .-> T[Transit path]
    T -. encrypted transfer .-> E
    E --> F[Validate hash and record evidence]
```

Magic Wormhole is useful because the two endpoints do not need pre-shared accounts, SSH keys, or long-lived credentials. The short wormhole code is still sensitive until the transfer completes, and the transfer route must still be authorized.

### Service Roles at a Glance

| Component | What it does | Student operating rule |
|---|---|---|
| Wormhole code | Links sender and receiver for one transfer | Share only through the approved channel. |
| Mailbox Server | Coordinates rendezvous and control messages | Use the default or custom server only when approved. |
| Transit Relay | Assists bulk transfer when direct connectivity fails | Use the instructor-provided relay when required. |
| Direct listener | May support direct endpoint connectivity | Disable with `--no-listen` only when assigned. |
| Tor mode | Routes through Tor-related options | Cadre-controlled; do not use unless explicitly approved. |

## 2. Approved-Use Boundary

Use Magic Wormhole only when all statements are true:

- the sender is an assigned course system or another explicitly approved system;
- the receiver is known and authorized;
- the files are benign and scoped to the exercise;
- the Mailbox Server and Transit Relay path are approved;
- the wormhole code is shared only through an approved channel; and
- the transfer is recorded in your lab notes or evidence log.

Do not include unrelated secrets, tokens, private keys, personal data, real organization data, or files from outside the assigned lab scope.


### Student Decision Gate

Before running any transfer command, answer these questions in your notes:

| Question | Required answer before proceeding |
|---|---|
| What file or folder is moving? | A named, approved transfer package. |
| Why is it moving? | A lab objective, evidence workflow, recovery need, or instructor direction. |
| Who receives it? | A known approved receiver or assigned course endpoint. |
| Which service path is approved? | Default path, custom Mailbox Server, custom Transit Relay, or both. |
| What proof is required? | Filename, hash, sender, receiver, purpose, and cleanup status. |

Stop if any answer is unknown, assumed, or outside the assigned environment.

## 3. Required Placeholders

| Placeholder | Meaning |
|---|---|
| `<TRANSFER_PACKAGE>` | File or archive approved for transfer |
| `<WORMHOLE_CODE>` | One-time code generated by Magic Wormhole |
| `<APPROVED_MAILBOX_HOST>` | Approved Mailbox Server hostname or IP address |
| `<APPROVED_MAILBOX_PORT>` | Approved Mailbox Server TCP port |
| `<APPROVED_TRANSIT_HOST>` | Approved Transit Relay hostname or IP address |
| `<APPROVED_TRANSIT_PORT>` | Approved Transit Relay TCP port |
| `<SENDER_SYSTEM>` | Approved sending endpoint |
| `<RECEIVER_SYSTEM>` | Approved receiving endpoint |

## 4. Prerequisites

Before using the tool:

1. Confirm both endpoints are approved.
2. Confirm the transfer package contains only approved files.
3. Confirm whether Internet access is blocked or allowed for the exercise.
4. Confirm whether the instructor requires a controlled Mailbox Server or Transit Relay.
5. Confirm the receiver destination folder.
6. Record the purpose of the transfer in your notes.

## 5. Installation and Validation

Use the course-provided binary when available. If the instructor authorizes installation from package repositories, use the appropriate method below.

### Linux

Debian, Ubuntu, Kali, and related distributions:

```bash
sudo apt update
sudo apt install magic-wormhole
wormhole --version
```

### macOS

```bash
brew install magic-wormhole
wormhole --version
```

### Windows

Winget:

```powershell
winget install -e --id magic-wormhole.magic-wormhole
wormhole --version
```

Chocolatey:

```powershell
choco install magic-wormhole
wormhole --version
```

### Portable Windows executable handling

If the instructor provides a standalone `wormhole.exe` package:

```text
1. Store wormhole.exe in the approved tools directory.
2. Validate the file hash if a checksum is provided.
3. Run it from the extracted location or add the directory to PATH.
4. Confirm the installed version with wormhole --version.
```

```powershell
.\wormhole.exe --version
Get-FileHash .\wormhole.exe -Algorithm SHA256
```

> [!warning] Standalone executable control
> Do not download or distribute unverified executables during course activity. Use package-manager installation or an internally approved copy with documented version, source, hash, and approval date.

### Python package installation

For user-level or virtual-environment installation when approved:

```bash
python3 -m pip install --user magic-wormhole
~/.local/bin/wormhole --version
```

Virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
python -m pip install --upgrade pip
python -m pip install magic-wormhole
wormhole --version
```

Avoid `sudo pip` on lab systems unless the instructor explicitly directs it.

## 6. Basic File Transfer

### Sender

```bash
wormhole send <TRANSFER_PACKAGE>
```

Magic Wormhole displays a wormhole code.

Example shape:

```text
Sending file named '<TRANSFER_PACKAGE>'
Wormhole code is: <WORMHOLE_CODE>
On the other computer, run:
    wormhole receive <WORMHOLE_CODE>
```

### Receiver

Prompted receive:

```bash
wormhole receive
```

Then enter `<WORMHOLE_CODE>` when prompted.

Direct receive:

```bash
wormhole receive <WORMHOLE_CODE>
```

Windows portable executable:

```powershell
.\wormhole.exe receive <WORMHOLE_CODE>
```

Accept the file only if the filename, size, sender, and purpose match the expected transfer.

## 7. Send a Directory

```bash
wormhole send ./evidence-package
```

Receiver:

```bash
wormhole receive
```

## 8. Send a Short Text Message

```bash
wormhole send --text "Approved test message"
```

Receiver:

```bash
wormhole receive
```

Do not use text mode for passwords, tokens, real secrets, personal data, or content outside the exercise scope.

## 9. Receiver Allocates the Code

Magic Wormhole can also work with the receiver allocating the code first. This is useful when the receiver requests a file and wants to provide the code to the sender.

Receiver:

```bash
wormhole receive --allocate
```

Sender:

```bash
wormhole send --code <WORMHOLE_CODE> <TRANSFER_PACKAGE>
```

Use this only when the workflow is instructor-approved.

## 10. Recommended Course-Lab Workflow

### Step 1 — Prepare the transfer package

```bash
mkdir transfer-package
cp report.txt transfer-package/
cp screenshot.png transfer-package/
zip -r transfer-package.zip transfer-package/
```

### Step 2 — Confirm scope

Before sending, confirm:

- the files are approved for transfer;
- no unrelated credentials, tokens, private keys, personal data, or real operational data are included;
- the receiver is authorized;
- the transfer destination is correct; and
- the transfer will be documented.

### Step 3 — Send the package

```bash
wormhole send transfer-package.zip
```

### Step 4 — Share the wormhole code safely

Share `<WORMHOLE_CODE>` only through the instructor-approved channel. Do not post it in uncontrolled chats, tickets, public notes, screenshots, or shared documents.

### Step 5 — Receive the package

```bash
wormhole receive <WORMHOLE_CODE>
```

### Step 6 — Verify the result

Linux/macOS:

```bash
ls -lh transfer-package.zip
sha256sum transfer-package.zip
```

Windows PowerShell:

```powershell
Get-Item .\transfer-package.zip
Get-FileHash .\transfer-package.zip -Algorithm SHA256
```

### Step 7 — Record the transfer

Evidence should show that the transfer was deliberate, scoped, and verified. Do not paste the wormhole code into final reports or shared notes. Record enough metadata to show what moved, why it moved, where it went, and how integrity was verified.

```text
Date:
Sender:
Receiver:
Filename:
Hash:
Purpose:
Authorization reference:
Cleanup completed: yes/no
```

## 11. Controlled Relay Path

Use controlled relay settings when the instructor provides them or when default public services are not approved.

```mermaid
sequenceDiagram
    participant S as Sender
    participant M as Approved Mailbox Server
    participant R as Approved Transit Relay
    participant T as Receiver
    S->>M: Rendezvous using wormhole code
    T->>M: Rendezvous using same wormhole code
    S-->>R: Bulk transfer path if direct connection is unavailable or disallowed
    R-->>T: Relay-assisted encrypted transfer
    T->>T: Validate file, hash, and evidence
```

### Custom Mailbox Server

Sender:

```bash
wormhole --relay-url=ws://<APPROVED_MAILBOX_HOST>:<APPROVED_MAILBOX_PORT>/v1 send <TRANSFER_PACKAGE>
```

Receiver:

```bash
wormhole --relay-url=ws://<APPROVED_MAILBOX_HOST>:<APPROVED_MAILBOX_PORT>/v1 receive
```

### Custom Transit Relay

Sender:

```bash
wormhole --transit-helper=tcp:<APPROVED_TRANSIT_HOST>:<APPROVED_TRANSIT_PORT> send <TRANSFER_PACKAGE>
```

Receiver:

```bash
wormhole --transit-helper=tcp:<APPROVED_TRANSIT_HOST>:<APPROVED_TRANSIT_PORT> receive
```

### Mailbox and Transit together

Sender:

```bash
wormhole   --relay-url=ws://<APPROVED_MAILBOX_HOST>:<APPROVED_MAILBOX_PORT>/v1   --transit-helper=tcp:<APPROVED_TRANSIT_HOST>:<APPROVED_TRANSIT_PORT>   send <TRANSFER_PACKAGE>
```

Receiver:

```bash
wormhole   --relay-url=ws://<APPROVED_MAILBOX_HOST>:<APPROVED_MAILBOX_PORT>/v1   --transit-helper=tcp:<APPROVED_TRANSIT_HOST>:<APPROVED_TRANSIT_PORT>   receive
```

## 12. Direct Connection Hints and `--no-listen`

Magic Wormhole file-transfer mode may attempt direct connectivity before relying on a Transit Relay. This can expose endpoint network hints to the peer and create visible direct TCP connection attempts in monitored environments.

> [!warning] Network Noise
> For authorized red-team or adversary-simulation exercises, default Magic Wormhole file-transfer behavior may not be an appropriate operational choice. By design, file-transfer mode can expose endpoint network hints to the peer and can create direct TCP connection attempts before relay fallback. When Magic Wormhole is approved for use, configure a controlled relay path, consider disabling local listening where appropriate, and document the transfer path in the rules of engagement.

To prevent Magic Wormhole from setting up a local TCP listener when the instructor requires it:

```bash
wormhole --no-listen send <TRANSFER_PACKAGE>
```

Receiver:

```bash
wormhole --no-listen receive
```

Controlled relay example:

```bash
wormhole   --relay-url=ws://<APPROVED_MAILBOX_HOST>:<APPROVED_MAILBOX_PORT>/v1   --transit-helper=tcp:<APPROVED_TRANSIT_HOST>:<APPROVED_TRANSIT_PORT>   --no-listen   send <TRANSFER_PACKAGE>
```

Receiver:

```bash
wormhole   --relay-url=ws://<APPROVED_MAILBOX_HOST>:<APPROVED_MAILBOX_PORT>/v1   --transit-helper=tcp:<APPROVED_TRANSIT_HOST>:<APPROVED_TRANSIT_PORT>   --no-listen   receive
```

> [!note] Not a stealth setting
> `--no-listen` reduces local listener exposure. It does not make activity invisible. Relay traffic, process execution, file access, DNS, and outbound connections may still be visible to monitoring controls.

## 13. Self-Hosted Server Awareness

Students normally do not operate Magic Wormhole infrastructure unless directed. Cadre may demonstrate the service roles.

### Mailbox Server concept

```bash
python3 -m venv /opt/wormhole-mailbox/venv
source /opt/wormhole-mailbox/venv/bin/activate
python -m pip install --upgrade pip
python -m pip install magic-wormhole-mailbox-server
twist wormhole-mailbox --usage-db=usage.sqlite
```

Client with custom Mailbox Server:

```bash
wormhole --relay-url=ws://<APPROVED_MAILBOX_HOST>:<APPROVED_MAILBOX_PORT>/v1 send <TRANSFER_PACKAGE>
```

### Transit Relay concept

```bash
sudo apt update
sudo apt install python3-pip python3-twisted
python3 -m pip install --user magic-wormhole-transit-relay
twistd3 transitrelay
```

Client with custom Transit Relay:

```bash
wormhole --transit-helper=tcp:<APPROVED_TRANSIT_HOST>:<APPROVED_TRANSIT_PORT> send <TRANSFER_PACKAGE>
```

Use these commands only when assigned by the instructor.

## 14. Tor Mode Boundary

Magic Wormhole supports Tor-related options, but Tor use must be explicitly approved before being introduced into any course, corporate, or government network.

Do not use these options unless the instructor specifically directs them:

```bash
wormhole send --tor <TRANSFER_PACKAGE>
wormhole send --tor --launch-tor <TRANSFER_PACKAGE>
```

> [!danger] Written approval required
> Tor changes the network and monitoring posture of the exercise. Do not enable it for convenience or experimentation.

## 15. Version and Security Hygiene

Validate the installed version before use:

```bash
wormhole --version
```

Use the version approved for the course environment. Cadre may require an updated package if a version-specific issue affects receiving, output handling, relay behavior, or platform compatibility.

Python upgrade path when authorized:

```bash
python -m pip install --upgrade magic-wormhole
```

## 16. Practical Lab Scenario

```text
Sender:   <SENDER_SYSTEM>
Receiver: <RECEIVER_SYSTEM>
Relay:    optional controlled Mailbox Server and Transit Relay
File:     transfer-package.zip
```

Standard sender:

```bash
wormhole send transfer-package.zip
```

Standard Windows receiver:

```powershell
.\wormhole.exe receive
```

Controlled relay sender:

```bash
wormhole   --relay-url=ws://<APPROVED_MAILBOX_HOST>:<APPROVED_MAILBOX_PORT>/v1   --transit-helper=tcp:<APPROVED_TRANSIT_HOST>:<APPROVED_TRANSIT_PORT>   --no-listen   send transfer-package.zip
```

Controlled relay Windows receiver:

```powershell
.\wormhole.exe `
  --relay-url=ws://<APPROVED_MAILBOX_HOST>:<APPROVED_MAILBOX_PORT>/v1 `
  --transit-helper=tcp:<APPROVED_TRANSIT_HOST>:<APPROVED_TRANSIT_PORT> `
  --no-listen `
  receive
```

## 17. Troubleshooting

### `wormhole` command not found

Linux/macOS:

```bash
which wormhole
wormhole --version
```

Windows PowerShell:

```powershell
where.exe wormhole
wormhole --version
```

Portable executable:

```powershell
.\wormhole.exe --version
```

### Transfer does not start

Check:

- both systems are online;
- the receiver entered the correct wormhole code;
- both endpoints can reach the same Mailbox Server;
- firewall or proxy controls are not blocking outbound connections;
- the Transit Relay is reachable if direct connectivity fails; and
- the installed version is approved for the exercise.

### Custom Mailbox Server is unreachable

Cadre may check:

```bash
nc -vz <APPROVED_MAILBOX_HOST> <APPROVED_MAILBOX_PORT>
ps aux | grep wormhole-mailbox
```

### Custom Transit Relay is unreachable

Cadre may check:

```bash
nc -vz <APPROVED_TRANSIT_HOST> <APPROVED_TRANSIT_PORT>
ps aux | grep transitrelay
tail -f twistd.log
```

### Windows executable does not run

```powershell
$env:PROCESSOR_ARCHITECTURE
Get-FileHash .\wormhole.exe -Algorithm SHA256
.\wormhole.exe --version
```

If the binary is blocked by Windows Attachment Manager, unblock it only after validating source and hash and only when the instructor approves:

```powershell
Unblock-File .\wormhole.exe
```

## 18. Cleanup

After the transfer:

1. Confirm the receiver has the expected file.
2. Record the hash and purpose.
3. Remove temporary archives when the instructor authorizes cleanup.
4. Remove duplicate unpacked folders that are no longer required.
5. Do not leave wormhole codes in shared notes or screenshots.

```bash
rm -f transfer-package.zip
rm -rf transfer-package
```

## 19. Common Mistakes

- Sending a working directory without reviewing hidden files.
- Sharing the wormhole code through an unapproved channel.
- Mixing default services with custom relay options between sender and receiver.
- Forgetting that the Mailbox Server and Transit Relay are different roles.
- Treating `--no-listen` as stealth rather than a listener-control option.
- Forgetting to verify the received hash.
- Using Tor options without explicit approval.

## 20. Summary

Magic Wormhole is a mature secure-transfer utility for approved file, directory, and text movement in course labs and other explicitly authorized environments. Its key operational value is the short single-use code that lets two endpoints establish an encrypted transfer without pre-existing accounts, SSH keys, or shared credentials. In course use and post-course self-study, keep the workflow bounded: confirm scope, send only approved material, use approved service paths, verify integrity, document the transfer, and clean up temporary artifacts.
