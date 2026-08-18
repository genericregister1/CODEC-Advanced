---
id: DOC-018
title: Course Glossary
type: glossary
status: validated
version: "1.0.0"
owner: TCOD
audience:
  - cadre
  - student
export: include
last_reviewed: 2026-08-17
tags:
  - glossary
  - terminology
  - definitions
phase: course-wide
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-17
---

# Course Glossary

## Usage Rules

- Use **Active Directory** at first occurrence in a document; **AD** may be used afterward.
- Prefer **penetration test** or **pentest** where technically accurate.
- Prefer red-team and offensive-security wording such as **attack**, **exploit**, and **compromise** when those terms accurately describe the activity.
- Use **validation** for confirming credentials, findings, impact, access, or technical results rather than as a general substitute for exploitation.
- Prefer **evidence** over **artifact** for material used to support a finding or action.
- Use **final practical** for M12 and **integrated scenario exercise** or **Phase 2 exercise** for the multi-day scenario.
- Avoid **capstone** except as a generic description of the concluding course activities.

## Course and Governance Terms

| Term or abbreviation         | Course definition                                                                                                                                                 | Reference authority        |
| ---------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------- |
| CODEC Advanced               | The TCOD-owned practical penetration-testing course defined by this repository.                                                                                   | Internal course definition |
| CODEC Adv.                   | Approved short title for CODEC Advanced.                                                                                                                          | Internal course definition |
| TCOD                         | Permanent course owner, content authority, and release approval authority.                                                                                        | Internal course definition |
| Cadre                        | The collective instructional, range, backend, and designated control personnel supporting the course.                                                             | Internal course definition |
| Chief instructor             | The senior instructor who controls execution, adaptations, staffing, milestones, completion decisions, and operational go/no-go decisions for an active delivery. | Internal course definition |
| Hosting organization         | The partner or organization that sponsors delivery and provides local administrative support and facilities.                                                      | Internal course definition |
| Program of Instruction (POI) | The authoritative cohort-specific delivery schedule, milestones, assignments, and revision log.                                                                   | Internal course definition |
| Course baseline              | The TCOD-approved objectives, policy, requirements, architecture, and release state applicable to supported deliveries.                                           | Internal course definition |
| Cohort                       | A group of students participating in one scheduled course delivery.                                                                                               | Internal course definition |
| Student package              | The generated, allowlisted, student-safe export of approved course material.                                                                                      | Internal course definition |
| Complete                     | Final non-numerical outcome indicating that all course-completion criteria were satisfied.                                                                        | Internal course definition |
| Incomplete                   | Final non-numerical outcome indicating that one or more course-completion criteria remained unsatisfied at closeout.                                              | Internal course definition |

## Course Structure Terms

| Term or abbreviation | Course definition | Reference authority |
|---|---|---|
| Module | A stable unit of curriculum development independent of a specific delivery day. | Internal course definition |
| Phase 1 | Instructor-led foundation, demonstration, guided practice, independent lab activity, and the M12 individual final practical. | Internal course definition |
| Phase 2 | The multi-day integrated team scenario conducted on the shared range. | Internal course definition |
| Final practical | M12 — Final Practical: Phase 1, the individual one-day Active Directory full mission profile conducted in LAB-04. | Internal course definition |
| Integrated scenario exercise | The seven-to-nine-day Phase 2 team exercise integrated with supporting exercise elements. | Internal course definition |
| Syndicate | A student team assigned to plan and execute Phase 2 activity. | Internal course definition |
| Team Lead | Student role responsible for priorities, coordination, decisions, and team control. | Internal course definition |
| Evidence and Reporting Lead | Student role responsible for action logs, evidence management, reports, handovers, and information requests. | Internal course definition |
| Operator | Student role responsible for technical execution, analysis, validation, and reporting. | Internal course definition |
| Immediate-feedback check | Instructor question or practical observation used to identify understanding, misconceptions, or blockers during instruction. | Internal course definition |
| Remediation | Directed additional explanation, practice, or review used to address a learning gap during the active course. | Internal course definition |
| After-Action Review (AAR) | Structured review of delivery, performance, technical issues, and improvements after an activity or course. | Internal course definition |

## Environment and Scope Terms

| Term or abbreviation                      | Course definition                                                                                                                                                                                                                  | Reference authority                                   |
| ----------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Lab                                       | An isolated Phase 1 technical environment and its authoritative setup, validation, reset, and troubleshooting documentation.                                                                                                       | Internal course definition                            |
| Range                                     | The shared Phase 2 cyber environment that supports scenario operations and integrated effects.                                                                                                                                     | Internal course definition                            |
| Host                                      | Any addressed computer or virtual machine in the approved environment.                                                                                                                                                             | Internal course definition                            |
| System                                    | A host, service, platform, network component, or combined technical capability under discussion.                                                                                                                                   | Internal course definition                            |
| Target                                    | An approved host, service, application, account, or component designated for authorized testing. A host is not a target until the applicable activity authorizes it.                                                               | Internal course definition                            |
| Source system                             | The approved workstation, host, service, or network location from which an activity originates.                                                                                                                                    | Internal course definition                            |
| Attack host / attack machine / attack box | The approved system used by a student or operator to conduct assessment activities against authorized targets. It serves as the primary source system for tools, commands, connections, evidence collection, and supporting files. | Internal course definition                            |
| Scope                                     | The explicitly authorized systems, sources, identities, time windows, techniques, and effects for an activity.                                                                                                                     | Internal course definition; NIST terminology context  |
| Rules of engagement (ROE)                 | The activity-specific permissions, constraints, coordination requirements, and stop conditions governing authorized actions.                                                                                                       | Internal course definition; NIST terminology context  |
| Stop condition                            | A technical, safety, policy, scope, or operational state that requires immediate suspension or modification of activity.                                                                                                           | Internal course definition                            |
| Disposable target                         | A designated system that may be disrupted, destroyed, or reset under written scenario authorization without affecting non-target services.                                                                                         | Internal course definition                            |
| Host-only network                         | A virtualization network that permits communication among designated host and guest systems without routing to external networks unless separately configured.                                                                     | Virtualization platform documentation                 |
| Pivot                                     | A compromised system or established tunnel used to route authorized assessment traffic toward an otherwise unreachable approved target.                                                                                            | Internal course definition; penetration-testing usage |
| Route-based pivot                         | A controlled pivot method where approved target traffic follows a host route through a tunnel interface rather than through a single tool-specific proxy.                                                                            | Internal course definition                            |
| Proxychains                               | A tool wrapper used in the course to force selected TCP-capable tools through an approved proxy path. It does not make all tools, protocols, or scanning methods reliable or authorized.                                            | Internal course definition; proxychains usage         |
| SOCKS proxy                               | A proxy service that can relay TCP connections for proxy-aware tools or tools wrapped through a proxying mechanism.                                                                                                                  | Common networking terminology                         |
| Port forward                              | A single-service forwarding rule or listener that accepts traffic on one address and port and forwards it to a selected destination address and port.                                                                                | Common networking terminology                         |
| Tunnel interface                          | A local network interface created by an approved tunnel tool and used by the route table to carry selected traffic through the tunnel.                                                                                               | Internal course definition                            |
| Final state                               | The documented end condition of an activity, including stopped sessions, removed tool artifacts, restored configuration, retained evidence, and unresolved issues or approved lab-retirement decisions.                              | Internal course definition                            |

## Evidence and Reporting Terms

| Term or abbreviation | Course definition | Reference authority |
|---|---|---|
| Evidence | Commands, output, logs, screenshots, notes, hashes, timestamps, or other material sufficient to support a reported action, finding, or outcome. | Internal course definition |
| Lightweight evidence report | Concise Markdown record of target, time, action, relevant output, interpretation, outcome, and limitations. | Internal course definition |
| Attack path | A sequence of relationships, weaknesses, credentials, privileges, and actions that enables progression from an initial position to a higher-value compromise. | Internal course definition; Microsoft and BloodHound terminology context |
| Finding | A confirmed and documented condition relevant to the authorized penetration test. | Internal course definition |
| Indicator | An observation that may require additional analysis before it is treated as a confirmed finding. | Internal course definition |
| Intelligence | Collected and assessed information that supports planning, decision-making, coordination, targeting, or wider exercise activity. | Internal course definition |
| SHA-256 | Secure Hash Algorithm 256-bit digest used in this course primarily for file-integrity verification. | NIST Secure Hash Standard |
| Sanitization | Removal, transformation, or destruction of sensitive or unintended information so that it cannot be reconstructed or misused. | NIST terminology context |
| De-identification | Removal or replacement of information that directly identifies a student or participant. | Internal course definition; privacy terminology context |

## Penetration-Testing Terms

| Term or abbreviation | Course definition | Reference authority |
|---|---|---|
| Penetration test / pentest | An authorized, scoped activity that uses adversary techniques to identify and demonstrate security weaknesses and impact. | Internal course definition; NIST terminology context |
| Attack | An authorized course action intended to exploit a weakness, abuse a relationship, capture authentication material, or demonstrate impact. | Internal course definition; MITRE ATT&CK context |
| Technique | A method used to achieve a technical objective. | MITRE ATT&CK context |
| Exploit | Code, input, or procedure that takes advantage of a vulnerability or weakness to produce an unauthorized effect within the approved exercise. | Internal course definition; NIST terminology context |
| Exploitation | Execution of an exploit or abuse of a weakness to produce a controlled security impact. | Internal course definition |
| Compromise | A demonstrated loss of intended confidentiality, integrity, authorization, or control over a system, account, service, or domain. | Internal course definition |
| Foothold | Initial authorized compromise that provides a position from which further enumeration or post-compromise activity can occur. | Internal course definition |
| Initial access | The first successful technique that establishes authorized compromise in the target environment. | MITRE ATT&CK context |
| Post-compromise | Authorized activity conducted after a foothold is established to enumerate, expand privileges, move laterally, access data, or demonstrate impact. | Internal course definition |
| Lateral movement | Movement from one compromised system or identity to another approved target within scope. | MITRE ATT&CK context |
| Privilege escalation | Gaining higher permissions than those available through the current compromised identity or process. | MITRE ATT&CK context |
| Persistence | A method intended to maintain compromise across time, session loss, or system change. In this course it is limited to expressly authorized, reversible demonstrations. | MITRE ATT&CK context |
| Denial of service (DoS) | Activity intended to degrade or prevent availability. It is excluded by default and requires written scenario-specific authorization. | NIST terminology context |
| Proof of concept (PoC) | Code or procedure used to demonstrate that a vulnerability or weakness can be exploited under controlled conditions. | Internal course definition |
| Exploitation framework | An approved platform that organizes exploit modules, payloads, sessions, and supporting actions. | Internal course definition |
| Autonomous offensive agent | A system that independently selects or chains offensive actions with limited direct human control. Restricted during Phase 1. | Internal course definition |

## Active Directory Terms

| Term or abbreviation                          | Course definition                                                                                                                                                                                                        | Reference authority                                             |
| --------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------- |
| Active Directory (AD)                         | Microsoft directory service used to centrally manage identities, computers, groups, policy, authentication relationships, and directory information in a Windows domain environment.                                     | Microsoft Learn                                                 |
| Active Directory Domain Services (AD DS)      | The Windows Server role that stores directory data and provides domain authentication and related directory services.                                                                                                    | Microsoft Learn                                                 |
| Forest                                        | The top-level Active Directory structure containing one or more domains that share schema and configuration; treated by this course as the primary AD administrative and security boundary.                              | Microsoft Learn                                                 |
| Domain                                        | An administrative, policy, naming, and replication partition within an Active Directory forest that contains directory objects and is served by domain controllers.                                                      | Microsoft Learn                                                 |
| Organizational unit (OU)                      | A directory container inside one domain used mainly to organize objects, scope Group Policy, and delegate administration.                                                                                                | Microsoft Learn                                                 |
| Domain controller (DC)                        | A Windows Server running AD DS that stores directory information, authenticates domain identities, and provides domain services.                                                                                         | Microsoft Learn                                                 |
| Domain account                                | An identity centrally managed in an Active Directory domain and commonly represented as `DOMAIN\user` or `user@domain`.                                                                                                  | Microsoft Learn; internal course clarification                  |
| Local account                                 | An identity managed by one computer and commonly represented as `COMPUTER\user`.                                                                                                                                         | Microsoft Learn; internal course clarification                  |
| Security principal                            | A user, computer, group, or other identity that can be authenticated or assigned permissions.                                                                                                                            | Microsoft Learn                                                 |
| Authentication                                | The process of validating or proving an identity; in the M05 mental model, answering “Who are you?”                                                                                                                      | Microsoft Learn; internal course clarification                  |
| Authorization                                 | The decision about what an authenticated identity is permitted to access or do.                                                                                                                                          | Microsoft Learn; internal course clarification                  |
| Access control list (ACL)                     | A list of access control entries associated with a securable object or resource.                                                                                                                                         | Microsoft Learn                                                 |
| Access control entry (ACE)                    | One entry in an ACL that applies an allowed, denied, or audited access rule to an identity or group.                                                                                                                     | Microsoft Learn                                                 |
| Group Policy                                  | Centralized Windows configuration applied through Group Policy Objects, commonly scoped through domains and organizational units.                                                                                        | Microsoft Learn                                                 |
| Trust                                         | An Active Directory relationship that may allow one domain or forest to accept authentication for identities from another; it does not grant resource access by itself.                                                  | Microsoft Learn; internal course clarification                  |
| Lightweight Directory Access Protocol (LDAP)  | Protocol used to query and manage directory information.                                                                                                                                                                 | IETF and Microsoft documentation                                |
| Kerberos                                      | Ticket-based authentication protocol used as the normal Active Directory domain authentication model where supported.                                                                                                    | IETF and Microsoft documentation                                |
| NTLM                                          | Legacy or fallback Microsoft challenge-response authentication family encountered in some Windows scenarios.                                                                                                             | Microsoft documentation                                         |
| LLMNR                                         | Link-Local Multicast Name Resolution, which may expose authentication attempts when name resolution fails.                                                                                                               | Microsoft documentation                                         |
| SMB relay                                     | Forwarding captured SMB authentication to another approved service or host to demonstrate impact where protections permit it.                                                                                            | Internal course definition; Microsoft protocol context          |
| BloodHound                                    | Graph-based analysis approach and tool ecosystem used to identify Active Directory relationships and attack paths.                                                                                                       | BloodHound project documentation                                |
| Kerberoasting                                 | Requesting service tickets for service accounts and attempting authorized offline recovery of their passwords.                                                                                                           | MITRE ATT&CK and Microsoft protocol context                     |
| Active Directory Certificate Services (AD CS) | Microsoft certificate-services role used in this course as part of the Active Directory identity-control model when issued certificates can support authentication.                                                      | Microsoft Learn; internal course clarification                  |
| Certificate authentication material           | A certificate, private key, PFX file, ticket, token, or related artifact that can support authentication and must be handled as sensitive course material.                                                               | Internal course definition                                      |
| ESC1                                          | Course shorthand for a controlled AD CS certificate-template escalation pattern where the template is authentication-capable, permits requester-supplied identity information, and is enrollable by the wrong requester. | AD CS research taxonomy; internal course clarification          |
| Patch-state exposure                          | A vulnerability-driven condition whose applicability depends on affected component, version, role, service exposure, prerequisite access, update state, mitigation, or hardening state.                                  | Internal course definition                                      |
| Backup Operators                              | Built-in Windows group whose backup-related rights may permit access to protected files where effective; in M09, the risk is backup-mediated exposure of domain-controller material, not equivalence to Domain Admin.    | Microsoft Learn; internal course clarification                  |
| DCSync                                        | Technique that abuses Active Directory replication-capable rights to request domain credential material from a domain controller.                                                                                        | MITRE ATT&CK and Microsoft DRSR context                         |
| KRBTGT                                        | Active Directory account whose key material protects Kerberos ticket-granting tickets; compromise of this material can support golden-ticket forgery.                                                                    | Microsoft documentation; Kerberos protocol context              |
| `NTDS.dit`                                    | Active Directory database file on a domain controller; exposure of the database plus required supporting material can expose domain credential material.                                                                 | Microsoft documentation                                         |
| Group Policy Preferences `cPassword`          | Legacy encrypted password material that may be recoverable from Group Policy Preferences data.                                                                                                                           | Microsoft documentation                                         |
| Golden Ticket                                 | A forged Kerberos ticket-granting ticket created using high-value domain cryptographic material.                                                                                                                         | MITRE ATT&CK and Microsoft protocol context                     |
| Silver Ticket                                 | A forged Kerberos service ticket created using key material for the account that owns the target service principal name.                                                                                                 | MITRE ATT&CK and Microsoft protocol context                     |
| Tier 0                                        | Course shorthand for Active Directory control-plane assets and rights, including DCs, KRBTGT, replication rights, privileged groups, and backup or service-account paths that can affect domain-wide identity control.   | Internal course definition; Microsoft AD security model context |
| Zerologon                                     | A vulnerability affecting the Netlogon secure channel that may enable domain compromise on designated vulnerable systems.                                                                                                | Microsoft and vendor advisory context                           |
| PrintNightmare                                | A family of Windows Print Spooler vulnerabilities that may enable privilege escalation or remote code execution on designated vulnerable systems.                                                                        | Microsoft advisory context                                      |

## Web Terms

| Term or abbreviation | Course definition | Reference authority |
|---|---|---|
| HTTP / HTTPS | Application protocols used to exchange web requests and responses; HTTPS protects transport with TLS. | IETF documentation |
| Intercepting proxy | Tool that captures, inspects, and modifies authorized web traffic between a client and application. | OWASP and tool documentation |
| SQL injection (SQLi) | Injection of database commands through application input handling. | OWASP |
| Cross-site scripting (XSS) | Injection of script content that executes in a user’s browser in the application context. | OWASP |
| Command injection | Injection of operating-system commands through vulnerable application functionality. | OWASP |
| Insecure file upload | File-upload behavior that permits unauthorized content, execution, or impact. | OWASP |
| XML external entity (XXE) injection | Abuse of XML external-entity processing to access data or produce unintended behavior. | OWASP |
| Insecure direct object reference (IDOR) | Authorization weakness that exposes an object through a user-controlled identifier without sufficient access checks. | OWASP |

## Framework Terms

| Term or abbreviation | Course definition | Reference authority |
|---|---|---|
| MITRE ATT&CK | Knowledge base used in this course as technical context for adversary tactics and techniques; no formal alignment or accreditation is claimed. | MITRE |
| Cyber Kill Chain | Conceptual model used to discuss stages of adversary activity and operational sequencing; no formal accreditation is claimed. | Lockheed Martin |

## Authoritative Reference Families

Definitions should be interpreted using the course meaning above. When additional technical detail is required, prefer the following source families:

- Microsoft Learn and Microsoft security advisories for Windows and Active Directory.
- NIST glossaries, publications, and standards for security, hashing, sanitization, and assessment terminology.
- MITRE ATT&CK for adversary tactics and techniques.
- OWASP for web-application vulnerability terminology.
- IETF standards for Internet protocols.
- Official project documentation for course-approved tools.
