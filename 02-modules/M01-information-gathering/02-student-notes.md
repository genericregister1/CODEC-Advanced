---
id: M01-STUDENT
title: M01 Student Notes
type: student-notes
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre, student]
export: include
last_reviewed: 2026-08-24
tags: [m01, information-gathering, osint, search, dns, evidence, opsec]
module: M01
module_objectives: [M01-LO-01, M01-LO-02, M01-LO-03, M01-LO-04, M01-LO-05]
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-24
---

# M01 Student Notes

> [!abstract] M01 in one sentence
> M01 teaches you to gather limited information from approved public sources, record what you observed, explain how reliable it is, and stop before public research becomes unapproved targeting, sensitive collection, credential misuse, or physical/social-engineering activity.

> [!warning] Authorized use only
> Use these notes only in the instructor-approved classroom context. The core hands-on activity uses `zonetransfer.me`. Do not substitute public companies, private people, classmates, facilities, authentication portals, search results, or devices as targets.

## Module Purpose

Information gathering is the first place where professional discipline matters. A search result, public page, DNS record, job posting, screenshot, or archived page can be useful, but it is not automatically safe to collect, click, validate, or redistribute.

Your practical goal in M01 is small and specific: produce **one concise DNS-focused evidence note** for the approved domain. Your conceptual goal is broader: understand how to handle public information without overstepping authorization or collecting unnecessary sensitive data.

## Learning Objectives

By the end of M01, you should be able to:

1. explain the boundaries for approved public-source information gathering;
2. prepare a bounded research session and avoid personal-account contamination;
3. collect limited DNS and certificate-transparency observations from approved sources;
4. document source, action/query, observation, confidence, limitation, and next step; and
5. recognize high-risk information categories that require explicit authorization and careful handling.

# 1. Authorized Information Gathering

## 1.1 What information gathering means here

In this course, information gathering means bounded collection and analysis from approved sources. It is not unlimited OSINT, not a dossier on real people, and not a justification to interact with public systems.

A safe M01 workflow is:

```text
Approved subject → Bounded question → Approved source → Observation → Limitation → Evidence note
```

Example:

```text
Subject: zonetransfer.me
Question: Which name servers are advertised?
Source/action: dig query against approved resolver
Observation: NS records returned <OBSERVED_NS_VALUES>
Limitation: DNS can change; resolver cache and timing can affect answer
Next step: compare with authoritative answer when directed
```

## 1.2 Passive, active, and no-click

| Term | Meaning in M01 | Example |
|---|---|---|
| Passive research | Reading or querying sources that already index or publish information, within approved scope | Search engine result page, DNS lookup, CT log lookup |
| Active interaction | Connecting to, logging into, scanning, testing, or requesting content from a target service | Visiting a public admin portal, probing a host, testing credentials |
| No-click handling | Recording result metadata without opening the destination | Search result title/snippet/source and why it may matter |

> [!important] Search result does not equal permission
> A search engine may show a sensitive file, login page, or exposed result. M01 teaches how to recognize and report the observation safely; it does not authorize you to open, download, test, or reuse it.

## 1.3 Scope discipline questions

Before collecting anything, answer:

1. What is the approved subject?
2. Which source system am I using?
3. Which public source is approved for this step?
4. Is this a passive query or an active interaction?
5. Could the result contain personal, credential, facility, or sensitive operational data?
6. What minimum evidence is enough?
7. What condition requires me to stop and ask?

# 2. Research Environment Hygiene

## 2.1 Browser goals: privacy, anonymity, isolation

These terms are not the same.

| Goal | Meaning | What it does not guarantee |
|---|---|---|
| Privacy | Reduces how much data leaves the browser or is tracked locally | It does not make you anonymous |
| Anonymity | Tries to make activity unlinkable to your real identity | It requires network-layer and identity controls, not only browser settings |
| Isolation | Separates sessions, cookies, storage, accounts, and history | It does not hide the same IP, device, or fingerprint by itself |

A browser profile or container is useful, but it is not a security boundary. It separates state. It does not make you anonymous.

## 2.2 Browser-neutral operating rules

Use the browser and profile directed by the instructor. Keep the rules simple:

- Do not use a personal account for course research.
- Do not use personal bookmarks, autofill, password managers, or sync in the research session.
- Keep extensions to the minimum required.
- Treat cookies, cache, history, and local storage as investigation state.
- Remember that incognito/private windows do not hide IP address, fingerprint, employer visibility, or site-side observation.
- If a task needs stronger isolation, wait for instructor direction rather than improvising.

> [!note] Compressed browser reference
> Chrome is useful for compatibility and DevTools. Firefox is useful for compartments and containers. Brave reduces everyday tracking. Tor Browser is an anonymity-oriented browser only when used correctly, but M01 does not include a live Tor workflow. Edge, Mullvad Browser, and Safari are reference options for specific environments. The instructor owns the browser choice for delivery.

## 2.3 Short notes on common browser leaks

| Topic | Practical note |
|---|---|
| Cookies | Local state can link visits and accounts; clearing cookies does not remove network or fingerprint correlation. |
| Fingerprinting | Browser version, fonts, screen size, GPU, language, timezone, and extensions can combine into a stable identifier. |
| Extensions | Each extension can add data access and fingerprint uniqueness. Keep the research session minimal. |
| WebRTC | WebRTC may reveal local or network information in some setups. Treat it as a checklist item, not a guarantee. |
| User-Agent | Spoofing a User-Agent alone rarely creates anonymity and can make the browser look more unusual. |

# 3. Evidence Discipline

## 3.1 Observation versus inference

A professional note separates what was observed from what might be true.

| Field | Example |
|---|---|
| Observation | `dig` returned an MX record for `<MAIL_HOST_PLACEHOLDER>`. |
| Inference | The organization may use that host for mail routing. |
| Limitation | DNS can be delegated, cached, stale, or incomplete. |
| Confidence | Medium: the record was returned by the approved resolver, but not yet compared with authoritative output. |

## 3.2 Minimum evidence fields

Use this format for the M01 evidence checkpoint.

```text
M01 Evidence Note — DNS
Student: <STUDENT_NAME>
Date/time: <LOCAL_DATE_TIME>
Approved subject: zonetransfer.me
Approved source system: <SOURCE_SYSTEM>
Approved resolver/source: <RESOLVER_OR_SOURCE>
Action/query: <COMMAND_OR_QUERY>
Observation: <WHAT_THE_SOURCE_RETURNED>
Interpretation: <WHAT_THIS_MAY_MEAN>
Confidence: <LOW_MEDIUM_HIGH_WITH_REASON>
Limitation: <WHAT_THIS_DOES_NOT_PROVE>
Next step: <WHAT_A_REASONABLE_AUTHORIZED_NEXT_STEP_WOULD_BE>
Sensitive handling: <NONE / SANITIZED / STOPPED_AND_ESCALATED>
Material assistance: <NONE_OR_BRIEF_DESCRIPTION>
```

> [!tip] Concise beats excessive
> Do not paste entire terminal transcripts when a few exact lines, the command, and your interpretation are enough. Preserve enough detail for another qualified person to understand and reproduce the observation.

# 4. URL Parameters and No-Click Handling

A URL parameter is the material after `?` in a link.

```text
https://example.invalid/page?id=42&utm_source=<SOURCE>&ref=<REFERRAL_ID>
```

| Part | Meaning |
|---|---|
| `https://example.invalid/page` | Destination host and path |
| `?` | Begins the parameter list |
| `id=42` | A parameter key and value |
| `utm_source=<SOURCE>` | Campaign/source tracking value |
| `ref=<REFERRAL_ID>` | Referral or affiliate value |
| `#fragment` | Browser-side fragment; normally not sent to the server |

Common parameter types:

| Type | Examples | What it may reveal |
|---|---|---|
| Campaign tracking | `utm_source`, `utm_campaign`, `gclid`, `fbclid`, `msclkid` | Source platform, campaign, click tracking, timing clue |
| Referral/affiliate | `ref`, `aff`, `tag` | Who may receive credit or attribution |
| Redirect | `url`, `next`, `redirect`, `return` | Hidden destination or login flow |
| Encoded values | `%3A`, `%2F`, `%3F`, `%26` | Characters hidden inside a parameter |

Rules:

1. Read the link before clicking.
2. Decode only what you need to understand the path.
3. Strip tracking parameters before sharing normal links.
4. Do not click unknown short links or redirect links unless specifically approved.
5. Record useful observations without over-collecting.

# 5. Sensitive OSINT Categories

M01 includes these categories because students must recognize them. Recognition is not approval to perform them operationally.

## 5.1 Physical OSINT

Physical OSINT is public information about facilities, locations, access points, visible controls, visitor flows, staff movement, badges, signage, delivery patterns, or operating schedules.

Examples of public material that can become sensitive:

- facility photos and maps;
- public tour or visitor pages;
- staff photos with badges or equipment;
- job postings that reveal sites and shift patterns;
- social posts showing entrances, cameras, work areas, or technology;
- satellite or street-level imagery.

In M01, physical OSINT is conceptual awareness only. You do not visit, surveil, map, drone, contact, or test any facility.

### Real world examples:
- Publicly available photographs of the site can be combined with satellite imagery and, where permitted/possible, drone reconnaissance to provide additional visual context.
![[M01-img001.png]]

- The official website disclosed opportunities for public access, including guided tours, museum visits, and private event bookings.
![[M01-img002.png]]

![[M01-img003.png]]

![[M01-img004.png]]

- An external company disclosed the first-day route, schedule, and procedures for external employees attending on-site training, as well as a detailed facility plan identifying the purpose of several buildings within the compound.
![[M01-img005.png]]
![[M01-img006.png]]
- Google Maps Street View identified the locations of cameras installed by an external supplier, with the supplier's involvement further confirmed by a social media post announcing the partnership.
![[M01-img007.png]]

![[M01-img008.png]]

![[M01-img009.png]]

![[M01-img010.png]]

## 5.2 Physical-access adversary-pattern awareness

The instructor may frame this as a red team awareness topic: public-facing information can expose how an operator might blend into normal site activity without appearing anomalous. Examples include visitor workflows, public events, reception procedures, delivery and contractor movement, shared-tenant building access, and other routine business processes that create plausible presence at or near a facility.

This discussion must remain conceptual and bounded. The objective is to help students recognize how open-source information can support pre-engagement planning and risk analysis, not to provide a physical-entry playbook. Students should focus on identifying what type of public information creates operational context, why it may matter during authorized red team planning, and where additional authorization would be required before any physical-security activity is considered.

## 5.3 Social OSINT

Social OSINT is public information from posts, profiles, job ads, code repositories, event pages, presentations, and workplace media.

It can reveal:

- technologies and vendors;
- organizational structure;
- roles and responsibilities;
- project names;
- conference or travel patterns;
- exposed screenshots or documents;
- possible email naming conventions.

M01 does not authorize targeting, profiling, contacting, enriching, or pressuring real people. Use sanitized or instructor-approved examples only.

### Real world examples:
- The official website and company's social media posts disclosed examples of employee badges and uniforms, as well as the names of employees.

![[M01-img011.png]]

![[M01-img012.png]]![[M01-img013.png]]
![[M01-img014.png]]

![[M01-img015.png]]

![[M01-img016.png]]

- The company's social media disclosed the identities of external suppliers and the reasons for their engagement, indicating a recurring practice of hiring third-party companies for celebration of special events and increasing employees' familiarity with the presence of unfamiliar personnel on-site.

![[M01-img017.png]]

![[M01-img018.png]]

- The official website disclosed information suggesting the brands and types of devices likely used by company employees.

![[M01-img019.png]]

![[M01-img020.png]]

- The company's social media featured an employee's home office environment, revealing family members and the employee's device setup.

![[M01-img021.png]]

 - Job postings published on the company's official website disclosed technologies used by the organization and its IT department, providing insight into the company's technology stack.

![[M01-img022.png]]
![[M01-img023.png]]

## 5.4 ADINT

Advertising intelligence has two sides:

| Side | Meaning | M01 status |
|---|---|---|
| Public ad libraries | Publicly searchable campaign, advertiser, spend-band, message, and linked-page information | Conceptual; optional instructor discussion |
| Commercial advertising data | Device identifiers, identity graphs, location/app telemetry, and brokered datasets | Conceptual risk/legal awareness only |

Advertising IDs and commercial identity data are sensitive. M01 does not authorize students to acquire, buy, intercept, derive, validate, enrich, or analyze advertising identifiers or commercial identity data. The point is to recognize why this data category requires separate legal, privacy, and contractual review.

## 5.5 Email discovery

Email discovery can involve public contact pages, naming patterns, breach data, or validation tools. It is high-risk because it can enable phishing, harassment, and credential attacks.

M01 treats email discovery as awareness only. Do not harvest, validate, enrich, contact, or test real email addresses.

## 5.6 Breached credentials

Breached credentials are stolen or exposed sensitive data. Attackers value them because people reuse passwords and because old data can help build guesses.

You do not search breach sources, download breach dumps, parse breach data, validate credentials, test passwords, or reuse any exposed secret. Treat breach-related material as legal and sensitive handling awareness.

### Practical (real world) example utilizing multiple OSINT techniques:
- Based on target's name possible e-mail addresses where gathered from data aggregator websites:
![[M01-img024.png]]

- LinkedIn profile revealed a personal business name with an official website:

![[M01-img025.png]]
- Intelx.io tied one of the harvested email addresses to the target's private business domain, and a second breach database returned a password for that address. The intelx.io index also surfaced a historical breach document — "whois 2013.txt" — listing the same address as the registrant contact of that domain. Three passive sources now converged on one person: the address, a leaked password, and a decade-old registration record. Whether the password is still valid is unknown — but that's the point: breach data costs nothing to try, and one unchanged, reused credential turns this stack of records into a way in. Even a stale password leaves a verified address tied to a domain the target controls — a ready target for credential stuffing, password-reset abuse, or phishing — all without a single packet sent toward any target system.

![[M01-img026.png]]

![[M01-img027.png]]
![[M01-img028.png]]

# 6. DNS and Certificate Transparency Basics

## 6.1 DNS as an approved M01 practical

DNS records can show how a domain names systems and delegates services. In M01, the approved live practical domain is:

```text
zonetransfer.me
```

Do not substitute another public domain.

## 6.2 DNS record types used in M01

| Record | What it can indicate | Limitation |
|---|---|---|
| A / AAAA | Hostname to IPv4/IPv6 address | Address ownership and service exposure need separate validation |
| NS | Authoritative name servers | Does not prove all records or all infrastructure |
| MX | Mail routing hosts | Does not prove mailbox ownership or access |
| TXT | Policy, verification, SPF-like data | TXT can contain many unrelated values |
| DMARC TXT | Mail-domain policy signal under `_dmarc` | Absence or weak policy is not proof of exploitability |
| CAA | Certificate authority authorization preference | Does not list all issued certificates |
| AXFR | Zone transfer response from an authoritative server | Only test where explicitly authorized |

## 6.3 Instructor-approved DNS commands

Use only the commands directed by the instructor. The resolver may be supplied during delivery.

```bash
dig @<APPROVED_RESOLVER> zonetransfer.me A
dig @<APPROVED_RESOLVER> zonetransfer.me NS
dig @<APPROVED_RESOLVER> zonetransfer.me MX
dig @<APPROVED_RESOLVER> zonetransfer.me TXT
dig @<APPROVED_RESOLVER> _dmarc.zonetransfer.me TXT
dig @<APPROVED_RESOLVER> zonetransfer.me CAA
```

Authorized AXFR demonstration:

```bash
dig @<AUTHORITATIVE_NS_FOR_ZONETRANSFER_ME> zonetransfer.me AXFR
```

> [!danger] AXFR boundary
> Zone-transfer testing is not a default public-domain habit. In M01 it is permitted only because `zonetransfer.me` is explicitly approved for the demonstration.

## 6.4 Certificate transparency

Certificate Transparency logs can reveal certificates issued for a domain and sometimes related subdomains. They are useful because they are public logs rather than direct interaction with the target host.

Evidence fields for CT:

```text
Source: <CT_SOURCE>
Query: zonetransfer.me
Observation: <CERT_OR_SUBDOMAIN_OBSERVATION>
Limitation: Certificate logs may contain expired, test, historical, or unrelated values.
```

# 7. Public Indexes and Technology Fingerprinting

Public indexes and browser tools can suggest technologies, hosted services, or internet-exposed systems. Examples include Wappalyzer, BuiltWith, Shodan, passive DNS indexes, and archive/search sources.

Treat their output as leads, not proof.

| Source type | Useful for | Limitation |
|---|---|---|
| Wappalyzer | Technology hints from visited web pages | Visiting a site is active; results can be incomplete |
| BuiltWith | Public technology-profile data | May be stale or inferred |
| Shodan | Indexed internet-exposed services | Instructor-led only in M01; avoid broad live hunting |
| Passive DNS history | Historical DNS observations | Often account-bound, stale, or incomplete |
| Web archives | Historical pages, robots files, and paths | Archived content can be sensitive or obsolete |

# 8. Search Operators and Controlled Hunting

Search operators make public search more precise. Use them only against approved domains/resources.

Basic examples:

```text
site:<AUTHORIZED_DOMAIN>
site:<AUTHORIZED_DOMAIN> filetype:pdf
site:<AUTHORIZED_DOMAIN> "<APPROVED_TERM>"
site:<AUTHORIZED_DOMAIN> (filetype:pdf OR filetype:docx)
```

Red-team terms in M01:

| Term | Course meaning |
|---|---|
| Hunting | Looking for scoped observations in approved public sources. |
| Loot | Candidate evidence or a finding label inside approved scope. It does not mean unrestricted collection. |
| Sensitive loot | A result that appears to include credentials, secrets, personal data, controlled documents, admin panels, or operational facility details. Treat as controlled evidence and stop. |

> [!warning] No-click rule for sensitive results
> If a search result appears sensitive, record minimum sanitized metadata, do not open the destination, do not copy secrets, do not test anything, and ask the instructor.

See [[../../06-resources/shared-quick-reference/google-search-operators-safe-reference|Google Search Operators Quick Reference]] for the course-wide reference.

# 9. Student Activity — Concise DNS Evidence Note

## 9.1 Task

Produce one concise evidence note using only `zonetransfer.me` and the instructor-approved DNS commands.

## 9.2 Minimum required content

Your note must include:

- approved subject;
- approved source system;
- resolver or source used;
- at least two DNS query actions;
- one observation per query;
- interpretation and limitation;
- confidence rating;
- next authorized step; and
- sensitive handling state.

## 9.3 Example structure

```text
M01 Evidence Note — DNS
Student: <STUDENT_NAME>
Date/time: <LOCAL_DATE_TIME>
Approved subject: zonetransfer.me
Approved source system: <SOURCE_SYSTEM>
Approved resolver/source: <APPROVED_RESOLVER>

Action/query 1:
<COMMAND_OR_QUERY>
Observation:
<OBSERVED_RECORD>
Interpretation:
<WHAT_IT_MAY_INDICATE>
Limitation:
<WHAT_IT_DOES_NOT_PROVE>
Confidence:
<LOW_MEDIUM_HIGH_WITH_REASON>

Action/query 2:
<COMMAND_OR_QUERY>
Observation:
<OBSERVED_RECORD>
Interpretation:
<WHAT_IT_MAY_INDICATE>
Limitation:
<WHAT_IT_DOES_NOT_PROVE>
Confidence:
<LOW_MEDIUM_HIGH_WITH_REASON>

Next authorized step:
<NEXT_STEP>
Sensitive handling:
<NONE / SANITIZED / STOPPED_AND_ESCALATED>
Material assistance:
<NONE_OR_BRIEF_DESCRIPTION>
```

## 9.4 Self-check

1. Did I use only the approved domain?
2. Did I record exactly what I queried?
3. Did I separate observation from interpretation?
4. Did I record limitations?
5. Did I avoid unnecessary screenshots or full transcripts?
6. Did I avoid sensitive collection, person targeting, credential validation, and public-system testing?

# 10. Summary

M01 is successful when your information gathering is bounded, source-based, and evidence-ready. Strong notes do not need to be large. They need to be attributable, scoped, reproducible enough for review, and honest about limitations.
