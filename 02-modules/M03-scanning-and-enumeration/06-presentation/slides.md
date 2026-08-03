<!-- slide-id: title -->

# M03 — Scanning & Enumeration

From authorized scope to an evidence-supported service inventory

---

<!-- slide-id: authorization -->

## Authorization Comes First

- Approved source: bare-metal Kali host-only interface
- Approved network: `10.10.7.0/24`
- Approved targets: `.10`, `.20`, `.30`
- No public or external scanning
- Stop on unexpected hosts, routes, instability, data, or uncertainty

---

<!-- slide-id: objectives -->

## Learning Objectives

- Confirm scope and select an appropriate method
- Discover hosts and perform required TCP coverage
- Interpret states, services, versions, and uncertainty
- Perform focused unauthenticated enumeration
- Research and prioritize candidate vulnerabilities
- Troubleshoot, document, and hand results to M04

---

<!-- slide-id: scan-enum-boundary -->

## Scanning Is Not Enumeration

```text
Host responds
→ Port is exposed
→ Service is identified
→ Product/version is estimated
→ Service-specific details are collected
→ Candidate is researched
→ Evidence is handed forward
```

Exploitation is not part of M03.

---

<!-- slide-id: decision-model -->

## M03 Decision Model

```text
Authorization → Source path → Target expression → Discovery
→ TCP coverage → Service/version → Focused enumeration
→ Candidate research → Evidence → Prioritize → Stop or hand off
```

---

<!-- slide-id: target-notation -->

## Express the Target Correctly

| Need | Example |
|---|---|
| Single host | `10.10.7.20` |
| Several hosts | `10.10.7.10 10.10.7.20 10.10.7.30` |
| Network | `10.10.7.0/24` |
| Selected ports | `-p 21,22,25,80` |
| Complete TCP range | `-p-` |

Correct syntax does not replace authorization.

---

<!-- slide-id: host-discovery -->

## Host Discovery

- Local Ethernet discovery normally benefits from ARP
- `-sn`: discover hosts without port scanning
- `-Pn`: skip discovery and attempt the requested scan
- No response is an observation—not proof that no host exists
- Reconcile discovered systems with the approved target list

---

<!-- slide-id: tcp-coverage -->

## TCP Coverage Is a Decision

```text
Selected ports → common ports → complete TCP coverage
```

- Narrow scans answer narrow questions
- Complete scans can find unexpected high ports
- Start long scans early and preserve output
- Use focused service detection after ports are identified

---

<!-- slide-id: port-states -->

## Interpret the State in Context

| State | What the selected scan established |
|---|---|
| `open` | A service accepted or responded to the probe |
| `closed` | The host responded; no service accepted the probe |
| `filtered` | The scan could not reliably decide open or closed |
| `open|filtered` | Common UDP ambiguity when no decisive response arrives |

Record the scan type and `--reason` output.

---

<!-- slide-id: fingerprints -->

## Fingerprints Have Confidence Limits

- Service name may come from a port association
- `-sV` sends probes and matches responses
- Banners may be incomplete, customized, or misleading
- OS detection depends on response diversity and scan conditions
- Script output is another observation—not automatic proof

---

<!-- slide-id: focused-enumeration -->

## Focused Enumeration

```text
What is already known?
→ Why is follow-up justified?
→ Which safe tool or script fits?
→ What new detail appeared?
→ What remains unknown?
→ When must we stop?
```

---

<!-- slide-id: lab-targets -->

## LAB-02 Service Paths

| Target | Focus |
|---|---|
| Windows `.10` | RPC, SMB, RDP, WinRM, selected UDP |
| LinuxServices `.20` | FTP, SSH, SMTP, HTTP, filtered TCP/8080 |
| Kioptrix `.30` | Samba, Apache/mod_ssl, TLS, RPC, M04 handoff |

No credentials are required for M03 core activity.

---

<!-- slide-id: incomplete-results -->

## One Scan May Be Incomplete

```text
LinuxServices TCP/8080
Normal SYN      → filtered / no response
Approved SYN+URG→ open / SYN-ACK
```

The demonstration explains packet and firewall behavior. It does not authorize general evasion or arbitrary custom flags.

---

<!-- slide-id: candidates-not-proof -->

## Candidate Is Not Proof

```text
Observed fingerprint → exact search → candidate metadata
→ compare assumptions → record mismatch/unknowns → prioritize
```

Searchsploit or a scanner result is a lead. M04 revalidates before execution.

---

<!-- slide-id: evidence -->

## Minimum Sufficient Evidence

- Source, scope, objective, time
- Exact command and tool version
- Raw saved output
- Observation and interpretation
- Limitation or uncertainty
- Failed attempt and corrective action where material
- Candidate source and rationale
- Final state and M04 handoff

---

<!-- slide-id: troubleshooting -->

## Troubleshoot Systematically

```text
Authorization → Scope → Interface/route → Target → Discovery
→ Scan type → Privilege → Syntax → Protocol/port
→ Filter/service → Timing → Interpretation → Evidence → Final state
```

Do not broaden scope to “see if something works.”

---

<!-- slide-id: readiness -->

## M04 Readiness

- Kioptrix complete TCP and focused service evidence
- Samba exposure with exact-version limitation recorded
- Apache `1.3.20`, mod_ssl `2.8.4`, OpenSSL `0.9.6b`
- Candidate records for both approved M04 paths
- Fact, inference, and uncertainty separated
- No exploit execution in M03

---

<!-- slide-id: appendix-syn-connect -->

## Appendix — SYN and Connect

| SYN scan | Connect scan |
|---|---|
| Raw-packet method; normally requires privilege | Uses the operating system `connect()` call |
| Normal LAB-02 TCP method | Demonstrated fallback |
| State interpretation depends on responses | Completes a normal TCP connection when open |

Neither is taught as a stealth objective.

---

<!-- slide-id: appendix-udp -->

## Appendix — Selected UDP

- UDP has no TCP-style handshake
- An open service may not answer an empty probe
- Filtering can also produce no response
- Service/version probes may resolve some ambiguity
- Selected Windows ports take longer than comparable TCP checks

---

<!-- slide-id: appendix-nse -->

## Appendix — NSE Policy

- Select scripts by purpose and target service
- Review exact local script behavior
- Use the M03 allowlist
- Exclude brute, DoS, exploit, intrusive, fuzzer, malware, and broad category execution
- Treat output as evidence requiring interpretation

---

<!-- slide-id: appendix-timing -->

## Appendix — Speed Versus Completeness

Faster settings may reduce retries or wait time and can miss responses.

Use validated defaults or instructor-issued settings. Detailed rate and timeout tuning is reference material, not a normal readiness requirement.
