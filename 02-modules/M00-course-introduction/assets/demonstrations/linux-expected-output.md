---
id: M00-ASSET-LINUX-OUTPUT
title: M00 Linux Expected Output
type: module-demonstration-output
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-24
tags: [m00, linux, expected-output]
module: M00
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-24
---

# M00 Linux Expected Output

Outputs are illustrative. Use the delivered Kali workstation as the source of truth.

## Identity

```text
$ whoami
student

$ id
uid=1000(student) gid=1000(student) groups=1000(student),27(sudo),...
```

Teaching point: identity and group membership explain many access decisions. They do not grant authorization beyond the course rules.

## Permissions

```text
$ ls -l briefing.txt
-rwxr-x--- 1 student student 128 Aug  3 10:20 briefing.txt
```

Expected interpretation: owner `rwx`, group `r-x`, others no access; octal `750`.

## Background job

```text
$ sleep 300 &
[1] 21452
$ jobs
[1]+  Running                 sleep 300 &
$ kill %1
[1]+  Terminated              sleep 300
```

## Service inspection

```text
$ systemctl is-active ssh
inactive

$ systemctl status ssh --no-pager
○ ssh.service - OpenBSD Secure Shell server
     Loaded: loaded (...; disabled; preset: disabled)
     Active: inactive (dead)
```

Do not require this exact service state. Students interpret actual state; the instructor controls any state change.

## Pipeline

```text
$ grep 'state=ready' linux-text-processing-practice.txt | cut -d' ' -f4 | sort | uniq -c
      1 service=firefox
      1 service=obsidian
      1 service=terminal
      1 service=virtualbox
```
