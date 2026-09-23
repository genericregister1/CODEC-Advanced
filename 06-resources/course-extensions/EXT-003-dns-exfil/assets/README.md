---
id: EXT-003-ASSETS
title: EXT-003 DNS Exfiltration Assets README
type: course-extension-assets-readme
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-09-23
tags: [course-extension, dns, assets, cadre]
extension: EXT-003-dns-exfil
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-09-23
---

# EXT-003 Assets

This directory is reserved for extension-specific assets used by the DNS exfiltration course extension.

Approved asset examples:

```text
sanitized diagrams of DNS resolution flow
lab-only zone diagrams
student evidence templates
screenshots with no real domains, IPs, users, or secrets
approved synthetic label lists
```

Do not store:

```text
real DNS logs
real customer data
credentials
tokens
private keys
public infrastructure secrets
unapproved screenshots
payloads or runnable exfiltration scripts
```

Student-safe assets must be placed under `assets/approved-student-assets/` and reviewed before export.
