---
id: DOC-017
title: Course Policies
type: course-policies
status: validated
version: "1.0.0"
owner: TCOD
audience:
  - cadre
  - student
export: include
last_reviewed: 2026-08-17
tags:
  - policy
  - acceptable-use
  - rules-of-engagement
  - conduct
phase: course-wide
mandatory_review: true
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-17
---

# Course Policies

> [!danger] Mandatory review
> Every student and cadre member must review these policies before receiving or using course access. The chief instructor and hosting organization must extend this baseline with cohort-, location-, partner-, and scenario-specific requirements where needed. No local addition may reduce the protections or distribution controls in this document without TCOD approval.

## Policy Authority

TCOD owns the course-policy baseline. The hosting organization provides local administrative authority. The chief instructor controls course execution and may issue more restrictive delivery or scenario instructions. Exercise-specific rules of engagement take precedence when they are more restrictive; they may authorize higher-risk activity only when this document explicitly permits scenario-specific authorization.

## Professional Conduct

All participants must:

- act professionally, respectfully, and lawfully;
- follow cadre direction and support a safe learning environment;
- avoid harassment, discrimination, intimidation, humiliation, and disruptive conduct;
- protect controlled course material, student information, credentials, and exercise data;
- use technical capability only for authorized course objectives;
- report errors, unintended effects, and safety concerns promptly;
- avoid reckless competition or actions that place infrastructure, people, or the course mission at unnecessary risk; and
- cooperate with stop-work, incident-response, and evidence-preservation instructions.

The chief instructor may remove a participant from an activity or the course when conduct threatens safety, security, delivery, or partner trust.

## Authorization and Rules of Engagement

All offensive activity must satisfy every applicable condition below.

| Control | Rule |
|---|---|
| Approved targets | Interact only with targets explicitly assigned by the instructor, lab authority, or scenario rules of engagement. |
| Approved source systems | Use only assigned course workstations, lab hosts, range systems, approved removable media, and approved network paths. |
| Approved time windows | Conduct activity only during scheduled classes, practicals, exercises, or explicitly authorized after-hours range periods. |
| Permitted techniques | Use techniques covered by the instructor or explicitly permitted in the applicable lab or scenario brief. |
| Authentication testing | Conduct only against approved targets with approved tools and constraints. |
| Data access | Access only data required by the assigned activity and stop when unexpected non-exercise data appears. |
| Pivoting | Pivot only through approved compromised systems toward approved targets. |
| External networks | Never interact with systems or networks outside assigned scope. |
| Rate and impact | There is no universal numeric rate limit; students must avoid unnecessary disruption and comply with technique-specific constraints. |
| Stop-work authority | Any cadre member may stop activity for a scope, safety, security, policy, infrastructure, or emergency concern. |

Students must be able to identify the approved source, target, time window, technique set, expected impact, evidence requirement, and stop conditions before beginning offensive activity.

## Restricted and Higher-Risk Activity

### Social Engineering

Social engineering is permitted only against designated exercise role players through pre-approved scenarios and communication channels. Targeting real personnel, external organizations, personal accounts, or unbriefed participants is prohibited.

### Wireless Testing

Wireless testing is permitted only against isolated, course-owned or explicitly approved wireless infrastructure and devices. Scanning, connecting to, disrupting, or collecting information from unrelated wireless networks is prohibited.

### Destructive Testing and Denial of Service

Destructive or denial-of-service activity is excluded by default. It may occur only when all of the following are true:

- written scenario-specific rules of engagement expressly authorize the activity;
- the target is disposable and designated for that purpose;
- range-master oversight is available;
- expected impact and stop conditions are defined; and
- the activity cannot affect external or shared non-target infrastructure.

### Persistence

Persistence is excluded as a general student capability. A pre-scripted, reversible demonstration may be performed on a designated system when expressly authorized. Students must record the action and restore or reset the environment as directed.

### Evasion and Stealth

General-purpose evasion of production defenses is outside the course baseline. Limited discussion of operational exposure or defensive indicators may be used to explain impact and decision-making.

## Incident and Anomaly Reporting

Students must immediately stop the affected activity and notify any cadre member when they encounter:

- an unexpected live or external target;
- apparent real credentials or authentication material;
- unintended Internet connectivity or routing;
- a host outside assigned scope;
- malware or a suspicious file not explicitly authorized for the activity;
- unexpected personal, organizational, or non-exercise data;
- unstable lab or range behavior;
- accidental damage or unexpected service impact;
- a policy, scope, or safety concern; or
- uncertainty about whether an action is authorized.

### Escalation Routes

- General: **Student → any cadre member → chief instructor**.
- Infrastructure, lab, or range: **Student → any cadre member → chief instructor → range master/backend operators**.
- Serious incidents: the chief instructor coordinates with the range master, TCOD course owner, hosting-organization representative, and other organizational authorities as required.

Do not continue investigating an anomaly unless directed. Preserve relevant evidence and avoid spreading suspected malware, credentials, or data.

## Recording, Images, and Notes

| Activity | Policy |
|---|---|
| Audio recording | Prohibited |
| Video recording | Prohibited |
| Photographing boards or projected slides | Prohibited |
| Capturing instructor demonstrations | Prohibited |
| Images containing students or instructors | Prohibited |
| Written personal notes | Allowed and encouraged |
| Lab screenshots for evidence | Allowed when required; text logs are preferred where practical |
| Exporting presentation material | Prohibited outside the approved student package |

Screenshots must be limited to relevant evidence and stored only through approved mechanisms. They must not capture unrelated users, real names, personal information, external systems, or non-exercise data.

## Credentials, Secrets, and Authentication Material

- Use course credentials only for their intended lab, platform, or scenario.
- Do not reuse course credentials outside the course environment.
- Do not change provided passwords unless directed; stable credentials support lab reliability and recovery.
- Do not save credentials in browsers.
- Do not use personal accounts or credentials on course systems.
- VPN certificates and WireGuard configurations are managed by backend personnel.
- Course activities do not require student-managed API keys unless a scenario-specific authorization states otherwise.
- Passwords, hashes, tickets, tokens, and secrets may be shared within an authorized team only through approved removable media or the classroom file share.
- Controlled exercise credentials may appear in evidence stored on approved course systems.
- SHA-256 should be used for file-integrity verification where applicable.
- Backend personnel reset workstations, storage, file shares, and credentials at course closeout.

## Data and Evidence Handling

Approved storage and transfer mechanisms are:

- assigned local course workstations;
- the classroom file share;
- approved course-owner-provided removable media;
- the approved classroom or collaboration platform; and
- the approved internal Git service.

Email, personal cloud storage, personal Git repositories, personal messaging services, unapproved removable media, and personal devices are prohibited.

Evidence remains unencrypted when required for cadre review within the controlled classroom environment. This does not authorize moving it outside the controlled environment. Evidence must be deleted or sanitized according to [[00-course/assessment-strategy#Evidence Handling and Retention|Assessment Evidence Retention]].

No PII, real credentials, personal accounts, personal equipment, or non-exercise organizational data may be intentionally introduced into labs or the range. Unexpected material must be isolated and reported immediately.

## Collaboration, Research, and External Assistance

### Phase 1

Allowed:

- peer assistance;
- course notes and quick references;
- personal notes from prior training;
- search engines;
- public documentation and forums;
- public walkthroughs; and
- approved course tools and automation.

Prohibited:

- generative AI;
- autonomous offensive agents;
- AI-driven exploitation;
- code-generation tools;
- unreviewed automatic attack-chain execution; and
- solutions or restricted material from previous cohorts.

### Phase 2

Team collaboration is mandatory. AI, autonomous capability, or code-generation tools may be used only after explicit chief-instructor authorization. Authorization must define the tool, purpose, data boundary, and constraints. Public or external services must never receive controlled course data, credentials, network details, evidence, or scenario information unless explicitly approved.

## Personal Tools and Equipment

| Item | Policy |
|---|---|
| Personal scripts created during the course | Allowed within scope |
| Pre-existing personal scripts | Require cadre review before use |
| Custom wordlists | Allowed within scope and important to Phase 2 |
| Unapproved packages | Prohibited |
| Browser extensions | Approved extensions only |
| USB devices | Course-owner-provided or explicitly approved devices only |
| Additional network adapters | Course-owner-provided or explicitly approved devices only |
| Personal exploitation frameworks | Prohibited |
| Remote-access tools | Approved tools only |

Students request approval from any cadre member. The request is escalated to the chief instructor, who decides after cadre discussion when needed.

## Course-Material Distribution

| Material | Student retention | Public or external redistribution |
|---|---|---|
| Personal student notes | Allowed | Subject to removal of controlled content |
| Slides in approved student package | Allowed | Prohibited without TCOD approval |
| Quick references in approved student package | Allowed | Prohibited without TCOD approval |
| Lab screenshots | Not authorized for retention after directed closeout | Prohibited |
| Lab appliances and snapshots | Prohibited | Prohibited |
| Credentials, hashes, tickets, and secrets | Prohibited after course closeout | Prohibited |
| Scenario material | Prohibited unless included in an approved release | Prohibited |
| Generated reports | Sanitized reports may be retained | Reports containing screenshots, credentials, scenario details, network information, or restricted evidence may not be redistributed |
| Master repository and course source | Not provided to students | Prohibited |

Approved partners may receive the complete repository or approved packages under TCOD control. Students receive only the approved student export. Course content is controlled training material, not a publicly licensed open-source content release.

## Reset, Cleanup, and Final State

Students must follow authoritative lab, range, and scenario instructions for:

- terminating sessions;
- stopping temporary services;
- removing tools or transferred files;
- restoring configuration;
- preserving required evidence;
- returning removable media; and
- surrendering equipment for backend reset.

Students must not alter snapshots, templates, network definitions, range services, or backend infrastructure unless explicitly assigned.

## Policy Violations

Immediate stop-work conditions include any security, scope, rules-of-engagement, conduct, or safety violation.

- Any cadre member may suspend activity or lab access in an emergency.
- The chief instructor leads the initial investigation with the range master, TCOD course-owner representative, hosting-organization representative, and first responding cadre member as applicable.
- Serious violations may result in removal from the activity or course.
- The cadre determines the effect on course completion, subject to TCOD escalation for exceptional or disputed cases.
- Organizational escalation depends on the nature, severity, impact, and reporting obligations of the incident.

## Acknowledgement

Participation and use of course systems constitute acceptance of these policies and any approved cohort-specific additions. Questions about authorization must be resolved before action, not after it.
