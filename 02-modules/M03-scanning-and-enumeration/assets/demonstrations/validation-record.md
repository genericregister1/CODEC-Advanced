---
id: M03-DEMO-VALIDATION-RECORD
title: M03 Technical Validation Record
type: validation-record
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-03
tags: [m03, validation, lab-02]
module: M03
---

# M03 Technical Validation Record

| Item | Value |
|---|---|
| Date | 2026-08-03 |
| Nmap | 7.99 |
| Validation source | Temporary Kali VM, `10.10.7.40/24` |
| Authoritative classroom source | Bare-metal Kali, `10.10.7.1/24` recommended |
| Network | `10.10.7.0/24` host-only |
| Windows | `10.10.7.10` |
| LinuxServices | `10.10.7.20` |
| Kioptrix | `10.10.7.30` |
| XML parse result | All eleven Nmap XML files parsed successfully |
| Overall | Pass with qualifications |

Qualifications:

- Nmap did not establish an exact Kioptrix Samba version.
- Searchsploit candidate output was not included in the validation archive.
- Target clocks are not authoritative activity timestamps.
- Windows dynamic RPC listeners may vary.
- The validation source configuration is not the classroom source design.
