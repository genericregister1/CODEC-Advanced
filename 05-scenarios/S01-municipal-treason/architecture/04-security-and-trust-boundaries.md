---
id: S01-DOC-015
title: S01 Security and Trust Boundaries
type: scenario-architecture
status: validated
version: "1.0.0"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-09-23
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-09-23
tags: [S01, architecture, security-boundaries, trust]
scenario: S01
---

# S01 — Security and Trust Boundaries

## Security design principle

Municipal Treason does not depend on a globally weak enterprise. The baseline keeps ordinary defensive controls enabled and creates **scoped, scenario-critical weaknesses or relationships** that students must discover and reason about.

## Hard boundaries

1. **A/B/C syndicate boundary** — no cross-syndicate routing, authentication, mutable-state access, recovery coupling, or shared credentials before Day 15.
2. **Fake Internet to AD boundary** — public web and simulated-Internet access never provide direct AD/DC/SMB/LDAP/Kerberos reachability.
3. **Wi-Fi to Windows host/AD boundary** — the team Wi-Fi can reach the intended `PLS-ROZ-01` radio application but not Windows management or direct AD services.
4. **Radio Linux pivot boundary** — `RPI-ROZ-CTRL` can provide controlled routed/proxied own-AD reachability but is not a domain member or unrestricted bridge.
5. **Windows L2 / scoped-name-resolution boundary** — the later LLMNR/NetNTLM condition exists only in an intended Windows-side syndicate-local context and is invisible from the Linux pivot.
6. **Management/control boundary** — Proxmox, orchestration, management Wi-Fi, backup/recovery and cadre control are outside student scope.
7. **Final-objective boundary** — the combined Day-15/16 non-AD LAN is inaccessible before the gate and has no route/trust back to A/B/C municipal AD.

## Baseline defensive posture

The canonical AD environment retains:

- Windows Defender and Windows Firewall;
- Windows LAPS / no intended local-admin password reuse;
- SMBv1 disabled;
- SMB signing;
- LDAP signing/channel binding as applicable;
- NTLM restriction consistent with the designed scoped credential-transition event;
- LLMNR enabled by design, with useful name-resolution events controlled by stage and position;
- restricted server RDP/admin paths;
- separate standard and privileged IT identities;
- logging/auditing;
- no passwords in baseline scripts; and
- AD CS present only for infrastructure certificate support, with no vulnerable templates or ESC-style certificate abuse path.

## Intentional S01 security conditions

The following are design state, not claims about any real organization:

- an intentionally vulnerable public CMS/VPS opportunity exists for Day 10; exact vulnerability is Pass 2;
- the VPS can yield the own-syndicate Wi-Fi credential and a clue about default domain credentials;
- `dana.cutova` supports a deliberately limited later regular-user/workstation state;
- `elena.blazkova` is the radio-operator identity with local-admin relevance on `PLS-ROZ-01`;
- a deterministic, syndicate-local **Windows-side** LLMNR/NetNTLM transition is required later, while premature or unintended useful name-resolution events remain prohibited;
- `zuzana.kustarova` has a narrow matrika/registry archive-write relationship;
- `lucia.novakova` has the separate archive-manager/secretariat workstation relationship;
- `stefan.sykora` has the intentionally implemented reset/control relationship to `svc_backup_ops`, enabling late domain-impact validation through a controlled non-protected service identity without making the mayor directly Domain Admin.

## No-trust assumptions

- no A/B/C inter-domain trust;
- no trust to the public VPS;
- no trust to `RPI-ROZ-CTRL` as a domain member because it is not joined;
- no automatic trust to Obecné lesy, INFO KANÁL, ZŠ s MŠ, or other external organizations;
- no trust from final-objective LAN into municipal AD.

## Prohibited shortcuts

Range validation must reject any state that creates:

- a direct fake-Internet-to-AD path;
- Wi-Fi-to-AD routing through `PLS-ROZ-01`;
- Wi-Fi-side SMB/RDP/WinRM exposure on `PLS-ROZ-01` unless later deliberately designed;
- a cross-syndicate credential or route;
- Pi visibility of the later Windows scoped-name-resolution event;
- premature or unintended useful LLMNR/NBNS/NetNTLM events outside the approved Windows-side stage;
- Wi-Fi handshake/PSK cracking as a required or intentionally supported bypass of the VPS-derived credential progression;
- direct modification of protected built-in privileged groups through the mayor delegation; or
- early access to the Day-15 final objective.
