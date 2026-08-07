---
id: M10-REFS
title: M10 References
type: references
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-07
tags: [references, active-directory, ad-cs, esc1, patch-state, vulnerability-management]
module: M10
---

# M10 References

## Reference Use

These references support technical review and instructor preparation. They do not authorize expansion of student-facing placeholders into unrestricted operational syntax. M10 uses one controlled ESC1 case study and one briefing-level patch-state awareness block.

## Placeholder and Validation Rule

Exact certificate-request syntax, authentication syntax, private-key/PFX handling, validation target details, and target-specific operational values are intentionally represented by placeholders. A qualified validator must resolve them in cadre-only rehearsal notes, record the tested software versions and date, and keep resolved values out of student exports.

Required student-facing placeholders:

```text
<PLACEHOLDER - CONFIRM M10 CERT REQUESTER CONTEXT>
<PLACEHOLDER - ENUMERATE OR DISPLAY CODEC-M10-USERAUTH TEMPLATE>
<PLACEHOLDER - REQUEST CERTIFICATE FOR APPROVED IDENTITY>
<PLACEHOLDER - AUTHENTICATE USING ISSUED CERTIFICATE MATERIAL>
<PLACEHOLDER - APPROVED G.FRING VALIDATION ACTION>
<PLACEHOLDER - OPTIONAL J.PINKMAN COMPARISON DEMONSTRATION>
<PLACEHOLDER - M10 PATCH-STATE TRIAGE CARD>
```

## Source Authority

Use references in this order:

1. course-wide authorization, safety, evidence, and export controls;
2. authoritative LAB-03 build, validation, and reset baseline;
3. Microsoft documentation and support articles for AD CS, certificate templates, Kerberos, Netlogon, and certificate-based authentication hardening;
4. Microsoft Security Update Guide, Microsoft Support, NVD, CVE Program, CERT-EU, and national CERT advisories for selected vulnerability cases;
5. recognized AD CS research used for taxonomy context; and
6. carefully selected secondary reporting only where no vendor advisory or CVE exists yet.

## Internal Sources

| Source | Authority and use | Last reviewed |
|---|---|---:|
| [[../../00-course/course-policies\|Course Policies]] | Authorization, scope, sensitive-material, AI-use, and stop-work controls | 2026-08-07 |
| [[../../00-course/course-objectives\|Course Objectives]] | CO-11 revised to match AD CS ESC1 and patch-state exposure | 2026-08-07 |
| [[../../00-course/glossary\|Course Glossary]] | Active Directory, AD CS, ESC1, certificate-authentication material, and patch-state terms | 2026-08-07 |
| [[../../04-assessments/evidence-requirements\|Evidence Requirements]] | Evidence discipline and sensitive artifact handling | 2026-08-07 |
| [[../../01-program/program-of-instruction\|Program of Instruction]] | Two-hour M10 allocation and POI activity ownership | 2026-08-07 |
| [[../../03-labs/LAB-03-play-ground/01-lab-guide\|LAB-03 Lab Guide]] | Authoritative LAB-03 topology and AD CS build context | 2026-08-07 |
| [[../../03-labs/LAB-03-play-ground/03-validation-checklist\|LAB-03 Validation Checklist]] | M10 object and template readiness checks | 2026-08-07 |
| [[../M09-ad-domain-compromise/00-module-overview\|M09 — AD Domain Compromise]] | Domain-compromise, credential-material, and ticket-forgery handoff | 2026-08-07 |
| [[02-modules/M11-pivoting-and-persistence/00-module-overview\|M11 — Pivoting and Persistence]] | Controlled pivoting, persistence-awareness boundary, cleanup, and restoration handoff | 2026-08-07 |

## AD CS and ESC1 Technical Sources

| Source | Version/date control | Use in M10 | Validation requirement |
|---|---|---|---|
| [Microsoft Learn — Certificate template concepts in Windows Server](https://learn.microsoft.com/en-us/windows-server/identity/ad-cs/certificate-template-concepts) | Review before delivery | Certificate-template concept, purpose, and enrollment framing | Confirm delivered template state matches course description |
| [Microsoft Support — KB5014754 certificate-based authentication changes on Windows domain controllers](https://support.microsoft.com/en-us/topic/kb5014754-certificate-based-authentication-changes-on-windows-domain-controllers-ad2c23b0-15d8-4340-a468-4d4f3b188f16) | Review before delivery | Certificate-authentication hardening and mapping discussion | Confirm lab behavior and avoid unsupported mapping experiments |
| [SpecterOps — Certified Pre-Owned](https://specterops.io/blog/2021/06/17/certified-pre-owned/) | Research context; not command authority | Public AD CS escalation taxonomy context, including ESC1 | Use taxonomy only; do not import exploit workflows |
| [SpecterOps Certify documentation — ESC1 Misconfigured Client Authentication Templates](https://docs.specterops.io/ghostpack-docs/Certify.wik-mdx/esc1-misconfigured-client-authentication) | Review before delivery | ESC1 concept and risk-property review | Use as instructor context, not student operator manual |
| [MITRE ATT&CK T1649 — Steal or Forge Authentication Certificates](https://attack.mitre.org/techniques/T1649/) | Review before delivery | Technique-family context for authentication certificates | Keep M10 to controlled issuance proof, not certificate theft/forgery |
| [MITRE ATT&CK DET0240 — Detection Strategy for Steal or Forge Authentication Certificates](https://attack.mitre.org/detectionstrategies/DET0240/) | Optional instructor awareness | Detection/evidence context for certificate enrollment and usage activity | Use only for evidence discussion if time permits |

## Part 2 Current Vulnerability Briefing Sources

The Part 2 briefing is version-sensitive. Confirm source status close to delivery. The examples below are approved as awareness cases, not practical exploit tasks.

| Case | Primary reference | Supporting reference | M10 use | Course boundary |
|---|---|---|---|---|
| `CVE-2026-41089` Windows Netlogon RCE | [MSRC — CVE-2026-41089](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-41089) | [NVD — CVE-2026-41089](https://nvd.nist.gov/vuln/detail/CVE-2026-41089); [CERT-EU advisory 2026-007](https://cert.europa.eu/publications/security-advisories/2026-007/) | Domain-controller patch criticality and Netlogon exposure | Reference only; no exploit execution or downgrade |
| `CVE-2025-49716` Netlogon RPC hardening | [MSRC — CVE-2025-49716](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2025-49716) | [Microsoft Support — KB5066014 Netlogon RPC Hardening](https://support.microsoft.com/en-gb/topic/kb5066014-netlogon-rpc-hardening-cve-2025-49716-38a0bc06-507c-47d4-be0f-ca1acab02c68); [NVD — CVE-2025-49716](https://nvd.nist.gov/vuln/detail/CVE-2025-49716) | Availability, protocol hardening, and enforcement/audit logic | Reference only; no service-impact testing |
| `CVE-2024-26248` and `CVE-2024-29056` Kerberos PAC validation | [Microsoft Support — PAC validation changes](https://support.microsoft.com/en-US/servicing/os/windows/2024/04/how-to-manage-pac-validation-changes-related-to-cve-2024-26248-and-cve-2024-29056) | [Microsoft Support — Latest Windows hardening guidance and key dates](https://support.microsoft.com/en-us/servicing/os/windows/2024/02/latest-windows-hardening-guidance-and-key-dates) | Kerberos behavior, update state, and enforcement phases | Reference only; no Kerberos bypass testing |
| `CVE-2022-26923` certificate-based authentication hardening | [Microsoft Support — KB5014754](https://support.microsoft.com/en-us/topic/kb5014754-certificate-based-authentication-changes-on-windows-domain-controllers-ad2c23b0-15d8-4340-a468-4d4f3b188f16) | [MSRC — CVE-2022-26923](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2022-26923) | Connects ESC1 to certificate mapping and domain-controller hardening | Reference only; no mapping experiments |
| `CVE-2026-45585` / YellowKey | [MSRC — CVE-2026-45585](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-45585) | [NVD — CVE-2026-45585](https://nvd.nist.gov/vuln/detail/CVE-2026-45585) | Public PoC pressure, access prerequisites, and mitigation triage | Informational only; no PoC review, boot-media activity, or BitLocker bypass testing |
| `CVE-2026-50656` / RoguePlanet | [MSRC — CVE-2026-50656](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-50656) | [NVD — CVE-2026-50656](https://nvd.nist.gov/vuln/detail/CVE-2026-50656) | Security tooling as privileged attack surface | Informational only; no Defender tampering or LPE testing |
| LegacyHive | [GovCERT.HK — Vulnerability in Microsoft Windows User Profile Service](https://www.govcert.gov.hk/en/alerts_detail.php?id=1966) | [SecurityWeek — Nightmare Eclipse Drops LegacyHive Windows Zero-Day](https://www.securityweek.com/nightmare-eclipse-drops-legacyhive-windows-zero-day/) | Incomplete CVE lifecycle, public reporting, uncertainty handling | Informational only; no PoC review or registry-hive testing |
| noPac, Zerologon, PrintNightmare | Vendor advisories, Microsoft guidance, NVD/CVE records selected by instructor | Course historical context | Famous exploit names as reference anchors only | No execution in M10 |

## Current Vulnerability Selection Model

Before each delivery, select or refresh the Part 2 examples using this model:

| Question | Delivery requirement |
|---|---|
| Is the source authoritative? | Prefer Microsoft, NVD, CVE Program, CERT-EU, national CERTs, and official support articles. |
| Is the case AD-relevant? | The component, role, protocol, authentication path, endpoint security state, or domain operations must affect AD security posture. |
| Is the status current? | Confirm patch, mitigation, exploitation status, and advisory updates close to delivery. |
| Is exploitation suitable for M10? | Default answer is no. M10 Part 2 is briefing-level unless TCOD separately approves a contained practical. |
| Is the evidence safe? | Use advisory review, version state, configuration/hardening review, event/log observation, or instructor-provided output. |
| Is uncertainty explicit? | For incomplete cases such as public reporting without a CVE, state what is known, unknown, and not authorized. |

## Approved ESC1 Control Record

Complete this record before delivery approval:

| Field | Controlled value |
|---|---|
| Requester account | `m10.certuser` |
| Enrollment group | `CODEC-M10-Cert-Enrollers` |
| Certificate template | `CODEC-M10-UserAuth` |
| Primary validation identity | `g.fring` |
| Optional comparison identity | `j.pinkman` |
| Approved validation target | `<INSTRUCTOR_APPROVED_LAB03_VALIDATION_TARGET>` |
| Approved requester-context placeholder | `<PLACEHOLDER - CONFIRM M10 CERT REQUESTER CONTEXT>` |
| Approved template-review placeholder | `<PLACEHOLDER - ENUMERATE OR DISPLAY CODEC-M10-USERAUTH TEMPLATE>` |
| Approved request placeholder | `<PLACEHOLDER - REQUEST CERTIFICATE FOR APPROVED IDENTITY>` |
| Approved certificate-authentication placeholder | `<PLACEHOLDER - AUTHENTICATE USING ISSUED CERTIFICATE MATERIAL>` |
| Approved validation placeholder | `<PLACEHOLDER - APPROVED G.FRING VALIDATION ACTION>` |
| Optional comparison placeholder | `<PLACEHOLDER - OPTIONAL J.PINKMAN COMPARISON DEMONSTRATION>` |
| Sensitive artifact handling | File path or placeholder reference only; no raw private keys, PFX contents, certificates, tokens, tickets, hashes, or reusable secrets in general notes |
| Last technical validation | `<YYYY-MM-DD>` |
| Validator | `<NAME/ROLE>` |

## Revalidation Triggers

Revalidate and update this file when:

- Windows Server, cumulative updates, AD CS, domain-controller role state, template properties, or certificate-mapping behavior changes;
- Kali tools used in instructor-governed placeholders change behavior;
- `m10.certuser`, `CODEC-M10-Cert-Enrollers`, `CODEC-M10-UserAuth`, `g.fring`, or `j.pinkman` state changes;
- certificate request behavior, issued artifact format, or certificate-authentication behavior changes;
- M11 scope changes require a different handoff;
- Microsoft or NVD materially updates any Part 2 case;
- a Part 2 example becomes stale, inaccurate, unsupported, or too operationally sensitive; or
- any source introduces public exploit code, evasion, persistence, destructive behavior, or unsupported external retrieval.

## Current Release Dependencies

- Final delivery must technically rehearse the ESC1 placeholder workflow in the isolated LAB-03 baseline.
- LAB-03 validation now includes explicit checks for the M10 requester, group, and template.
- Part 2 examples must be refreshed before every supported delivery because several references are time-sensitive.
- Optional triage-card use remains an enrichment decision, not a required defender-course outcome.
