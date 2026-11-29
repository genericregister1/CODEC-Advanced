---
id: S01-DOC-015
title: S01 Security and Trust Boundaries
type: scenario-architecture
status: in-review
version: "1.0.1"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-11-29
tags: [S01, architecture, security-boundaries, trust]
scenario: S01
---

# S01 — Security and Trust Boundaries

## Security design principle

Municipal Treason does not depend on a globally weak enterprise. The baseline keeps ordinary defensive controls enabled and creates **scoped, scenario-critical weaknesses or relationships** that students must discover and reason about.

## Hard boundaries

1. **A/B/C syndicate boundary** — no cross-syndicate routing, unauthorized cross-team authentication, mutable-state access or recovery coupling before Day 15; selected credential *values* are deliberately reused across isolated forests.
2. **Fake Internet to AD boundary** — public web and simulated-Internet access never provide direct AD/DC/SMB/LDAP/Kerberos reachability.
3. **Wi-Fi to Windows host/AD boundary** — the team Wi-Fi can reach the intended `PLS-ROZ-01` radio application but not Windows management or direct AD services.
4. **Radio Linux pivot boundary** — `RPI-ROZ-CTRL` can provide controlled routed/proxied own-AD reachability but is not a domain member or unrestricted bridge.
5. **Windows mailbox / unwanted L2 boundary** — the intended Elena-domain-profile EML replaces the mandatory scoped event; Pi/Wi-Fi must not create unauthorized Windows-management or multicast shortcut paths.
6. **Management/control boundary** — Proxmox, orchestration, management Wi-Fi, backup/recovery and cadre control are outside student scope.
7. **Final-objective boundary** — the combined Day-15/16 non-AD LAN is inaccessible before the gate and has no route/trust back to A/B/C municipal AD.

## Baseline defensive posture

Original intended defensive baseline (some controls intentionally differ or have not been comprehensively audited):

- Defender/Windows Firewall as design controls; the B physical ROZ diagnostic showed disabled profiles, and estate-wide state is not attested;
- intentionally reused `buildadmin` local account on ten virtual workstations/forest (A secret distinct; B/C common); LAPS/no-reuse is not a validated universal baseline;
- SMBv1 disabled in sampled endpoint tests (not an all-guest protocol inventory);
- SMB signing not required in sampled systems (not a universal enforced setting);
- LDAP signing/channel binding posture requires a separate complete all-forest audit;
- NTLM posture as independently audited; no mandatory NetNTLM event;
- LLMNR historical design not freshly attested; no mandatory credential event; unintended early exposures remain prohibited;
- restricted approved administrative sources as the intended boundary, with Case B WinRM an exercise exception and Case A effective exposure unresolved;
- separate standard and privileged IT identities;
- logging/auditing required for delivery but unverified fleet-wide;
- no passwords in baseline scripts; and
- AD CS present only for infrastructure certificate support, with no vulnerable templates or ESC-style certificate abuse path.

## Intentional S01 security conditions

The following are design state, not claims about any real organization:

- the course requires a vulnerable public CMS/VPS opportunity on Day 10; its live deployment/SQLi path is not yet demonstrated by the enterprise handover;
- the designed VPS artifact yields the own-syndicate Wi-Fi credential and Dana default-domain-password clue, pending live content/access proof;
- `dana.cutova` supports a deliberately limited later regular-user/workstation state;
- `elena.blazkova` is the radio-operator identity with local-admin relevance on `PLS-ROZ-01`;
- the intended Windows credential clue resides in Elena ordinary domain-profile EML; current secret-content correspondence was waived; unintended name-resolution and management exposure remain prohibited;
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
- unintended Pi-side Windows multicast/name-resolution visibility;
- unintended LLMNR/NBNS/NetNTLM shortcut exposure in any stage; no mandated planned event;
- Wi-Fi handshake/PSK cracking as a required or intentionally supported bypass of the VPS-derived credential progression;
- direct modification of protected built-in privileged groups through the mayor delegation; or
- early access to the Day-15 final objective.

## 27 November 2026 implementation reconciliation

**Training exceptions:** actual `buildadmin` reuse is limited to ten virtual workstations per forest; selected local/domain targets and Pi app/Linux credentials also reuse values across physically isolated copies. WinRM from authorized Case B is intentional; the B ROZ diagnostic showed listener bound to both NICs and firewall profiles off, without an effective Case A ingress proof. Sampled SMB signing not required; SMBv1 disabled on sampled endpoints; full GPO/CA/signing/Defender/BitLocker/LDAP/NTLM/WinRM policy matrix not supplied. These are isolated exercise facts, **not** production security certifications. Preserve no route to management, other forests or the unreleased final facility.
