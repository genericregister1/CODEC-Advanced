---
id: EXT-001-STUDENT
title: EXT-001 croc Student Standalone Guide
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
  - croc
  - secure-transfer
  - student
extension: EXT-001-croc
delivery_required: false
student_self_study: true
student_export_depth: standalone
presentation_required: false
sensitivity: standard
student_execution_boundary: approved-course-scope
cadre_controlled_components:
  - relay-infrastructure
  - public-service-selection
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-17
---
# EXT-001 — croc Student Standalone Guide

> [!abstract] What this is
> `croc` is a command-line utility for transferring approved files, folders, and short text values between two authorized systems. The sender starts a transfer and receives a one-time code phrase. The receiver enters that code phrase to complete the encrypted transfer.

> [!danger] Authorized use only
> Use this workflow only inside approved course environments and only for files the instructor or rules of engagement allow you to move. Do not use `croc` to conceal data movement, bypass monitoring, or transfer data from public, third-party, corporate, or unapproved systems.

> [!info] How to use this extension
> This extension may or may not be delivered live during the course. It is still included in the student package as a standalone post-course reference. Use it only with approved systems, approved files, approved receivers, and approved transfer paths.

## How to Use This Extension

This guide is intentionally more detailed than a short quick reference. Course extensions are optional for live delivery, but the student package must still support later study and safe reuse inside authorized environments.

Use this extension in one of three ways:

| Situation | How to use this guide |
|---|---|
| Delivered live by cadre | Follow the instructor's assigned workflow and use this guide as your operating reference. |
| Not delivered live | Read the concept sections first, then practice only in a lab or cyber range where file movement is explicitly approved. |
| Used after the course | Treat the guide as a governance-backed workflow, not as general permission to move files in unrelated environments. |

> [!warning] No implied authorization
> Having this guide in the student package does not authorize external transfers, public relay use, third-party testing, or movement of sensitive data. Authorization must come from the active lab, rules of engagement, work order, or instructor direction.

## Standalone Learning Path

For self-study, move through the material in this order:

```text
1. Understand the transfer model and relay role.
2. Confirm the approved-use boundary.
3. Validate the binary and platform path.
4. Practice a small benign file transfer.
5. Add integrity verification and evidence logging.
6. Review relay-controlled operation.
7. Practice cleanup and error handling.
```

By the end, you should be able to explain when `croc` is appropriate, prepare a scoped transfer package, move it between approved endpoints, validate receipt, and document the transfer without expanding scope.

## 1. Concept Overview

`croc` is designed to make secure file movement operationally simple:

```text
Sender prepares approved package
        ↓
Sender runs croc send
        ↓
croc generates one-time code phrase
        ↓
Receiver enters the code phrase
        ↓
Receiver validates file integrity and records evidence
```

The code phrase is used to bootstrap an encrypted transfer. The relay helps the endpoints find each other or move data when direct connectivity is not practical. In controlled course or enterprise settings, use an instructor-approved relay whenever one is provided.


### Transfer Architecture

```mermaid
flowchart LR
    A[Sender: approved system] --> B[Prepare scoped package]
    B --> C[croc send]
    C --> D[One-time code phrase]
    D --> E[Approved channel]
    E --> F[Receiver enters code]
    C -. relay-assisted encrypted transfer .-> G[Approved relay path]
    G -. encrypted transfer .-> F
    F --> H[Validate hash and evidence]
```

The important operational lesson is that a secure transfer tool does not replace governance. The tool can protect the transfer channel, but it does not decide whether the file, receiver, relay path, or retention period is authorized.

### Operating Modes You May Encounter

| Mode | Student use | Governance note |
|---|---|---|
| Direct/simple transfer | Common for small approved lab files | Still requires approved sender, receiver, and file list. |
| Public relay path | Only if explicitly allowed | Many course networks block or discourage uncontrolled public relay use. |
| Private relay path | Preferred when provided | Gives the course team more control over routing and repeatability. |
| Self-hosted relay operation | Instructor-directed only | Students should not stand up relay infrastructure unless assigned. |
| Text transfer | Small benign snippets only | Never use for passwords, tokens, keys, or real sensitive content. |

## 2. Approved-Use Boundary

Use `croc` only when all statements are true:

- the sender is an assigned course system or another explicitly approved system;
- the receiver is known and authorized;
- the files are benign and scoped to the exercise;
- the transfer path is approved;
- the one-time code phrase is shared only through an approved channel; and
- the transfer is recorded in your lab notes or evidence log.

Do not include unrelated secrets, tokens, private keys, personal data, real organization data, or files from outside the assigned lab scope.


### Student Decision Gate

Before running any transfer command, answer these questions in your notes:

| Question | Required answer before proceeding |
|---|---|
| What file or folder is moving? | A named, approved transfer package. |
| Why is it moving? | A lab objective, evidence workflow, recovery need, or instructor direction. |
| Who receives it? | A known approved receiver or assigned course endpoint. |
| What route is allowed? | Direct, default relay, or private relay as defined by the instructor. |
| What proof is required? | Filename, hash, sender, receiver, purpose, and cleanup status. |

Stop if any answer is unknown, assumed, or outside the assigned environment.

## 3. Required Placeholders

Replace these placeholders with instructor-approved values:

| Placeholder | Meaning |
|---|---|
| `<TRANSFER_PACKAGE>` | File or archive approved for transfer |
| `<CODE_PHRASE>` | One-time code phrase generated by `croc` |
| `<APPROVED_RELAY_HOST>` | Instructor-approved relay hostname or IP address |
| `<APPROVED_RELAY_PORT>` | Instructor-approved relay TCP port, commonly one relay control port |
| `<APPROVED_RELAY_PASSWORD>` | Relay password if the private relay requires one |
| `<SENDER_SYSTEM>` | Approved sending endpoint |
| `<RECEIVER_SYSTEM>` | Approved receiving endpoint |

## 4. Prerequisites

Before using the tool:

1. Confirm both endpoints are approved for the activity.
2. Confirm the file list is approved.
3. Confirm whether Internet access is blocked or allowed for this exercise.
4. Confirm whether the instructor requires a private relay.
5. Confirm where the receiver should save the transferred file.
6. Record the purpose of the transfer in your notes.

## 5. Installation and Validation

Use the course-provided binary when available. If the instructor authorizes installation from operating-system repositories or upstream packages, use the appropriate method below.

### Linux

```bash
croc --version
```

If installation is authorized on an Internet-enabled build system:

```bash
curl https://getcroc.com | bash
croc --version
```

Other repository-specific package options may be used when approved by the instructor.

### macOS

```bash
brew install croc
croc --version
```

MacPorts may also be used when approved:

```bash
sudo port selfupdate
sudo port install croc
croc --version
```

### Windows

Package-manager options when approved:

```powershell
winget install schollz.croc
croc.exe --version
```

```powershell
choco install croc
croc.exe --version
```

```powershell
scoop install croc
croc.exe --version
```

Portable ZIP handling for a controlled tools folder:

```text
1. Obtain the instructor-approved Windows ZIP package.
2. Extract it to the approved tools directory.
3. Confirm that croc.exe is present.
4. Run croc.exe from that directory or add the directory to PATH.
5. Validate with croc.exe --version.
```

Common architecture mapping:

```text
Modern Windows 10/11 or Windows Server:  Windows-64bit
Legacy 32-bit Windows:                  Windows-32bit
Windows on ARM64:                       Windows-ARM64
```

### Optional source build

Use source builds only when the course owner or instructor requires supply-chain review.

```bash
git clone https://github.com/schollz/croc.git
cd croc
go build -o croc .
./croc --version
```

Record the source tag, build date, Go version, and file hash if you build the binary yourself.

## 6. Basic File Transfer

### Sender

On the sending system:

```bash
croc send <TRANSFER_PACKAGE>
```

`croc` displays a code phrase. Treat that code phrase as sensitive until the transfer completes.

Example shape:

```text
Sending '<TRANSFER_PACKAGE>'
Code is: <CODE_PHRASE>
On the other computer run:
    croc <CODE_PHRASE>
```

### Receiver

On the receiving system, either run `croc` and paste the code phrase when prompted:

```bash
croc
```

Or provide the code phrase directly:

```bash
croc <CODE_PHRASE>
```

On Windows from a portable directory:

```powershell
.\croc.exe <CODE_PHRASE>
```

Accept the file only if the filename, size, sender, and purpose match the expected transfer.

## 7. Send a Folder or Multiple Files

Send a folder:

```bash
croc send ./evidence-package
```

Send multiple files or folders together:

```bash
croc send file1.txt file2.txt screenshots logs
```

Prefer creating a dedicated transfer folder or archive so the receiver can validate the package clearly.

## 8. Recommended Course-Lab Workflow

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
- the destination is correct; and
- the transfer will be documented.

### Step 3 — Send the package

```bash
croc send transfer-package.zip
```

### Step 4 — Share the code phrase safely

Share `<CODE_PHRASE>` only through the instructor-approved channel. Do not post it in uncontrolled chats, tickets, public notes, screenshots, or shared documents.

### Step 5 — Receive the package

```bash
croc <CODE_PHRASE>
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

Evidence should show that the transfer was deliberate, scoped, and verified. Do not paste the one-time code phrase into your final report. Record enough metadata to reproduce the decision path without preserving sensitive transient values.

Use this evidence record:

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

## 9. Private Relay Usage

A private relay gives the organization more control over the transfer path, firewall policy, logging, and repeatability. Use it when the instructor provides a relay or when public relay usage is not approved.

```mermaid
sequenceDiagram
    participant S as Sender
    participant R as Approved Relay
    participant T as Receiver
    S->>R: Start encrypted transfer using approved relay
    T->>R: Join transfer with one-time code phrase
    R-->>S: Relay connectivity metadata and encrypted data path
    R-->>T: Relay connectivity metadata and encrypted data path
    T->>T: Verify file, hash, and evidence
```

### Sender through an approved relay

```bash
croc --relay "<APPROVED_RELAY_HOST>:<APPROVED_RELAY_PORT>" send <TRANSFER_PACKAGE>
```

### Receiver through the same approved relay

```bash
croc --relay "<APPROVED_RELAY_HOST>:<APPROVED_RELAY_PORT>"
```

Paste `<CODE_PHRASE>` when prompted.

### Disable local discovery when required

In monitored or tightly scoped lab environments, the instructor may require local discovery to be disabled so the transfer path is deliberate and documented.

>[!warning] Local Relay Discovery and Network Noise
>For authorized red-team or adversary-simulation exercises, default `croc` behavior is usually not an appropriate operational choice. Local discovery can generate noisy UDP broadcast traffic, and uncontrolled relay selection can create unnecessary exposure in network telemetry. When `croc` is approved for use, route transfers through an approved relay and disable local discovery so the transfer path is deliberate, documented, and aligned with the rules of engagement. 

```bash
croc --relay "<APPROVED_RELAY_HOST>:<APPROVED_RELAY_PORT>" send --no-local <TRANSFER_PACKAGE>
```

> [!note] Not a stealth setting
> Disabling local discovery reduces unnecessary local discovery behavior. It does not make activity invisible. Process execution, file access, relay traffic, DNS, and outbound connections may still be visible to monitoring controls.

## 10. Self-Hosted Relay Awareness

Students normally do not operate the relay unless directed. When cadre run a relay, the basic command is:

```bash
croc relay
```

Default relay operation commonly uses a small TCP port range. Use only the ports and host approved by the instructor.

A Docker-based relay may use a password-protected model:

```bash
docker run -d   -p 9009-9013:9009-9013   -e CROC_PASS='<APPROVED_RELAY_PASSWORD>'   docker.io/schollz/croc
```

Sender through the password-protected relay:

```bash
croc --pass <APPROVED_RELAY_PASSWORD>   --relay "<APPROVED_RELAY_HOST>:<APPROVED_RELAY_PORT>"   send <TRANSFER_PACKAGE>
```

Use this only when the instructor explicitly assigns relay operation.

## 11. Send Short Approved Text

For short, approved text snippets:

```bash
croc send --text "Approved test message"
```

Do not use text mode for passwords, tokens, real secrets, personal data, or anything outside the exercise scope.

## 12. Exclude Files from Folder Transfers

When sending a directory, exclude unnecessary content:

```bash
croc send --exclude "node_modules,.venv" ./project-folder
```

For exact file exclusions:

```bash
croc send --exclude-file "secrets.txt" ./project-folder
```

> [!warning] Exclusion is not review
> Exclusion flags help reduce accidental transfer size, but they do not replace manual review. Inspect the package before sending.

## 13. Receiving Safely on Linux and macOS

When the instructor provides a code phrase out of band, Linux and macOS receivers may reduce process-list exposure by using an environment variable:

```bash
CROC_SECRET="<CODE_PHRASE>" croc
```

This does not remove the need to protect the code phrase in notes, screenshots, shell history, or chat tools.

## 14. Practical Lab Scenario

```text
Sender:   <SENDER_SYSTEM>
Receiver: <RECEIVER_SYSTEM>
Relay:    optional <APPROVED_RELAY_HOST>:<APPROVED_RELAY_PORT>
File:     transfer-package.zip
```

Standard sender:

```bash
croc send transfer-package.zip
```

Standard receiver on Windows:

```powershell
.\croc.exe
```

Private relay sender:

```bash
croc --relay "<APPROVED_RELAY_HOST>:<APPROVED_RELAY_PORT>" send --no-local transfer-package.zip
```

Private relay receiver:

```powershell
.\croc.exe --relay "<APPROVED_RELAY_HOST>:<APPROVED_RELAY_PORT>"
```

## 15. Troubleshooting

### `croc` command not found

Linux/macOS:

```bash
which croc
croc --version
```

Windows PowerShell:

```powershell
where.exe croc
croc.exe --version
```

If using a portable Windows ZIP, run `croc.exe` from the extracted folder or add that folder to `PATH`.

### Transfer does not start

Check:

- both systems are online;
- the receiver entered the correct code phrase;
- the relay hostname and port are correct;
- local firewall rules allow the selected relay ports;
- proxy or egress controls are not blocking the connection; and
- public relay use has not been blocked by course policy.

### Private relay is unreachable

On the relay server, cadre may validate:

```bash
ps aux | grep croc
ss -lntp | grep 9009
sudo ufw status
```

As a student, report the error and wait for instructor direction rather than changing relay settings yourself.

### Wrong Windows binary

```powershell
$env:PROCESSOR_ARCHITECTURE
```

Mapping:

```text
AMD64  -> Windows-64bit
x86    -> Windows-32bit
ARM64  -> Windows-ARM64
```

## 16. Cleanup

After the transfer:

1. Confirm the receiver has the expected file.
2. Record the hash and purpose.
3. Remove temporary archives when the instructor authorizes cleanup.
4. Remove duplicate unpacked folders that are no longer required.
5. Do not leave code phrases in shared notes or screenshots.

Example cleanup:

```bash
rm -f transfer-package.zip
rm -rf transfer-package
```

## 17. Common Mistakes

- Sending a working directory without reviewing hidden files.
- Sharing the code phrase through an unapproved channel.
- Using a public relay when the exercise requires a private relay.
- Forgetting to verify the received hash.
- Confusing sender and receiver roles.
- Copying a code phrase into a screenshot or report.
- Treating `--no-local` as stealth rather than a routing-control option.

## 18. Summary

`croc` is a practical secure-transfer option for controlled course activity and post-course lab practice. Its value is operational simplicity: prepare a scoped package, start a send, share a one-time code phrase through an approved channel, receive the file, verify integrity, document the transfer, and clean up temporary artifacts. The workflow is only appropriate when the sender, receiver, data, and route are approved.
