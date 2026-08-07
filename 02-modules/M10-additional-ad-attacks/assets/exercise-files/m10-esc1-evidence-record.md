---
id: M10-ESC1-EVIDENCE-RECORD
title: M10 ESC1 Evidence Record
type: exercise-file
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre, student]
export: include
last_reviewed: 2026-08-07
tags: [evidence, active-directory, ad-cs, esc1]
module: M10
---

# M10 ESC1 Evidence Record

> [!danger]
> Do not paste private keys, PFX contents, certificate blobs, tickets, tokens, hashes, passwords, or reusable authentication material into this record.

## Evidence Table

| Evidence field | Student entry |
|---|---|
| Date / time |  |
| Source system |  |
| Requester | `m10.certuser` |
| Certificate template | `CODEC-M10-UserAuth` |
| Requested identity | `g.fring` or instructor-approved identity |
| Validation target | Instructor-approved LAB-03 target |
| Placeholder used for requester context | `<PLACEHOLDER - CONFIRM M10 CERT REQUESTER CONTEXT>` |
| Placeholder used for template review | `<PLACEHOLDER - ENUMERATE OR DISPLAY CODEC-M10-USERAUTH TEMPLATE>` |
| Placeholder used for certificate request | `<PLACEHOLDER - REQUEST CERTIFICATE FOR APPROVED IDENTITY>` |
| Placeholder used for certificate authentication | `<PLACEHOLDER - AUTHENTICATE USING ISSUED CERTIFICATE MATERIAL>` |
| Placeholder used for approved validation | `<PLACEHOLDER - APPROVED G.FRING VALIDATION ACTION>` |
| Sensitive artifact reference | File path or placeholder reference only |
| Result | Success / failure / controlled partial result |
| Identity-context evidence |  |
| Interpretation |  |
| Stop note | No further action was taken after the approved validation action. |

## Required Interpretation

Answer in one or two sentences:

```text
m10.certuser was able to obtain authentication material for g.fring through a misconfigured certificate template, without knowing or cracking g.fring's password.
```

Adjust the sentence only if the instructor approved a comparison identity or if the practical resulted in a controlled partial result.
