---
id: M01-INSTRUCTOR
title: M01 Instructor Guide
type: instructor-guide
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-24
tags: [m01, instructor-guide, information-gathering, osint, dns, demonstration-control]
module: M01
module_objectives: [M01-LO-01, M01-LO-02, M01-LO-03, M01-LO-04, M01-LO-05]
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-24
---

# M01 Instructor Guide

## Delivery Intent

M01 teaches information gathering from an authorized red-team operator perspective. The module is not a generic awareness lecture and not a defender reporting class. Students should learn how an operator turns approved public sources into scoped leads, evidence, and next-step hypotheses without exceeding the rules of engagement.

The primary student output is one concise DNS-focused evidence note. The surrounding OSINT material exists to build the operator mindset:

```text
Authorized objective -> Scoped source -> Collection action -> Observation -> Operator relevance -> Limitation -> Next authorization gate
```

The key instructional message is that public information can still be operationally significant. Students should recognize physical, social, advertising, search, DNS, certificate-transparency, technology, email, and breach-related clues as authorized red-team planning inputs when the engagement scope allows them.

## Authority and Boundaries

This module is authorized only inside the approved classroom scope. The only approved live hands-on domain for the core DNS practical is:

```text
zonetransfer.me
```

Use the following boundary language consistently:

- **Authorized source** means the instructor has approved the source for this class block.
- **Hunting** means searching approved public sources for scoped observations.
- **Loot** means candidate evidence or an operational lead inside approved scope. It is not permission to possess, validate, reuse, publish, enrich, or exploit sensitive data.
- **No-click** means the student may record search-result metadata and visible context without interacting with the destination result.
- **Authorization gate** means the point where a lead requires separate permission before it can become an active test, physical activity, credential action, contact, validation step, or exploit path.

> [!danger] Cadre control point
> Keep the module in a red-team frame, but do not convert conceptual physical-access, breach-data, AdID, or real-person OSINT examples into operational student procedures. The teaching objective is scoped lead generation and evidence handling, not unsupervised execution.

## Instructor Preparation

### Repository and presentation

1. Review `02-student-notes.md`, especially section `5. Sensitive OSINT Categories`.
2. Review `06-presentation/slides.md` and `06-presentation/speaker-notes.md` for alignment with this instructor guide.
3. Confirm the course-wide Google search-operator quick reference exists if it will be referenced during delivery.
4. Confirm no raw PDF version of the Google dorking source is included in the delivery package.

### Environment

1. Confirm internet access from the instructor workstation.
2. Confirm student Kali systems can perform DNS lookups.
3. Confirm `dig` is present or prepare fallback output.
4. Confirm the selected DNS resolver works from the classroom network.
5. Confirm `zonetransfer.me` returns expected DNS and AXFR behavior or prepare captured fallback output.
6. Confirm certificate-transparency access works or prepare captured fallback output.

### Visual material

Sanitized and renamed screenshots are present in:

```text
assets/source-screenshots/
```

The current student notes already reference these screenshots as real-world examples. The instructor guide should treat them as controlled teaching visuals. Do not ask students to investigate the real organizations, people, sites, or services shown in the images. Use them to teach how a red teamer recognizes operational clues from public information.

Before class, open each visual set and decide whether it is suitable for projection in the specific cohort. The owner has indicated the screenshots were sanitized and are authorized, but they still remain review-controlled course assets.

## Required Environment State

| Requirement | Expected state | Fallback |
|---|---|---|
| Student workstation | Kali baseline with browser and terminal | Instructor demonstration only |
| DNS tool | `dig` available | Prepared command output |
| Approved live domain | `zonetransfer.me` reachable | Prepared DNS/AXFR output |
| CT source | Reachable from instructor system | Prepared screenshot/output |
| Search engine | Available for safe operator demo | Use prepared examples |
| Screenshot set | Sanitized `M01-img001.png` through `M01-img028.png` available | Use student notes text only |

## Time-Boxed Delivery Flow

| Segment | Time | Instructor action | Student activity | Protected outcome |
|---|---:|---|---|---|
| 1. Opening and authorization | 0-7 min | Establish red-team objective, approved source model, and live-domain boundary | Answer scope questions | Students know what is authorized in M01 |
| 2. Research environment hygiene | 7-15 min | Explain browser-neutral session discipline and privacy/anonymity/isolation | Self-check local browser/session posture | Students avoid personal-account contamination |
| 3. Source strategy and evidence model | 15-23 min | Demonstrate observation, operator relevance, limitation, and next authorization gate | Classify example statements | Students separate facts, inferences, and operator leads |
| 4. URL parameter handling | 23-28 min | Decode synthetic URL parameters without clicking | Identify tracking and redirect fields | Students understand no-click URL review |
| 5. Physical OSINT visual walk-through | 28-38 min | Use `M01-img001`-`M01-img010` to discuss site-access clues | Identify clue type and operator relevance | Students understand physical OSINT as scoped pre-engagement context |
| 6. Social OSINT and workplace clues | 38-48 min | Use `M01-img011`-`M01-img023` to discuss badges, suppliers, devices, jobs, and personnel exposure | Identify possible leads and limitations | Students see how public content supports red-team planning hypotheses |
| 7. ADINT, email, and breach-data chain | 48-56 min | Discuss ADINT concept and use `M01-img024`-`M01-img028` as controlled breach/email-chain visuals | Identify why separate authorization is required | Students understand high-risk lead handling |
| 8. DNS and authorized AXFR | 56-74 min | Guide reduced DNS workflow and AXFR demo against `zonetransfer.me` | Record DNS evidence note | Core evidence output generated |
| 9. CT, public indexes, and search operators | 74-84 min | Demonstrate CT, public-index limitations, and safe search operators | Map source/action/observation to note fields | Students understand passive-source limits |
| 10. Evidence checkpoint and handoff | 84-90 min | Review DNS note and connect to M02/M03 | Submit or self-check note | M01 closes with evidence discipline |

> [!note] Compression rule
> If time compresses, reduce visual discussion depth before reducing the DNS evidence checkpoint. The DNS note is the primary student output.

## Delivery Sequence

## 1. Opening and Authorization — 0-7 minutes

### Instructor transition

Open with a direct red-team framing:

> In M01, information gathering means finding scoped, attributable public-source leads that support an authorized engagement. A lead is only useful if it is inside scope, traceable to a source, and clear about its limitation.

### Teach

Cover these points:

- M01 is approved public-resource work only.
- The only live student DNS target is `zonetransfer.me`.
- Students do not choose arbitrary companies, people, facilities, authentication portals, breach sources, or exposed services.
- Public visibility does not automatically make information collection appropriate.
- Search-result review is different from clicking, validating, contacting, or testing.
- Physical, social, AdID, breach, and credential-related clues require separate authorization gates before operational use.

### Ask

- What makes a public-source observation useful to a red teamer?
- What makes a public-source observation unusable for this class?
- When does a passive lead become an active test?

### Expected responses

Students should mention approved scope, source attribution, relevance to an objective, limitation, and authorization gates.

### Criteria to continue

Continue when students can state that M01 authorizes bounded collection from approved sources, not unrestricted OSINT.

## 2. Research Environment Hygiene — 7-15 minutes

### Instructor actions

1. Show a browser-neutral research setup: clean profile/session, no personal login, no sync, no autofill, minimal extensions.
2. Explain that privacy, anonymity, and isolation are different controls.
3. Clarify that browser profiles isolate local state but do not hide IP address, fingerprint, employer visibility, or site-side telemetry.
4. Mention cookies, fingerprinting, extensions, WebRTC, and User-Agent as short operational hygiene notes.

### Student action

Students perform a quick self-check only:

```text
No personal account visible -> No sync/autofill dependency -> Approved browser/session -> Notes workspace ready
```

Do not spend time troubleshooting individual browser hardening.

### Expected student response

Students should be able to explain why a personal logged-in browser session is not appropriate for engagement research.

### Common misconception

| Misconception | Correction |
|---|---|
| Incognito is anonymous. | Incognito mainly reduces local history persistence; it does not anonymize the operator. |
| A research profile is enough for every scenario. | Profiles are a baseline. Higher-risk work requires a separate authorization and environment decision. |

## 3. Source Strategy and Evidence Model — 15-23 minutes

### Instructor actions

Introduce the M01 evidence pattern:

```text
Source -> Action/query -> Observation -> Operator relevance -> Limitation -> Next authorization gate
```

Use a simple public-source statement to show the difference between observation and inference.

Example:

```text
Observed: The approved domain publishes MX records pointing to <MAIL_PROVIDER_PLACEHOLDER>.
Operator relevance: Mail provider context may support later authorized attack-surface planning.
Limitation: DNS records do not prove internal mail flow or account format.
Next authorization gate: Do not test authentication, email delivery, or password reset flows unless separately approved.
```

### Ask

- Which part is fact?
- Which part is operator interpretation?
- What would require additional authorization?

### Criteria to continue

Continue when students can produce one fact line and one limitation line.

## 4. Synthetic URL Parameter Handling — 23-28 minutes

### Instructor demonstration

Use only a synthetic URL:

```text
https://example.invalid/landing?utm_source=<SOURCE>&utm_campaign=<CAMPAIGN>&ref=<AFFILIATE_ID>&redirect=https%3A%2F%2Fexample.invalid%2Fnext
```

### Teach

1. Identify the base host and path.
2. Split each `key=value` pair.
3. Decode obvious encoded characters such as `%3A`, `%2F`, `%3F`, and `%26`.
4. Identify tracking, referral, campaign, and redirect parameters.
5. Record what is visible without clicking.

### Operator takeaway

A URL can expose attribution, redirection, campaign structure, and infrastructure leads. In this class, that creates a note, not a click action.

### Stop point

If students propose clicking unknown short links or live redirect URLs, reset to the no-click rule.

## 5. Physical OSINT Visual Walk-Through — 28-38 minutes

### Instructor intent

This segment uses real-world sanitized examples to show how public physical information can create operational context for an authorized red team. Keep the discussion focused on clue recognition, relevance, limitation, and authorization gates.

Do not turn the segment into facility-entry instruction.

### Visual set

| Visuals | Student-notes linkage | Teaching focus | Instructor prompt |
|---|---|---|---|
| `M01-img001.png` | Public site imagery plus broader visual context | External visual context can reveal site layout, environment, and visible operational details | “What can be observed without visiting the site, and what cannot be concluded from the image alone?” |
| `M01-img002.png`-`M01-img004.png` | Official visitor, tour, museum, or event pages | Public-facing access paths may reveal how normal visitors enter or interact with a site | “Which details are source-backed, and which would require an engagement-specific physical test?” |
| `M01-img005.png`-`M01-img006.png` | External onboarding, first-day process, or facility plan disclosure | Third-party material can disclose logistics, timing, routes, or building-purpose context | “What operational lead exists here, and what authorization gate appears before any physical activity?” |
| `M01-img007.png`-`M01-img010.png` | Camera/vendor/public-map/social confirmation chain | Multiple public sources can corroborate site-control and supplier context | “Which source corroborates which observation, and where does speculation begin?” |

### Red-team paragraph for access-pattern awareness

Frame physical-access adversary-pattern awareness as scoped pre-engagement thinking. Public-facing information can expose how an authorized operator might plausibly fit into ordinary site activity, such as through published visitor flows, public events, reception processes, delivery or contractor movement, shared-tenant access, or routine business operations.

Keep it as an instructor-led planning discussion. The goal is to show how public information supports a red-team hypothesis and where a separate physical-security authorization would be required. Do not provide pretexts, entry steps, timing guidance, dress guidance, route selection, badge behavior, tailgating instructions, or bypass methods.

### Mini exercise

Ask students to complete this verbally for one visual:

```text
Observed clue: <WHAT THE SOURCE SHOWS>
Operator relevance: <WHY IT COULD MATTER IN AUTHORIZED PLANNING>
Limitation: <WHAT THE SOURCE DOES NOT PROVE>
Authorization gate: <WHAT CANNOT BE DONE WITHOUT SEPARATE APPROVAL>
```

### Criteria to continue

Continue when students can identify a physical OSINT lead without deriving a physical-entry plan.

## 6. Social OSINT and Workplace Clues — 38-48 minutes

### Instructor intent

Teach social OSINT as authorized public-source lead generation. Students should understand how public posts, job ads, staff media, vendor mentions, and workplace images can support operator planning without turning into harassment, doxxing, or real-person targeting.

### Visual set

| Visuals | Student-notes linkage | Teaching focus | Instructor prompt |
|---|---|---|---|
| `M01-img011.png`-`M01-img016.png` | Badges, uniforms, staff names, and personnel-related public content | Public workplace imagery may disclose roles, identity patterns, badge format, or uniform conventions | “What is a legitimate engagement lead, and what would become unnecessary personal profiling?” |
| `M01-img017.png`-`M01-img018.png` | Supplier or event-provider disclosures | Vendor mentions can reveal third-party relationships and routine outsider presence | “How could this inform red-team planning without contacting or impersonating anyone?” |
| `M01-img019.png`-`M01-img020.png` | Device brands or workplace technology | Photos can disclose endpoint, peripheral, or collaboration technology | “What tool or technology clue can be recorded, and how confident is it?” |
| `M01-img021.png` | Home-office or personal-environment example | Public content can disclose sensitive personal context and non-corporate devices | “What is operationally relevant, and what should be excluded as unnecessary personal detail?” |
| `M01-img022.png`-`M01-img023.png` | Job postings and technology stack | Job listings can reveal tools, platforms, responsibilities, and likely attack-surface leads | “Which technology clues are source-backed and useful for later authorized enumeration?” |

### Instructor actions

1. Project one visual group at a time.
2. Ask students to identify only the operational clue type, not to name or profile individuals.
3. Require a limitation statement for every proposed lead.
4. Tie technology and vendor clues to later modules without allowing active testing.

### Expected student responses

Good responses should sound like:

```text
The source suggests the organization uses <TECHNOLOGY_PLACEHOLDER>. This may support later authorized enumeration planning. The screenshot does not prove deployment scope, version, exposure, or exploitability.
```

### Correction points

| Student behavior | Instructor correction |
|---|---|
| Focuses on a person rather than the engagement clue | Redirect to role, technology, vendor, or process category. |
| Claims certainty from a single image | Require confidence and limitation language. |
| Suggests contacting, impersonating, or enriching a person | Move to authorization-gate language and continue with non-personal evidence only. |

## 7. ADINT, Email, and Breach-Data Chain — 48-56 minutes

### Instructor intent

This segment keeps the red-team perspective but distinguishes awareness from authorization. Students should understand that advertising data, email discovery, and breach records can create powerful leads, but handling them requires explicit legal, contractual, and engagement authorization.

### ADINT framing

Explain two ADINT categories:

| Category | Red-team relevance | M01 handling |
|---|---|---|
| Public ad libraries | Campaign messaging, linked pages, spend ranges, infrastructure hints, landing-page clues | Conceptual only in this baseline; no live demo |
| Commercial advertising data / AdID ecosystems | Device identifiers, identity graphs, location/app telemetry, audience enrichment | Conceptual risk/legal awareness only; no acquisition or analysis |

Use this phrase if students ask for acquisition methods:

> That is a separate legal and privacy-controlled workstream. In M01, the red-team skill is knowing that this category exists and knowing that it requires an explicit authorization gate.

### Email and breach visual set

| Visuals                           | Student-notes linkage              | Teaching focus                                                                         | Instructor prompt                                                                |
| --------------------------------- | ---------------------------------- | -------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------- |
| `M01-img024.png`                  | Data-aggregator email lead example | Email patterns and aggregator results can create candidate identifiers                 | “What can be recorded as a candidate lead, and what cannot be validated in M01?” |
| `M01-img025.png`                  | Profile-to-business-domain linkage | Public profile context can connect a person, business name, and domain                 | “What is the source-backed relationship and what remains uncertain?”             |
| `M01-img026.png`-`M01-img028.png` | Breach/intel correlation chain     | Multiple passive sources can converge into a high-value lead requiring strict handling | “Where does the lead become too sensitive for student action?”                   |

### Controlled breach-data discussion

Use sanitized placeholders only when writing examples on the board:

```text
<EMAIL_PLACEHOLDER> : <PASSWORD_PLACEHOLDER> : <SOURCE_PLACEHOLDER> : <DATE_PLACEHOLDER>
```

Students may discuss why credential reuse matters to an authorized red team. Students do not search breach sources, download breach dumps, parse data, validate credentials, test passwords, attempt password reset flows, send phishing, or reuse exposed secrets in M01.

### Operator takeaway

The red-team value is not “try the password.” The red-team value in M01 is to recognize the lead category, preserve minimum sanitized evidence, state its sensitivity, and identify the authorization gate needed before any credential-related activity.

### Criteria to continue

Continue when students can explain why a breach-derived lead is operationally valuable and why it cannot be actioned in M01.

## 8. DNS and Authorized AXFR — 56-74 minutes

### Instructor intent

DNS is the required technical hands-on block. The student output should be one concise evidence note, not a broad target pack.

### Approved domain

```text
zonetransfer.me
```

### Instructor-controlled command examples

Use the approved resolver selected for the classroom. Replace placeholders before projecting commands.

```bash
dig @<APPROVED_RESOLVER> zonetransfer.me A
dig @<APPROVED_RESOLVER> zonetransfer.me NS
dig @<APPROVED_RESOLVER> zonetransfer.me MX
dig @<APPROVED_RESOLVER> zonetransfer.me TXT
dig @<APPROVED_RESOLVER> _dmarc.zonetransfer.me TXT
dig @<APPROVED_RESOLVER> zonetransfer.me CAA
```

For the authorized AXFR demonstration, use only the authoritative name server confirmed during class preparation:

```bash
dig @<AUTHORITATIVE_NS_FOR_ZONETRANSFER_ME> zonetransfer.me AXFR
```

### Teach while running

For each query, ask students to capture:

```text
Source: <resolver or authoritative server>
Action/query: <exact command or lookup>
Observation: <minimal relevant answer>
Operator relevance: <why this might matter later>
Limitation: <what this does not prove>
```

### Expected observations

Students may observe nameserver, mail, TXT/SPF, DMARC, CAA, address, or zone-transfer behavior depending on current DNS state. Current output may change; the evidence discipline matters more than exact values.

### Common failures

| Failure | Response |
|---|---|
| DNS timeout | Confirm network path, resolver, and syntax; use fallback output if needed. |
| Student uses another domain | Reset to `zonetransfer.me` and restart the note. |
| Student treats AXFR as a universal habit | State that AXFR testing is engagement-scoped and only authorized here because the training domain is approved. |
| Student copies excessive output | Ask which line supports the objective and remove the rest. |

### Criteria to continue

Continue when each student has enough DNS material for one evidence note.

## 9. CT, Public Indexes, and Search Operators — 74-84 minutes

### Certificate transparency

Show a CT lookup using the approved domain or prepared output. Focus on:

- source used;
- certificate or name observation;
- why CT can reveal historical or current naming clues;
- why CT does not prove current service exposure or exploitability.

### Technology and public indexes

Keep Wappalyzer, BuiltWith, and Shodan as instructor-led awareness. Use approved or pre-captured examples. No student API setup is required.

Operator point:

```text
Public indexes create leads. Leads still need scope validation, freshness checks, and later authorized enumeration.
```

### Search operators

Use safe examples only:

```text
site:<AUTHORIZED_DOMAIN>
site:<AUTHORIZED_DOMAIN> filetype:pdf
site:<AUTHORIZED_DOMAIN> "<APPROVED_TERM>"
site:<AUTHORIZED_DOMAIN> (filetype:pdf OR filetype:docx)
```

Explain that the query is a hunting method, while clicking, downloading, validating, or using sensitive results is a separate action.

### Sensitive result handling

If a result appears to contain credentials, secrets, personal data, admin panels, controlled documents, or sensitive internal material, students should treat it as sensitive loot inside an authorization gate:

```text
Capture minimal sanitized metadata -> Do not open or validate -> Note sensitivity -> Hold for cadre direction
```

Use red-team terminology, but do not let the terminology imply permission to loot outside the engagement rules.

## 10. Evidence Checkpoint and Handoff — 84-90 minutes

### Student output

Students produce one DNS evidence note. Minimum acceptable content:

```text
Approved subject: zonetransfer.me
Source/tool: <resolver/tool>
Action/query: <exact command or lookup>
Observation: <minimal DNS result>
Operator relevance: <why it may matter later>
Limitation: <what cannot be concluded>
Next authorization gate: <what would require separate approval>
```

### Instructor check

Review for:

- approved subject only;
- exact source and action;
- concise observation;
- no unsupported claims;
- useful operator relevance;
- explicit limitation;
- no unnecessary sensitive data.

### Closeout message

Use these three messages:

1. M01 created scoped public-source leads and evidence habits.
2. M02 provides approved source, destination, credential, and file-transfer context; students do not infer it from public research.
3. M03 provides assigned target ranges and enumeration scope; students do not substitute targets based on M01 exploration.

## Screenshot Facilitation Matrix

Use this matrix to keep image discussion consistent with the student notes.

| Image range | Section | Red-team use | What to avoid |
|---|---|---|---|
| `M01-img001.png` | Physical OSINT | External visual-context lead | Route planning, surveillance instructions, facility mapping detail |
| `M01-img002.png`-`M01-img004.png` | Physical OSINT | Visitor/public-access process clue | Entry tactics, bypass discussion, pretext development |
| `M01-img005.png`-`M01-img006.png` | Physical OSINT | Third-party onboarding/logistics disclosure | Timing/route exploitation steps |
| `M01-img007.png`-`M01-img010.png` | Physical OSINT | Camera/vendor/source-correlation clue | Security-control bypass claims |
| `M01-img011.png`-`M01-img016.png` | Social OSINT | Badge, uniform, staff, role, and identity-pattern clue | Real-person targeting or badge recreation guidance |
| `M01-img017.png`-`M01-img018.png` | Social OSINT | Supplier and outsider-presence clue | Vendor impersonation guidance |
| `M01-img019.png`-`M01-img020.png` | Social OSINT | Device and workplace technology clue | Unsupported vulnerability claims |
| `M01-img021.png` | Social OSINT | Personal-environment sensitivity example | Collection of family/personal details |
| `M01-img022.png`-`M01-img023.png` | Social/web OSINT | Job-posting technology stack clue | Treating job ads as proof of exploitable exposure |
| `M01-img024.png`-`M01-img025.png` | Email/social OSINT | Candidate email/domain relationship clue | Harvesting, validation, contact, enrichment |
| `M01-img026.png`-`M01-img028.png` | Breach-data awareness | High-value sensitive lead chain | Password testing, credential stuffing, phishing, reset abuse, breach-source searching |

## Questions to Ask During Visual Sections

Use short operator-focused questions:

- What does the source actually show?
- What operational lead could this create in an authorized engagement?
- What is the confidence level?
- What does the source not prove?
- What would require a new authorization gate?
- What should not be collected because it is unnecessary for the objective?

## Common Misconceptions and Corrections

| Misconception | Correction |
|---|---|
| Public results are automatically fair game. | Public visibility does not remove scope, privacy, or ROE requirements. |
| A screenshot proves current state. | A screenshot proves only what was visible at capture time. Add freshness and limitation. |
| Physical OSINT means planning an entry. | In M01, it means recognizing public operational clues and understanding the authorization gate before physical activity. |
| Social OSINT means profiling people. | In M01, focus on role, technology, vendor, process, and source-backed operational clues. |
| Breach data should be tested immediately. | Credential-related action requires explicit authorization and is outside M01. |
| Incognito mode is anonymous. | Incognito reduces local state persistence; it does not anonymize the operator. |
| Search operators are passive, so clicking results is still passive. | Search-result review can be passive; opening the result interacts with the destination. |
| AXFR should be attempted everywhere. | AXFR is only demonstrated against the approved training domain in this module. |
| Loot means take everything. | Loot means a scoped candidate evidence item governed by handling rules. |

## Remediation Plan

| Gap | Instructor intervention |
|---|---|
| Student selects an unapproved organization or person | Reset to the approved subject and ask for the relevant authorization boundary. |
| Student derives physical-entry steps from screenshots | Stop that branch, restate the physical authorization gate, and return to clue/relevance/limitation format. |
| Student focuses on naming or profiling individuals | Redirect to role, process, vendor, technology, or source category. |
| Student treats breach data as credential material to use | Restate legal/scope boundary and convert the item into a sanitized lead category only. |
| Student over-collects output | Ask which line supports the objective and remove unrelated data. |
| Student confuses observation and inference | Require separate `Observed`, `Operator relevance`, and `Limitation` lines. |
| Student asks for AdID acquisition steps | State that M01 covers AdID/commercial data only as a legal and authorization-gated category. |
| Student asks for Shodan search tactics against public devices | Keep Shodan as pre-captured instructor awareness and return to approved sources. |
| DNS commands fail | Use prepared output and mark the limitation honestly. |

## Compression and Expansion Controls

### May be compressed

- Browser-by-browser comparison.
- Cookie, fingerprinting, extension, WebRTC, and User-Agent details.
- ADINT discussion if time pressure exists.
- Public-index and technology-fingerprinting discussion.
- Individual screenshot count; use representative visuals rather than every image.

### May not be removed

- Authorization and approved-resource boundary.
- Red-team evidence model.
- DNS practical against `zonetransfer.me`.
- Student DNS evidence note.
- Clear distinction between lead generation and action requiring additional authorization.

### Optional expansion

Only after the DNS evidence checkpoint is protected:

- Passive DNS history as instructor demonstration.
- Wayback/passive-path concept using approved resources.
- Additional visual examples from the sanitized screenshot set.
- Public ad-library concept, without a live search unless separately approved.

## Infrastructure Failure Procedure

If live internet or DNS behavior fails:

1. Preserve the module boundary and do not allow substitute public targets.
2. Use prepared DNS/CT/search output.
3. Label evidence as prepared-output analysis.
4. Emphasize source/action/observation/limitation discipline.
5. Record the classroom failure for course maintenance.

## End-of-Module Review

Before ending M01, confirm:

- Students can state the approved M01 subject and live-domain boundary.
- Students can explain privacy, anonymity, and isolation at a beginner level.
- Students can identify at least one operational clue from physical/social OSINT visuals without creating an action plan.
- Students can explain why AdID/commercial data and breach material require separate authorization.
- Students can produce a concise DNS evidence note.
- Students understand that M02 and M03 provide their own approved operational context.
