---
id: M11-PERSISTENCE-DEMO-FLOW
title: M11 Persistence Demo Flow
type: instructor-demo-flow
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-07
tags: [instructor-only, persistence-awareness, placeholders, lab-03]
module: M11
---

# M11 Persistence Demo Flow

> [!danger] Instructor-only
> This flow is placeholder-governed. Do not expand placeholders into real persistence code or student technique steps in repository source.

## Demonstration Frame

Use the name:

```text
Persistence awareness demonstration
```

Do not use:

```text
Persistence technique lab
```

The demonstration may show a simple, noisy, unrealistic durable access concept in LAB-03. Students observe, validate approved indicators, collect evidence, and stop. Student follow-along is allowed only when time permits and the approved artifact is hosted through the shared course Gitea workflow.

## creator.ps1

```powershell
<PLACEHOLDER - CONTENT FOR PS1 persistence script>
```

## upload

```text
<PLACEHOLDER - EVIL-WINRM , UPLOAD SCRIPT>
```

## setup

```powershell
<PLACEHOLDER - CODE FOR ADDING SCRIPT TO REGISTRY AND SCHEDULED TASKS>
```

## validation

```powershell
<PLACEHOLDER - CODE FOR VALIDATION OF SUCCESS>
```

## cleanup

```powershell
<PLACEHOLDER - CLEANUP, REMOVAL FROM REGISTRY>
```

## Instructor Demonstration Notes

If shown live, the instructor may demonstrate visible behavior from `hermanos-dc`:

1. Log on to `hermanos-dc`.
2. Open **Server Manager → Tools → Active Directory Users and Computers**.
3. Delete the instructor-created `super.admin` indicator user.
4. Wait for the approved scheduled behavior to rerun.
5. Show that `super.admin` is recreated.
6. Emphasize that the artifact is noisy, unrealistic, and not stealthy.
7. Remove the artifact or record LAB-03 retirement.

Do not add the actual script content or setup code to this file.

## Student Observation Boundary

Students may record:

- the demonstration name;
- the host;
- the visible indicator;
- the interruption observed;
- the behavior observed;
- the cleanup or retirement state; and
- the non-expansion statement.

Students may not create, modify, or extend the mechanism.
