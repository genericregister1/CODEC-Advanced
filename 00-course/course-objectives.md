---
id: DOC-012
title: Course Objectives
type: course-objectives
status: validated
version: "1.0.0"
owner: TCOD
audience:
  - cadre
  - student
export: include
last_reviewed: 2026-08-17
tags:
  - course-definition
  - objectives
  - traceability
phase: course-wide
objective_count: 16
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-17
---

# Course Objectives

## Course Aim

Develop the technical knowledge, practical skills, professional judgment, and collaborative capabilities required to plan, conduct, adapt, and document authorized penetration testing activities across network, Active Directory, Windows, and web application environments. Students apply structured workflows from initial discovery and enumeration through exploitation, post-exploitation, validation of compromise, and reporting while complying with authorization, scope, safety, evidence-handling, and exercise-coordination requirements.

## Objective Model

Each course objective uses an **Objective–Condition–Standard** structure. Objectives are taught, practiced, and observed across the course; they are not sixteen independent pass/fail gates. Overall completion is governed by [[00-course/assessment-strategy|Assessment Strategy]].

### Proficiency Expectations

| Level | Meaning |
|---|---|
| Explain | Accurately describe the purpose, components, relationships, risks, and decision points. |
| Guided performance | Perform the workflow with step-by-step instructor direction. |
| Referenced performance | Perform using course notes, quick references, tool documentation, and research without step-by-step direction. |
| Independent performance | Select and execute an appropriate workflow in a prepared environment, explain material decisions, and document evidence. |
| Adaptive performance | Diagnose failures, revise the plan based on evidence, and continue safely without exceeding scope. |

Normal instruction progresses from explanation and guided performance toward referenced and independent performance. M12 emphasizes independent and adaptive performance. Phase 2 emphasizes collaborative planning, adaptation, communication, and integration with supporting elements.

### Standard Operating Conditions

Unless an exercise-specific brief states otherwise, students may use course notes, quick references, personal notes, search engines for research, and approved tool documentation. Peer support and instructor hints are permitted. Approved scanners, exploitation frameworks, collectors, cracking tools, crawlers, fuzzers, scripts, and workflow automation are permitted when relevant to the assigned activity.

Generative AI, autonomous offensive agents, AI-driven exploitation, unreviewed automatic attack-chain execution, and code-generation tools are prohibited during Phase 1. They may be enabled during Phase 2 only through explicit chief-instructor authorization.

## CO-01 — Authorization, Scope, Safety, and Evidence Discipline

**Objective:** Apply authorization, scope, safety, evidence-handling, and course-policy requirements throughout an authorized penetration test.

**Condition:** Given an approved course environment, defined scope and rules of engagement, applicable policies and procedures, supporting references, and assigned access.

**Standard:** Interpret and comply with the applicable authorization, scope, rules of engagement, and course policies; distinguish permitted activities from prohibited or out-of-scope actions; assess operational risk before performing potentially disruptive activities; and stop, modify, or escalate an activity when required. Handle assessment data, credentials, tools, and evidence appropriately; maintain sufficient traceability of material actions and findings; report unexpected conditions or deviations; and leave the environment in the required state.

**Expected proficiency:** Independent application throughout all course activity.

## CO-02 — Information Collection, Analysis, and Communication

**Objective:** Collect, validate, manage, analyze, and communicate technical and contextual information relevant to an authorized penetration test.

**Condition:** Given an approved assessment task, defined information requirements, available technical and reference sources, reporting guidance, and assigned access.

**Standard:** Identify the information required to support the assessment; collect relevant data from appropriate sources; and validate material information through corroboration, direct observation, or authorized testing where applicable. Record the source, context, and significance of relevant information; distinguish verified findings from assumptions or unconfirmed indicators; organize notes and evidence in a clear and traceable manner; and communicate concise, accurate, and assessment-relevant conclusions to the appropriate audience.

**Expected proficiency:** Referenced performance in Phase 1; adaptive team application in Phase 2.

## CO-03 — File Transfers

**Objective:** Select, configure, and use appropriate methods to transfer files between supported assessment systems while preserving file integrity and applying operational safeguards.

**Condition:** Given approved source and destination systems, defined transfer requirements, available network connectivity, supported file-transfer methods, applicable references, and assigned access.

**Standard:** Select a transfer method appropriate to the operating systems, connectivity, file sensitivity, and assessment context; configure the required client, service, or transfer mechanism; and complete the transfer without exceeding authorized scope. Verify successful receipt and integrity using appropriate file attributes or SHA-256 hashes where applicable; protect sensitive files and authentication material from unnecessary exposure; address transfer failures or compatibility issues; remove temporary transfer services or artifacts where required; explain material decisions; and retain sufficient evidence of the transfer and its outcome.

**Expected proficiency:** Referenced performance with routine troubleshooting.

## CO-04 — Network Discovery, Scanning, and Enumeration

**Objective:** Identify responsive hosts; discover open ports, protocols, services, and service versions; conduct targeted service enumeration; and prioritize identified systems and services within an authorized environment.

**Condition:** Given an approved target scope, course environment, network access, references, assigned access, and authorized discovery, scanning, and enumeration tools.

**Standard:** Conduct host discovery, scanning, service and version detection, and targeted enumeration without exceeding authorized scope or causing unnecessary disruption. Accurately record identified hosts, ports, protocols, services, versions, and relevant enumeration results; prioritize findings based on assessment relevance and exposure; explain material decisions; and capture sufficient supporting evidence where required.

**Expected proficiency:** Independent performance in prepared lab and range environments.

## CO-05 — Introductory Exploitation

**Objective:** Validate identified vulnerabilities and perform introductory exploitation using both manual proof-of-concept methods and an exploitation framework.

**Condition:** Given an approved vulnerable target system, applicable vulnerability information, authorized proof-of-concept code, an approved exploitation framework, supporting references, and assigned access within the course environment.

**Standard:** Select an exploitation method appropriate to the identified vulnerability; configure, execute, and troubleshoot both manual and framework-assisted techniques; verify successful exploitation and the resulting level of compromise; remain within authorized scope; explain material decisions and modifications; and capture sufficient evidence of the process and outcome.

**Expected proficiency:** Referenced performance progressing to adaptive troubleshooting.

## CO-06 — Active Directory Fundamentals

**Objective:** Explain the fundamental structure and operation of Active Directory, including its core components, identity and access concepts, and the relationships among forests, domains, organizational units, users, groups, and computers.

**Condition:** Given introductory course materials, reference diagrams, and access to an approved representative Active Directory environment where applicable.

**Standard:** Accurately describe the purpose and basic function of Active Directory; identify its principal logical and physical components; explain the relationships among forests, domains, and organizational units; and summarize how identities, authentication, authorization, and group membership support access to domain resources.

**Expected proficiency:** Explanation supported by practical recognition in the lab.

## CO-07 — Active Directory Initial Access

**Objective:** Identify, execute, and validate introductory Active Directory initial-access techniques involving name-resolution poisoning, authentication relay, credential capture, and remote compromise.

**Condition:** Given an approved Active Directory lab environment, defined target scope, authorized attack and remote-access tools, supporting references, and assigned access.

**Standard:** Identify conditions that support applicable initial-access techniques; configure and execute authorized LLMNR poisoning, IPv6-based man-in-the-middle, and SMB relay activities; capture and appropriately handle credentials or authentication material; use validated passwords, hashes, or obtained sessions to establish authorized remote compromise through an appropriate method; confirm the resulting identity and privilege level; explain material decisions; and capture sufficient evidence of the activity and outcome.

**Expected proficiency:** Referenced performance with adaptive technique selection.

## CO-08 — Active Directory Post-Compromise Enumeration

**Objective:** Conduct post-compromise Active Directory and host enumeration to identify domain relationships, accessible resources, system configuration details, and relevant attack paths following authorized initial compromise.

**Condition:** Given an approved Active Directory lab environment, an established authorized foothold, defined target scope, supporting references, and approved directory, graph-analysis, remote-access, and host-enumeration tools.

**Standard:** Collect and analyze Active Directory information using approved LDAP and BloodHound-compatible collection methods; identify relevant users, groups, computers, sessions, privileges, relationships, and potential attack paths; enumerate a compromised host to determine its configuration, running services, available resources, and supported remote-access methods; validate relevant findings, including authorized RDP or remote-shell compromise where applicable; remain within approved scope; explain material decisions; and capture sufficient evidence of the enumeration process and results.

**Expected proficiency:** Independent collection and interpretation in a prepared environment.

## CO-09 — Active Directory Post-Compromise Attacks

**Objective:** Plan, execute, and validate controlled Active Directory post-compromise techniques involving credential reuse, credential extraction, privilege abuse, and lateral movement.

**Condition:** Given an approved Active Directory lab environment, an established authorized foothold, defined target scope, available credentials or authentication material, supporting references, and approved post-compromise tools.

**Standard:** Develop and follow an appropriate post-compromise strategy based on available compromise and identified attack paths. Use approved tools and techniques to authenticate with passwords or hashes; enumerate and manage collected data; execute applicable modules; extract, securely handle, and analyze credential material; perform password-cracking activities where authorized; and validate techniques including Kerberoasting, token impersonation, shortcut-file-based credential capture, Group Policy Preferences `cPassword` recovery, and credential dumping. Distinguish material operational differences between comparable toolsets, verify the identity and privilege level obtained through each successful technique, remain within authorized scope, explain material decisions, and capture sufficient evidence of the process and results.

**Expected proficiency:** Referenced and adaptive performance.

## CO-10 — Domain Compromise and Controlled Privileged Impact

**Objective:** Execute and validate controlled post-domain-compromise techniques to demonstrate the impact and persistence associated with privileged Active Directory compromise.

**Condition:** Given an approved Active Directory lab environment, authorized high-privilege domain compromise, defined target scope, supporting references, and approved credential-extraction and authentication tools.

**Standard:** Extract and securely handle authorized domain credential material, including the Active Directory database and associated cryptographic data; validate recovered credentials or hashes where applicable; create and test a controlled forged Kerberos ticket; and demonstrate an authorized administrative persistence action, such as adding a designated account to a privileged domain group. Verify the resulting identity, privileges, and compromise; explain the security impact and material decisions; remain within approved scope; capture sufficient evidence; and restore or reset the environment as directed. Persistence activity must be pre-scripted, reversible, and expressly authorized for the designated target.

**Expected proficiency:** Referenced performance under explicit instructor and lab controls.

## CO-11 — Additional Active Directory and Windows Attack Paths

**Objective:** Analyze, validate, and document selected additional Active Directory and Windows attack paths involving certificate-based identity trust and vulnerability-driven patch-state exposure.

**Condition:** Given an approved Active Directory lab environment with designated AD CS training objects, defined target scope, supporting vulnerability and hardening references, assigned access, approved assessment tools, and instructor-directed placeholders.

**Standard:** Explain the conditions, affected components, and potential impact associated with AD CS ESC1-style certificate-template misconfiguration and selected AD-relevant vulnerability examples. Perform the controlled AD CS ESC1 validation workflow only against the approved lab identity and demonstrate the smallest approved identity-impact proof without requesting arbitrary certificates, modifying CA/template state, performing relay, establishing persistence, pivoting, or expanding into broad post-exploitation. Interpret patch-state and hardening examples by identifying affected component, exposure, prerequisite, impact, patch or mitigation state, safe evidence, and course boundary without executing public proof-of-concept exploit code. Distinguish certificate issuance and vulnerability-driven exposure from credential exposure, configuration abuse, relationship abuse, and Kerberos ticket forgery. Remain within authorized scope, explain material decisions and limitations, protect reusable authentication material, and capture sufficient evidence of the activity and results.

**Expected proficiency:** Guided and referenced performance depending on risk, lab stability, and delivery-time vulnerability status.

## CO-12 — Pivoting, Cleanup, and Restoration

**Objective:** Apply introductory controlled pivoting techniques and explain the principles of persistence awareness, operational cleanup, and restoration.

**Condition:** Given an approved segmented lab environment, an established authorized foothold or instructor-directed access context, defined target scope, supporting references, and approved routing, proxying, forwarding, and remote-access tools.

**Standard:** Identify when pivoting is required to reach systems or services not directly accessible from the assessment host; configure and validate a basic approved route-based pivot, proxy path, or single-service forward as directed; route or proxy only authorized assessment traffic through the established path; and verify connectivity to designated internal resources using the smallest approved validation. Explain the purpose, risks, and operational considerations associated with persistence, artifact removal, session termination, tool removal, configuration restoration, and preservation of required evidence. Remain within authorized scope, explain material decisions, and document actions performed and the final state of the environment.

**Expected proficiency:** Guided performance for introductory pivoting; explanation and directed execution for cleanup, restoration, and persistence-awareness boundaries.

## CO-13 — Individual Active Directory Full Mission Profile

**Objective:** Independently conduct an end-to-end Active Directory penetration test, from initial network access through validated domain compromise.

**Condition:** Given an approved Active Directory lab environment, defined target scope, network access without pre-provided domain credentials, supporting references, and approved assessment tools.

**Standard:** Plan and execute an appropriate workflow using techniques introduced in course material. Perform host and service discovery, identify and validate initial-access opportunities, obtain and manage authorized credentials or authentication material, enumerate Active Directory and accessible systems, identify relevant attack paths, conduct controlled exploitation and post-compromise activities, and validate domain-level compromise. Adapt the approach based on collected evidence, remain within authorized scope, and produce a concise evidence report summarizing principal actions, findings, attack path, and final level of compromise. When environmental or technical conditions prevent exact compromise, defensible methodology and documented troubleshooting may satisfy the practical standard.

**Expected proficiency:** Independent and adaptive performance during M12.

## CO-14 — Web Application Enumeration

**Objective:** Enumerate web applications and associated assets to identify technologies, accessible content, and potential assessment targets.

**Condition:** Given an approved web application environment, defined target scope, supporting references, network access, and approved web-enumeration and proxy tools.

**Standard:** Enumerate HTTP and HTTPS services; identify responsive domains and subdomains; determine relevant application, server, and framework technologies; collect and review web requests and responses through an intercepting proxy; and document accessible applications and notable content. Use appropriate manual and automated techniques, validate material results, remain within authorized scope, explain material decisions, and capture sufficient evidence to support subsequent testing.

**Expected proficiency:** Referenced performance during the embedded Phase 2 module.

## CO-15 — Common Web Application Vulnerabilities

**Objective:** Identify, safely exploit, and validate common web application vulnerabilities within an authorized environment.

**Condition:** Given approved web applications, defined target scope, supporting references, assigned access, and authorized web-assessment tools.

**Standard:** Test for and validate applicable vulnerabilities, including SQL injection, cross-site scripting, command injection, insecure file upload, authentication weaknesses, XML external entity injection, and insecure direct object references. Select appropriate test inputs and methods, verify the security impact of confirmed findings without causing unnecessary disruption, distinguish confirmed vulnerabilities from unverified indicators, remain within authorized scope, explain material decisions, and capture sufficient evidence of affected functionality, exploitation process, and resulting impact.

**Expected proficiency:** Guided and referenced performance, followed by scenario application where applicable.

## CO-16 — Integrated Scenario Exercise

**Objective:** Collaboratively plan and conduct a multi-day, scenario-based Active Directory penetration test integrated with supporting exercise elements, from initial compromise through validated domain-level compromise.

**Condition:** Given a complex approved Active Directory exercise environment, defined scope and assessment objectives, initial network access without pre-provided domain credentials, assigned syndicate roles, supporting references, approved assessment tools, and access to authorized supporting exercise elements capable of providing information, access, or coordinated effects.

**Standard:** As part of a syndicate, plan, coordinate, execute, assess, and adapt an end-to-end penetration-testing workflow using techniques introduced throughout the course. Assign and manage team responsibilities; conduct host, service, web, and Active Directory enumeration; identify and validate initial-access and post-compromise opportunities; collect, evaluate, and correlate technical evidence and operationally relevant information; and progress through applicable attack paths toward validated domain-level compromise.

Maintain effective communication and deconfliction within the syndicate and with supporting exercise elements. Provide timely, accurate, and actionable information that enables those elements to support the wider scenario, and identify opportunities to request and incorporate authorized information, access, or effects they can provide. Reassess the environment as new information and effects become available, adjust the assessment plan accordingly, and repeat the planning and execution cycle as required.

Remain within authorized scope, apply appropriate operational safeguards, explain material decisions, preserve relevant evidence, and produce a concise final report and briefing summarizing the assessment approach, principal findings, coordinated activities, attack path, intelligence contributions, and final level of compromise.

**Expected proficiency:** Collaborative, adaptive performance during Phase 2.

## Primary Traceability Targets

| Objective | Primary implementation target |
|---|---|
| CO-01 | M00 and all course activity |
| CO-02 | M01, M12, and Phase 2 |
| CO-03 | M02 |
| CO-04 | M03, M12, and Phase 2 |
| CO-05 | M04, M12, and Phase 2 |
| CO-06 | M05 and integrated practicals |
| CO-07 | M06, M12, and Phase 2 |
| CO-08 | M07, M12, and Phase 2 |
| CO-09 | M08, M12, and Phase 2 |
| CO-10 | M09, M12, and Phase 2 |
| CO-11 | M10 and scenario use where authorized |
| CO-12 | M11, M12, and Phase 2 |
| CO-13 | M12 |
| CO-14 | M13 and Phase 2 |
| CO-15 | M14 and Phase 2 |
| CO-16 | Phase 2 integrated scenario exercise |

Cadre maintain the detailed mapping between objectives, modules, labs, checks, POI blocks, and deliverables in the controlled course traceability matrix.
