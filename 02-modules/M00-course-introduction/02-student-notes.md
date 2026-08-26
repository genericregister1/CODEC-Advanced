---
id: M00-STUDENT
title: M00 Student Notes
type: student-notes
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre, student]
export: include
last_reviewed: 2026-08-24
tags: [course-orientation, authorization, linux, networking, readiness, obsidian, evidence, cyber-kill-chain]
module: M00
module_objectives: [M00-LO-01, M00-LO-02, M00-LO-03, M00-LO-04, M00-LO-05, M00-LO-06, M00-LO-07, M00-LO-08]
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-24
---

# M00 Student Notes

> [!tip] How to use these notes
> Read the concept first, run the complete examples only in the instructor-approved context, and compare the output with your actual workstation state. Do not try to make your output look identical to the sample. Interface names, addresses, process identifiers, service state, and versions can differ.

> [!abstract] M00 in one sentence
> M00 establishes how you will work throughout CODEC Advanced: inside authorization, from a known source system, across a verified network path, with deliberate commands, clear interpretation, useful evidence, and a controlled final state.

## Module Purpose

CODEC Advanced develops practical penetration-testing capability for authorized military and government partner training. Technical knowledge is only one part of that capability. You must also know what you are permitted to do, which systems and paths are approved, how to stop safely, how to interpret Linux and network state, and how to preserve evidence that another qualified person can understand.

M00 is a full technical-baseline day. It revisits the Linux and networking skills used by later modules, verifies the student workstation and local laboratory environment, establishes note and evidence habits, and introduces the Cyber Kill Chain as a high-level methodology.

## Learning Objectives

By the end of M00, you should be able to:

1. explain the CODEC Advanced purpose, structure, Phase 1 and Phase 2 flow, expectations, and completion model;
2. apply authorization, scope, stop-work, evidence, cleanup, and final-state rules;
3. navigate and manage files through the Linux shell;
4. interpret users, groups, permissions, processes, jobs, services, packages, and command output;
5. identify and troubleshoot basic IPv4, interface, route, neighbor, socket, and DNS state;
6. verify that the assigned bare-metal Kali workstation and local VirtualBox environment are ready;
7. use Obsidian, Markdown, regional screenshots, and the course evidence workflow; and
8. explain the Cyber Kill Chain and relate later modules to its phases.

> [!info] M00 is formative
> M00 checks are readiness observations, not a numerical examination. References, course notes, and limited instructor support are expected. Safety-critical behavior and source/target/path verification must be demonstrated independently.

# 1. CODEC Advanced Course Orientation

## Course purpose

CODEC Advanced develops the technical knowledge, practical skills, professional judgment, and collaborative capability required to plan, conduct, adapt, and document authorized penetration testing across network, Windows, Active Directory, and web application environments.

The course supports partner-country resilience and personnel who may provide cyber effects or technical support to wider units and operations. TCOD is the permanent course owner.

## Target audience

The course is designed for military personnel working in IT, cyber, SOF, or related operational-support roles. Prior cybersecurity employment, Active Directory administration, or Windows administration is not required. Students arrive with mixed Linux and networking experience, so M00 refreshes the practical baseline needed for later activity.

## Phase 1

```text
Foundation → Demonstration → Guided practice → Referenced performance
→ Independent integration → M12 final practical
```

Phase 1 builds and individually integrates the technical foundation. It includes course operating discipline, information gathering, file transfers, scanning and enumeration, exploitation, Active Directory fundamentals and attacks, post-compromise activity, domain compromise, post-exploitation, and the M12 individual final practical.

## Phase 2

```text
Shared scenario → Syndicate planning → Coordinated operations
→ Adaptation → Evidence and reporting → Final handback and briefing
```

Phase 2 applies and adapts the foundation as a team in a shared operation. Students work in cadre-assigned syndicates on an approved range, coordinate with supporting exercise elements, manage shifts and handovers, adapt to changing conditions, and produce directed daily and final reporting.

> [!note] Individual foundation, team application
> Phase 1 is not “unimportant practice,” and Phase 2 is not unrestricted activity. Phase 1 creates the individual capability that Phase 2 combines under shared scope, coordination, evidence, and reporting requirements.

## Module progression

| Module | Capability |
|---|---|
| M00 | Course introduction and technical baseline |
| M01 | Information gathering |
| M02 | File transfers |
| M03 | Scanning and enumeration |
| M04 | Exploitation basics |
| M05 | Active Directory overview |
| M06 | Active Directory initial attack vectors |
| M07 | Active Directory post-compromise enumeration |
| M08 | Active Directory post-compromise attacks |
| M09 | Active Directory domain compromise |
| M10 | Additional Active Directory attacks |
| M11 | Post exploitation |
| M12 | Active Directory full mission profile final practical |
| M13 | Web application enumeration during Phase 2 |
| M14 | Common web vulnerability validation during Phase 2 |

## Student expectations

Students are expected to:

- attend at least 90% of scheduled course activity unless an exception is approved;
- attend and meaningfully participate in M12 and Phase 2;
- work only inside authorization and scope;
- use the assigned workstation, targets, accounts, and network paths;
- ask when uncertain rather than guessing through a safety boundary;
- maintain usable notes and evidence;
- record material assistance, limitations, and failures;
- preserve sensitive course data; and
- complete cleanup, reset, logout, and handback tasks.

## Instructor expectations

Instructors establish context, explain safe operating models, demonstrate validated workflows, observe practical work, provide immediate feedback, identify remediation, manage infrastructure and stop-work decisions, and distinguish student performance from infrastructure failure.

## Assessment and completion

The course uses qualitative observation rather than numerical grades. Course completion depends on the complete pattern of:

- attendance and participation;
- safe conduct and policy compliance;
- methodology and technical performance;
- required evidence and reporting;
- M12 performance;
- Phase 2 contribution;
- remediation; and
- cadre judgment.

> [!question]- Orientation checkpoint
> - What is the main difference between Phase 1 and Phase 2?
> - Why is M00 a technical-baseline day rather than only an administrative briefing?
> - Which module is the Phase 1 individual final practical?
> - Does one M00 mistake automatically determine course completion?

# 2. Course Environment and Access Model

Every course run must provide a completed cohort environment brief. It explains actual services, addresses, accounts, access methods, scope, support contacts, and approved paths. The diagram below is a general model, not the detailed cohort topology.

```text
                    Approved Internet
                research and course services
                           ▲
                           │ approved interface/path
                           │
Internal classroom ◀── Bare-metal Kali workstation ──▶ Phase 2 access path
services                  │                              when authorized
                          │ VirtualBox host-only path
                          ▼
                 Isolated vulnerable lab VMs
```

## Environment components

| Component | Purpose | Key rule |
|---|---|---|
| Classroom | Instruction, discussion, demonstrations, support | Hosting-organization dependent |
| Bare-metal Kali workstation | Student source system / attack host | Administrative capability is not blanket authorization |
| Internal services | Approved classroom platforms, file shares, collaboration, or submission services | Use only supplied access methods |
| Internet access | Approved research and ordinary course access | Never use public systems as test targets |
| Local laboratories | Isolated intentionally vulnerable VMs | Follow the specific lab guide and host-only isolation |
| Phase 2 range | Shared scenario environment | Use only after briefing, assigned access, and rules of engagement |

## Source system, target, and path

- **Source system:** the approved workstation or host from which an activity originates.
- **Attack host / attack machine / attack box:** the approved source system used for authorized assessment activity. In this course, this is normally the assigned bare-metal Kali workstation.
- **Target:** the approved system, service, account, application, or object against which the assigned activity is conducted.
- **Network path:** the interface, route, gateway, and intermediate environment used to reach the destination.

> [!warning] Names are not proof
> An interface named `eth0`, `wlan0`, or `vboxnet0` does not prove its role. Confirm the address, route, destination, and cohort environment brief.

## General access questions

Before using a service or system, answer:

1. What is this system or service?
2. Who owns or operates it?
3. How am I expected to access it?
4. Which account or credential is approved?
5. Which source system and interface should I use?
6. What activity is permitted?
7. What data may be stored or exported?
8. Who supports it when it fails?
9. What condition requires stop-work?

# 3. Authorization, Scope, and Stop-Work

## Authorization first

Authorization defines who permits the activity, what systems and data are included, what techniques are allowed, when the activity may occur, and what reporting and cleanup are required.

Scope is more than a list of IP addresses. It can include:

- source systems;
- target systems and services;
- accounts and credentials;
- network interfaces and paths;
- tools and techniques;
- time windows;
- data-handling restrictions;
- prohibited actions;
- service-health constraints; and
- final-state requirements.

> [!danger] Authorized use only
> Use course commands and techniques only on assigned systems, services, accounts, applications, and network paths. Public availability does not create authorization.

## Pre-action verification

Use this check before a command that contacts or changes a system:

```text
Authorization → Source → Target → Path → Action → Expected effect
```

Ask:

- Is the activity approved now?
- Am I on the assigned source system?
- Is the target exactly the assigned target?
- Which interface and route will be used?
- Is this command read-only or state-changing?
- What result do I expect?
- What is the stop condition?
- What final state is required?

## Stop-work model

```text
Stop → Preserve context → Avoid further change → Notify cadre
→ Follow instructor direction
```

You may raise your hand, verbally say “stop-work,” or contact the assigned student-facing instructor. The course environment is informal, but the stop-work decision is serious.

> [!tip] Uncertainty is a valid stop condition
> You do not need proof that something is wrong. When scope, source, target, route, data, system behavior, or the next state-changing action is unclear, stop and ask.

## Common stop conditions

Stop and notify cadre when:

- the source or target differs from the approved assignment;
- the selected route uses an unintended interface;
- an isolated target appears bridged, NAT-connected, or Internet-accessible unexpectedly;
- an unexpected system responds;
- target behavior, traffic, or service health differs materially from the baseline;
- unexpected credentials, PII, malware, or non-exercise data appear;
- a command would require unapproved reconfiguration;
- a persistent change is created unexpectedly;
- repeated attempts create instability; or
- you are uncertain about authorization or the next action.

## Unexpected data

For unexpected credentials, PII, malware, or non-exercise data:

```text
Stop → Do not open or copy further → Preserve context → Notify cadre
```

Do not investigate the material simply because it is visible.

## M00-specific prohibited changes

Do not perform these actions without instructor approval:

- `sudo apt full-upgrade`;
- VPN changes;
- VirtualBox network creation or modification;
- workstation reconfiguration;
- firewall changes;
- partitioning or formatting;
- kernel, module, or bootloader changes;
- user or group creation;
- persistent shell-profile changes;
- target adapter changes; or
- snapshot creation, deletion, or renaming.

> [!note] Root is capability, not permission
> Local administrator or root access means the workstation technically allows a change. It does not mean the course authorizes that change.

## Cleanup and final state

M00 cleanup includes:

- remove disposable practice files outside the preserved evidence workspace;
- stop user-owned temporary processes and listeners;
- stop any instructor-created temporary service as directed;
- remove temporary addresses or routes only when the instructor created them for the exercise;
- leave VirtualBox networks and snapshots unchanged;
- shut down or restore the designated VM as directed; and
- preserve the readiness record and evidence example.

# 4. Linux Foundations

## What Linux is

Linux is the kernel used by many operating-system distributions. Kali Linux combines the Linux kernel, Debian-based package management, desktop components, command-line tools, and security-testing applications into a distribution designed for professional security work.

Compared with a typical Windows workflow:

- Linux is strongly command-line oriented;
- the filesystem starts at `/` rather than drive letters;
- paths and filenames are case-sensitive;
- permissions are expressed through owner, group, and other classes;
- many administrative and service tasks use text configuration and command-line tools; and
- output from one command is commonly passed to another command.

## Terminal, shell, prompt, and command

- **Terminal:** the window or application displaying a command-line session.
- **Shell:** the program interpreting commands, such as Bash or Zsh.
- **Prompt:** the text indicating that the shell is ready.
- **Command:** a program, shell built-in, function, alias, or script invoked through the shell.

Inspect the current shell:

```bash
printf '%s\n' "$SHELL"
ps -p $$ -o pid,comm,args
```

Example:

```text
/usr/bin/zsh
    PID COMMAND         COMMAND
  14682 zsh             zsh
```

## Command structure

```text
command [options] [arguments]
```

Example:

```bash
ls -lah ~/course-workspace
```

- `ls` is the command.
- `-l`, `-a`, and `-h` are options combined into `-lah`.
- `~/course-workspace` is an argument.

> [!tip] Read the command before pressing Enter
> Identify the command, options, source path, destination path, target, and expected effect. This is especially important for `sudo`, `rm`, `mv`, redirection, and commands that contact a remote system.

## Identity and location

```bash
whoami
id
groups
pwd
```

Example:

```text
$ whoami
student

$ id
uid=1000(student) gid=1000(student) groups=1000(student),27(sudo)

$ pwd
/home/student
```

## Filesystem hierarchy

Common locations:

| Path | Typical purpose |
|---|---|
| `/` | Filesystem root |
| `/home` | User home directories |
| `/root` | Root user home directory |
| `/etc` | System and application configuration |
| `/var` | Variable data such as logs, caches, and service state |
| `/tmp` | Temporary data; do not assume long-term retention |
| `/usr` | User-space programs, libraries, and shared data |
| `/opt` | Optional or locally installed software |
| `/dev` | Device interfaces |
| `/proc` | Process and kernel information |
| `/run` | Runtime state |

## Paths

- Absolute path: starts at `/`.
- Relative path: interpreted from the current directory.
- `.`: current directory.
- `..`: parent directory.
- `~`: current user’s home directory.

```bash
cd /etc
pwd
cd ../var/log
pwd
cd ~
pwd
```

## Navigation and listing

```bash
ls
ls -l
ls -la
ls -lah
cd /path/to/directory
cd ..
cd -
pwd
```

`cd -` returns to the previous directory.

## Create the M00 workspace

Use the path supplied by the instructor. A local practice structure may be created as follows:

```bash
mkdir -p ~/course-workspace/M00/{linux-practice,output,temporary}
cd ~/course-workspace/M00/linux-practice
pwd
```

`mkdir -p` creates missing parent directories and does not fail when an existing directory is already present.

## Create and inspect files

```bash
touch briefing.txt
printf '%s\n' 'CODEC Advanced M00 Linux practice' > briefing.txt
file briefing.txt
stat briefing.txt
cat briefing.txt
```

`>` replaces the destination file. `>>` appends.

```bash
printf '%s\n' 'Second line' >> briefing.txt
cat briefing.txt
```

> [!warning] Redirection can overwrite evidence
> Before using `>`, confirm the destination. Prefer a new file, tool-native append behavior, or `tee -a` when preserving earlier content is required.

## View text

```bash
cat briefing.txt
less briefing.txt
head -n 5 briefing.txt
tail -n 5 briefing.txt
```

Useful `less` keys:

| Key | Action |
|---|---|
| Space | Next page |
| `b` | Previous page |
| `/text` | Search forward |
| `n` | Next match |
| `q` | Quit |

## Edit text with Nano

```bash
nano briefing.txt
```

Common Nano shortcuts:

| Shortcut | Action |
|---|---|
| `Ctrl+O` | Write/save |
| Enter | Confirm filename |
| `Ctrl+X` | Exit |
| `Ctrl+W` | Search |
| `Ctrl+K` | Cut line |
| `Ctrl+U` | Paste line |

## Vim survival

You are not required to become a Vim user in M00. You should be able to recover when a command opens Vim unexpectedly.

| Action | Keys |
|---|---|
| Enter insert mode | `i` |
| Return to normal mode | `Esc` |
| Save and quit | `:wq` then Enter |
| Quit without saving | `:q!` then Enter |
| Save without quitting | `:w` then Enter |

> [!example] Vim joke
> “I used Vim for three years. Then I finally learned how to exit it.”

## Copy, move, and remove

```bash
cp briefing.txt briefing-copy.txt
mkdir archive
mv briefing-copy.txt archive/
mv briefing.txt orientation.txt
ls -lah
ls -lah archive/
```

Remove only inside the disposable practice directory:

```bash
rm archive/briefing-copy.txt
rmdir archive
```

Remove a non-empty disposable directory only after verifying it:

```bash
pwd
find temporary -maxdepth 2 -print
rm -r temporary
```

> [!danger] Verify before recursive removal
> Never copy a destructive wildcard or recursive removal command without understanding the path. In M00, use `rm -r` only in the designated disposable workspace.

## Find files

```bash
find ~/course-workspace/M00 -type f -name '*.txt' -print
find . -maxdepth 2 -type f -size +0c -print
```

## Ownership and permissions

List detailed file state:

```bash
ls -l orientation.txt
stat orientation.txt
```

Example:

```text
-rw-r----- 1 student student 52 Aug  3 10:20 orientation.txt
```

Interpretation:

```text
-  rw-  r--  ---
│   │    │    └─ others
│   │    └────── group
│   └─────────── owner
└─────────────── file type
```

Permission values:

| Permission | Symbol | Octal value |
|---|---|---:|
| Read | `r` | 4 |
| Write | `w` | 2 |
| Execute | `x` | 1 |

Examples:

| Mode | Meaning |
|---|---|
| `644` | owner read/write; group and others read |
| `640` | owner read/write; group read; others none |
| `750` | owner all; group read/execute; others none |
| `700` | owner all; no group/other access |

Practice:

```bash
chmod 640 orientation.txt
ls -l orientation.txt
chmod u+x orientation.txt
ls -l orientation.txt
chmod 640 orientation.txt
```

Change ownership only when directed:

```bash
sudo chown student:student orientation.txt
```

Do not change ownership or permissions merely to suppress an error. Determine why the access decision exists.

### Special bits

SUID, SGID, and the sticky bit are introduced for recognition, not assessed in M00.

```bash
ls -ld /tmp
```

A typical `/tmp` mode ends in `t`, indicating the sticky bit.

## Elevated privileges

Use `sudo` for one approved command rather than opening a persistent root shell.

```bash
sudo -v
sudo command --approved-options
```

Before elevation:

1. read the command;
2. confirm why elevated access is required;
3. confirm source and destination paths;
4. identify what changes;
5. know the final state; and
6. stop if the command exceeds the assignment.

## Processes

```bash
ps
ps aux | less
pgrep -a xfce4-terminal
```

A process identifier, or PID, identifies a running process instance.

## Shell jobs

Start a harmless background process:

```bash
sleep 300 &
jobs -l
```

Bring it to the foreground and suspend it:

```bash
fg %1
```

Press `Ctrl+Z`, then:

```bash
jobs -l
bg %1
jobs -l
kill %1
jobs -l
```

Use `Ctrl+C` to interrupt a foreground command when appropriate.

## Services and logs

Inspect service state:

```bash
systemctl is-active ssh
systemctl is-enabled ssh
systemctl status ssh --no-pager
```

Inspect logs:

```bash
journalctl -u ssh --no-pager -n 20
journalctl -p warning --since '30 minutes ago' --no-pager
```

The instructor may demonstrate an approved service start or restart. Students do not change service state in M00.

> [!note] Process, job, and service are different
> A process is a running program instance. A shell job is a process or pipeline managed by your current shell. A service is normally managed by the system service manager and may continue independently of your terminal.

## Command discovery and help

```bash
command -v ip
type cd
type ls
which python3
whereis ssh
man ip
apropos 'network route'
ip --help
```

- `command -v` is a reliable shell-level availability check.
- `type` explains whether a name is a built-in, alias, function, or external command.
- `man` provides the installed manual.
- `apropos` searches manual-page descriptions.

## Environment variables

```bash
COURSE_MODULE=M00
printf '%s\n' "$COURSE_MODULE"
export COURSE_MODULE
printenv COURSE_MODULE
printf '%s\n' "$PATH"
```

The variable is temporary for the current shell and child processes. M00 does not modify shell startup files.

## Quoting

```bash
name='student'
printf '%s\n' '$name'
printf '%s\n' "$name"
printf '%s\n' "Course user: $name"
```

Expected:

```text
$name
student
Course user: student
```

Single quotes preserve literal text. Double quotes allow variable expansion while preserving spaces as one argument.

## Pipes and redirection

A pipe passes standard output from one command to standard input of another:

```bash
printf '%s\n' alpha beta alpha gamma | sort | uniq -c
```

Redirect output:

```bash
printf '%s\n' 'readiness check' > result.txt
printf '%s\n' 'second result' >> result.txt
```

Capture output and errors while displaying them:

```bash
command 2>&1 | tee ../output/command-output.txt
```

- `1` is standard output.
- `2` is standard error.
- `2>&1` sends standard error to the same destination as standard output.
- `tee` displays and saves the stream.

## Text processing

Copy the practice file into the workspace, then use:

```bash
grep 'state=ready' linux-text-processing-practice.txt
grep 'state=ready' linux-text-processing-practice.txt | wc -l
grep 'state=ready' linux-text-processing-practice.txt \
  | cut -d' ' -f4 \
  | sort \
  | uniq -c
```

Save the result:

```bash
grep 'state=ready' linux-text-processing-practice.txt \
  | cut -d' ' -f4 \
  | sort \
  | uniq -c \
  | tee ../output/ready-services.txt
```

## Package management

Inspect package metadata:

```bash
apt search '^cowsay$'
apt show cowsay
apt-cache policy cowsay
dpkg -l cowsay
```

With instructor approval, refresh package metadata and install the harmless practice package:

```bash
sudo apt update
sudo apt install cowsay
```

Run it. The binary may be in `/usr/games` depending on the environment:

```bash
command -v cowsay || ls -l /usr/games/cowsay
/usr/games/cowsay 'M00 ready'
```

Do not run `sudo apt full-upgrade`.

> [!warning] `apt update` is not an upgrade
> `apt update` refreshes package metadata. It does not install all available system upgrades. M00 permits it only for the approved `cowsay` exercise.

## Linux troubleshooting sequence

```text
Read the error
→ Confirm identity and current directory
→ Confirm path and file existence
→ Inspect permissions and ownership
→ Confirm command availability
→ Inspect process or service state
→ Review relevant logs
→ Change one variable at a time
→ Record the result
→ Escalate before changing the workstation baseline
```

> [!question]- Linux readiness checkpoint
> - Can you create, edit, copy, move, and safely remove a file?
> - Can you interpret `rwxr-x---` and convert it to octal?
> - Can you manage a user-owned background job?
> - Can you inspect a service and its logs without changing the service?
> - Can you explain a pipeline and preserve its output with `tee`?
> - Can you use help instead of guessing command syntax?

# 5. Networking Foundations

## Basic model

A network action depends on several layers of state:

```text
Interface → Address → Route → Neighbor → Host reachability
→ Port reachability → Name resolution → Application response
→ Authentication or application operation
```

Skipping directly to the application can hide the actual failure.

## IPv4 address and prefix

An IPv4 address contains 32 bits, commonly written as four decimal octets:

```text
192.168.56.10
```

CIDR notation specifies how many bits identify the network:

```text
192.168.56.10/24
```

`/24` commonly corresponds to:

```text
255.255.255.0
```

For `192.168.56.10/24`:

| Item | Value |
|---|---|
| Network | `192.168.56.0` |
| Host address | `192.168.56.10` |
| Broadcast | `192.168.56.255` |
| Common usable range | `192.168.56.1`–`192.168.56.254` |

Use a tool rather than manual binary arithmetic when permitted:

```bash
ipcalc 192.168.56.10/24
```

> [!warning] Do not apply “same first three numbers” universally
> That shortcut happens to match a `/24`. Other prefixes use different boundaries.

## Local and remote networks

A destination is local when the source considers it part of a directly connected network. A remote destination requires a gateway or another route.

The actual decision comes from the routing table and prefix matching, not from physical distance.

## Interfaces and link state

```bash
ip -brief link
ip link
```

Example:

```text
lo               UNKNOWN        00:00:00:00:00:00
wlan0            UP             2c:fd:a1:11:22:33
vboxnet0         UP             0a:00:27:00:00:00
```

- `UP` indicates administrative/link state as reported by the interface.
- The hexadecimal value is a MAC address.
- `lo` is the loopback interface.

## Addresses

```bash
ip -brief address
ip address
ip a
```

Example:

```text
lo        UNKNOWN  127.0.0.1/8 ::1/128
wlan0     UP       192.0.2.25/24 2001:db8:100::25/64
vboxnet0  UP       10.10.7.1/24
```

Documentation addresses are used in examples. Your cohort addresses will differ.

## ARP and neighbor state

For IPv4 local communication, Address Resolution Protocol associates a local IPv4 address with a link-layer address. Linux displays neighbor state with:

```bash
ip neigh
ip neigh show dev vboxnet0
```

Observe state before and after contacting an approved local target:

```bash
ip neigh show dev <LAB_INTERFACE>
ping -c 1 <APPROVED_LOCAL_TARGET>
ip neigh show dev <LAB_INTERFACE>
```

Common states include `REACHABLE`, `STALE`, `DELAY`, `PROBE`, `INCOMPLETE`, and `FAILED`.

> [!example] Neighbor failure
> A local route can exist while neighbor resolution fails. That does not prove the target port is closed. It indicates the failure occurs before TCP or UDP service testing.

## Routing

Inspect routes:

```bash
ip route
```

Example:

```text
10.10.7.0/24 dev vboxnet0 proto kernel scope link src 10.10.7.1
192.0.2.0/24 dev wlan0 proto kernel scope link src 192.0.2.25
default via 192.0.2.1 dev wlan0
```

- Connected route: destination network is directly reachable through an interface.
- Default route: used when no more-specific route matches.
- Gateway: next router for a remote destination.

Ask Linux which route it will select:

```bash
ip route get <APPROVED_TARGET_IP>
```

Example:

```text
10.10.7.20 dev vboxnet0 src 10.10.7.1 uid 1000
```

> [!tip] Use `ip route get` on multi-interface Kali systems
> The default route alone does not show the path for every destination. A more-specific host-only route should normally win for the isolated lab network.

## TCP and UDP

### TCP

TCP is connection-oriented. A client normally performs a handshake with a listening service before exchanging a reliable ordered byte stream.

### UDP

UDP sends datagrams without a TCP-style connection handshake. Lack of response does not reliably prove that a UDP service is absent.

## Ports and services

A port identifies a transport-layer endpoint. A service may listen on a conventional port, another port, multiple ports, or no network port.

Core recognition:

| Port | Protocol/use |
|---:|---|
| 20/21 TCP | FTP data/control |
| 22 TCP | SSH |
| 53 TCP/UDP | DNS |
| 80 TCP | HTTP |
| 443 TCP | HTTPS |
| 445 TCP | SMB |
| 3389 TCP | RDP |

Preview-only:

| Port | Protocol/use |
|---:|---|
| 88 TCP/UDP | Kerberos |
| 389 TCP/UDP | LDAP |
| 636 TCP | LDAPS |
| 5985 TCP | WinRM over HTTP |
| 5986 TCP | WinRM over HTTPS |

## Listening and established sockets

```bash
ss -lntup
ss -tnp
ss -uan
```

Option memory aid:

- `-l`: listening;
- `-n`: numeric values;
- `-t`: TCP;
- `-u`: UDP;
- `-p`: process details when permitted;
- `-a`: all sockets.

Example:

```text
Netid State  Local Address:Port  Peer Address:Port Process
udp   UNCONN 127.0.0.1:53        0.0.0.0:*
tcp   LISTEN 127.0.0.1:8080      0.0.0.0:*     users:(("java",pid=4242,fd=52))
tcp   ESTAB  192.0.2.25:52614    93.184.216.34:443 users:(("firefox",pid=3100,fd=88))
```

A listener bound to `127.0.0.1` is local to the workstation. A listener on `0.0.0.0` can accept on available IPv4 interfaces subject to firewall and application behavior.

## Host reachability

```bash
ping -c 4 <APPROVED_TARGET_IP>
```

Interpret:

- replies can show ICMP reachability and round-trip timing;
- no replies can mean host down, route failure, filtering, ICMP disabled, or another issue;
- successful ping does not prove a service is listening or healthy.

## Path testing

Use whichever approved tool is installed:

```bash
tracepath <APPROVED_INTERNET_DESTINATION>
traceroute <APPROVED_INTERNET_DESTINATION>
```

Each hop may respond, filter, rate-limit, or remain hidden. A missing hop response does not automatically prove the path ends there.

## Port reachability without scanning

Test one instructor-specified TCP port:

```bash
nc -vz <APPROVED_TARGET_IP> <APPROVED_PORT>
```

Or test an HTTP endpoint:

```bash
curl -I http://<APPROVED_HOST_OR_IP>:<PORT>/
```

Validate the installed `nc` options before delivery. M00 does not use broad port ranges or scanning methodology.

## DNS and hostname resolution

Resolution can involve:

- `/etc/hosts`;
- resolver configuration;
- local caching;
- DNS server queries; and
- application-specific behavior.

Inspect:

```bash
cat /etc/hosts
cat /etc/resolv.conf
getent hosts <APPROVED_HOSTNAME>
dig <APPROVED_HOSTNAME> A
dig -x <APPROVED_IP>
host <APPROVED_HOSTNAME>
nslookup <APPROVED_HOSTNAME>
resolvectl status
```

`resolvectl` may not be available or may not own resolution on every Kali build. Use the tools present on the cohort image.

## Service availability is layered

| Observation | What is established | What is not established |
|---|---|---|
| Ping succeeds | ICMP response/reachability | Port or application health |
| TCP connection refused | Host/path may be reachable; no listener accepted that port | Entire host is down |
| TCP connects | Port and service endpoint accepted connection | Correct application behavior or authentication |
| HTTP returns error | Web service responded | Requested function succeeds |
| Authentication rejected | Service and authentication exchange occurred | Credentials are correct |
| Direct IP works; name fails | Network/application path by IP works | DNS/hostname path works |
| Route exists | Kernel has a route decision | Target is reachable or service available |

## Networking troubleshooting sequence

1. Confirm authorization and target.
2. Inspect interface link state.
3. Inspect the source address and prefix.
4. Inspect connected and default routes.
5. Use `ip route get` for the exact target.
6. For a local destination, inspect neighbor state.
7. Test limited host reachability when appropriate.
8. Test the single specified port or application.
9. Test name resolution separately.
10. Interpret the last confirmed layer.
11. Change one variable at a time.
12. Stop before unapproved reconfiguration.

> [!question]- Networking readiness checkpoint
> - Can you identify the Internet-facing and lab-facing interfaces without relying only on their names?
> - Can you explain an IPv4 address and prefix?
> - Can you identify the selected route to an approved target?
> - Can you distinguish neighbor failure, ping failure, port failure, DNS failure, application failure, and authentication failure?
> - Can you inspect listening and established sockets?

# 6. Workstation and Laboratory Readiness

## Bare-metal Kali baseline

The cohort build manifest is authoritative. Kali 2026.2 is the current repository reference baseline, but students compare the installed workstation with the approved cohort manifest rather than changing it to match public documentation.

Inspect the operating-system version:

```bash
cat /etc/os-release
uname -a
```

Record the exact observed value in the readiness record.

## Storage

```bash
df -h /
df -h "$HOME"
```

The M00 readiness threshold is at least 20% free storage. Stop and notify cadre when the threshold is not met. Do not delete unknown system or course files to create space.

## Required applications

Confirm:

- terminal and shell;
- VirtualBox GUI;
- Firefox ESR;
- Burp Suite startup;
- Obsidian;
- Git;
- Python 3;
- common networking tools;
- classroom/internal service access; and
- presentation access.

Example availability checks:

```bash
command -v git
python3 --version
command -v ip
command -v ss
command -v dig
command -v curl
```

VirtualBox readiness uses the GUI in M00. Do not use CLI commands to change inventory or configuration.

## Browser readiness

Confirm that Firefox ESR:

- starts normally;
- uses the approved downloads directory;
- matches the cohort proxy state;
- matches the approved certificate state;
- contains only approved extensions; and
- does not store course credentials unless directed.

## Burp Suite readiness

M00 confirms only that Burp Suite starts. Detailed proxy listener, browser integration, certificate, Repeater, and interception workflows belong to later modules.

## Obsidian readiness

Students receive a prebuilt vault with core functionality and a small set of approved templates. Essential work must not depend on community plugins.

Confirm:

- the vault opens;
- the M00 note can be created;
- attachments save under the approved vault structure;
- readiness and evidence templates are present; and
- the vault is stored in the approved course workspace.

## VirtualBox inventory

Through the GUI, verify:

- all four lab packages;
- exact delivered VM names;
- no unexpected running VMs;
- adapter modes;
- expected host-only or internal network assignment;
- snapshot presence; and
- successful startup of one designated low-risk VM.

Do not create or change networks.

## VirtualBox network modes

### Host-only Adapter

The host and selected guests communicate on a local isolated segment. This is used to keep intentionally vulnerable targets away from external networks while allowing the bare-metal Kali host to reach them.

### Internal Network

Only VMs attached to the same named internal network communicate. The host does not automatically participate.

### NAT

The guest can normally initiate outbound connectivity through the host’s NAT function. This may expose a vulnerable target to external services and is used only when the lab explicitly requires it.

### Bridged Adapter

The guest connects through a physical host interface and appears on the external network. An unexpected bridged adapter on a vulnerable target is a stop-work condition.

> [!danger] Do not “fix” an isolated target by adding Internet access
> If a vulnerable VM cannot reach the Internet, that may be the intended safe state. Never add NAT or bridged connectivity without explicit instructor direction.

## Snapshot awareness

Students may:

- view snapshot names; and
- restore a snapshot only when directed.

Students may not create, delete, or rename snapshots unless specifically assigned.

## Readiness failure

When an application, VM, network, or service is missing:

```text
Stop → Record the blocker → Notify cadre
→ Backend/range repair or chief-instructor fallback
```

Do not independently import, reinstall, or reconfigure the platform baseline.

# 7. Obsidian and Markdown Workflow

## Recommended workspace

The actual root is supplied by the hosting organization:

```text
<COURSE_WORKSPACE>/
├── notes/
│   ├── day-01/
│   └── modules/
├── evidence/
│   ├── output/
│   ├── screenshots/
│   └── reports/
├── downloads/
├── temporary/
└── templates/
```

Organize evidence by module or lab first, then use timestamped artifact names.

M00 note name:

```text
M00-course-introduction.md
```

## Headings

```markdown
# Main title
## Major section
### Subsection
```

Use one clear top-level title and a logical hierarchy.

## Lists

```markdown
- Unordered item
- Another item

1. First step
2. Second step
```

## Checkboxes

```markdown
- [ ] Not complete
- [x] Complete
```

## Code blocks

````markdown
```bash
ip route
```
````

Use a language identifier such as `bash`, `text`, `powershell`, `python`, or `yaml` where appropriate.

## Internal links

Obsidian Wikilink:

```markdown
[[M00-course-introduction]]
```

Link with readable label:

```markdown
[[M00-course-introduction|M00 notes]]
```

External Markdown link:

```markdown
[Official documentation](https://example.org/)
```

## Images

```markdown
![[03-08-2026_14-25_kali-local_xfce4-screenshooter_virtualbox-state.png]]
```

Preserve the source context in surrounding text. An image with no explanation is incomplete evidence.

## Callouts

```markdown
> [!note] Supporting context
> Additional information.

> [!warning] Important limitation
> Explain the risk or boundary.

> [!question]- Collapsible checkpoint
> - Question one
> - Question two
```

Callouts help separate warnings, supporting information, examples, and questions from the main content. Do not place every paragraph in a callout.

## Chronological and reproducible notes

A useful activity record answers:

- What was the objective?
- What was the known starting state?
- What exact action was taken?
- What output or state was observed?
- What did that observation mean?
- What failed and why did it matter?
- What changed next?
- What limitation remained?
- What was the final state?

Record material failed attempts. Do not record every typing mistake.

> [!example] Reproducible note entry
> **14:25 +02:00 — Route verification**
>
> Command:
>
> ```bash
> ip route get 10.10.7.20
> ```
>
> Observation: Linux selected the host-only interface and source address documented for the local lab path.
>
> Interpretation: The current route remains inside the approved local laboratory network.
>
> Result: Route verification complete; target interaction may proceed under the assigned activity.

# 8. Kali Screenshot Workflow

M00 uses Kali/XFCE `xfce4-screenshooter` for screenshots.

## Regional capture

Open the graphical interface or run:

```bash
xfce4-screenshooter -r
```

This allows rectangular region selection, followed by a choice such as save or copy.

Copy a selected region directly to the clipboard:

```bash
xfce4-screenshooter -r -c
```

Save a selected region to an existing folder:

```bash
xfce4-screenshooter -r -s "$HOME/course-workspace/M00/evidence/screenshots"
```

The exact shortcut setup is confirmed on the cohort image. Configure Print Screen to launch regional selection:

```text
xfce4-screenshooter -r
```

## Required preferences

- capture a region, not the whole screen by default;
- save locally or copy to clipboard as appropriate;
- do not use automatic external upload;
- include the cursor only when relevant;
- avoid personal information;
- use the approved evidence path; and
- use PNG for text-heavy screenshots.

## Annotation

Annotate only a copy and only when it improves understanding. Preserve the original when evidentiary integrity matters.

> [!warning] Avoid screenshot accumulation
> A screenshot of every terminal command produces large, unsearchable evidence with poor traceability. Prefer copied text or saved command output when exact values are available.

# 9. Evidence and Reporting Workflow

## Minimum sufficient evidence

Useful evidence is:

- relevant;
- attributable;
- exact;
- understandable in context;
- sufficient to support the result;
- limited to what is authorized and necessary; and
- connected to the activity and final state.

## Evidence filename

```text
DD-MM-YYYY_HH-mm_<SOURCE>_<TARGET>_<TOOL>_<PURPOSE>.<EXT>
```

Example:

```text
03-08-2026_14-25_kali-local_ip_route-readiness.txt
```

Use `HH-mm` rather than a colon because colons are not portable in filenames.

## Evidence fields

Record:

- student or team identifier;
- module/activity;
- date and local time with timezone offset when practical;
- source system and relevant interface;
- approved target or local context;
- objective;
- exact command or action;
- relevant output or raw-output reference;
- observation;
- hypothesis where relevant;
- interpretation;
- result;
- limitation or uncertainty;
- corrective action or next step;
- material assistance where relevant; and
- cleanup/reset/final-state confirmation when required.

## Capture terminal output

```bash
command 2>&1 | tee output-file.txt
```

Use a tool’s native output option when it better preserves structure.

In a report, irrelevant portions of long output may be shown as:

```text
<SNIP>
```

Do not insert `<SNIP>` into the raw output file.

## Observation, hypothesis, interpretation, and result

```text
Observation     What the evidence directly shows
Hypothesis      A possible explanation that requires validation
Interpretation  What the observation means in this activity context
Result          What has or has not been established
```

> [!example] Separate fact from conclusion
> **Observation:** `ip route get` selected the host-only interface and source address.
>
> **Hypothesis:** The local target should be reached without using the Internet-facing interface.
>
> **Interpretation:** The configured route is consistent with the approved isolated lab path.
>
> **Result:** Route verification passed for the supplied target address.

## Text versus screenshots

```text
Prefer text when exact, searchable output is available.
Use screenshots for GUI state, spatial context, or a transient condition
that text cannot preserve adequately.
```

Examples:

| Evidence | Preferred method |
|---|---|
| `ip route` output | Text/raw output file |
| Exact command and error | Text/raw output file |
| VirtualBox adapter assignment | Screenshot plus written context |
| Obsidian folder layout | Screenshot when useful |
| A transient GUI warning | Screenshot |
| Long terminal session | Tool output or selected text, not many screenshots |

## Handling marking

Formal reports and the containing evidence folder/package use:

```text
CODEC Advanced — Controlled Training Material
```

Do not edit raw command output merely to insert the marking.

## Failed attempts and limitations

Record a failed attempt when it materially affected:

- your reasoning;
- troubleshooting;
- the result;
- service or target state;
- evidence quality; or
- the next decision.

Record limitations in the final summary and at entry level when relevant.

## Traceability

Evidence traceability connects:

```text
Objective → Source/target context → Action → Output
→ Observation → Interpretation → Result → Limitation
→ Corrective action → Final state
```

> [!question]- Evidence checkpoint
> Could another qualified reader determine what you did, why you did it, what exact values mattered, what happened, what the evidence proves, what it does not prove, and whether the required final state was reached?

# 10. Cyber Kill Chain

The Cyber Kill Chain is a cybersecurity framework introduced by Lockheed Martin to describe common stages of a cyberattack. It helps students organize a complex operation into phases and identify where defenders may detect, prevent, slow, or disrupt attacker activity.

> [!abstract] High-level methodology, not exact procedure
> The Cyber Kill Chain is a mental model. It does not provide the exact commands for an operation, and real activity may repeat, overlap, skip, or revisit phases.

## 1. Reconnaissance

The attacker gathers information about the target to identify possible weaknesses and plan later activity. Information can include people, technologies, networks, public services, email addresses, websites, documents, or potential vulnerabilities.

Reconnaissance can be passive or active. Authorized penetration testing uses similar techniques to identify weaknesses before a real attacker exploits them.

**Course relationship:** M01, M03, M07, M13, and reconnaissance that recurs after access.

**Defensive opportunity:** reduce exposed information, maintain accurate asset awareness, and detect suspicious probing or collection.

## 2. Weaponization

The attacker creates or obtains a payload or method matched to the target environment. This can include malware, a malicious script, exploit code, a weaponized document, or another prepared delivery mechanism.

CODEC Advanced does not teach general malware development. Limited payload, proof-of-concept, request, and technique preparation appears only inside approved module scope.

**Course relationship:** limited preparation in M04, M10, M14, and approved Phase 2 work.

**Defensive opportunity:** detect known malicious content, control executable content, validate software, and reduce exploitable weaknesses.

## 3. Delivery

The attacker transmits or places the prepared payload or method into the target environment. Examples include email, links, attachments, websites, exposed services, or authorized file transfer during an assessment.

**Course relationship:** M02, M04, M06, M14, and approved Phase 2 transfer or delivery activity.

**Defensive opportunity:** filtering, sandboxing, secure gateways, content inspection, service hardening, and user awareness.

## 4. Exploitation

The attacker takes advantage of a vulnerability, weak configuration, credential, user action, or business process to execute code or gain access.

Exploitation may provide initial access, code execution, privilege, or a path to later activity. It does not automatically prove stable access or complete impact.

**Course relationship:** M04, M06, M08–M10, M12, M14, and applicable Phase 2 activity.

**Defensive opportunity:** patching, secure configuration, strong authentication, endpoint protection, segmentation, and monitoring.

## 5. Installation

Installation establishes tools, malware, or another foothold on the compromised system. The purpose may be continued access, collection, control, or preparation for later activity.

CODEC Advanced does not create a general malware-installation objective. Tool placement or expressly authorized reversible persistence may appear only where the relevant module and rules of engagement permit it.

**Course relationship:** limited foothold/tool placement in M09, M11, and approved scenario context.

**Defensive opportunity:** application control, file-integrity monitoring, endpoint behavior detection, least privilege, and persistence review.

## 6. Command and Control (C2)

The attacker establishes communication with the compromised system to issue commands, receive information, or maintain operational control. Malware may connect to attacker-controlled infrastructure, or an operator may use an established session.

A well-known example is the Mirai botnet, which allowed compromised devices to receive remote instructions and participate in distributed denial-of-service activity.

CODEC Advanced introduces shell/session and communication reasoning but does not teach general C2 infrastructure design or operation.

**Course relationship:** M04, M06, M11, and applicable Phase 2 session/communication activity.

**Defensive opportunity:** monitor outbound connections, block malicious infrastructure, detect unusual protocols or destinations, and use threat intelligence.

## 7. Actions on Objectives

The attacker performs the intended final activity. Objectives can include data theft, ransomware, fraud, operational disruption, intellectual-property theft, intelligence collection, or using compromised systems for further activity.

In an authorized course activity, “actions on objectives” may mean proving compromise, validating impact, contributing intelligence or access to a wider exercise, documenting findings, and leaving the environment in the required state. It does not authorize unnecessary impact.

**Course relationship:** M08–M12 and Phase 2 compromise validation, intelligence contribution, evidence, reporting, and cleanup.

**Defensive opportunity:** incident response, backup and recovery, access control, data-loss prevention, monitoring, segmentation, and business continuity.

## Non-exclusive course mapping

| Kill Chain phase | CODEC Advanced relationship |
|---|---|
| Reconnaissance | M01, M03, M07, M13; may recur after access |
| Weaponization | Limited payload, proof-of-concept, and request preparation in M04, M10, M14; malware development excluded |
| Delivery | M02, M04, M06, M14, authorized Phase 2 transfer/delivery |
| Exploitation | M04, M06, M08–M10, M12, M14, applicable Phase 2 activity |
| Installation | Limited foothold/tool placement and expressly authorized reversible persistence in M09/M11 |
| Command and Control | Shell/session and communication reasoning in M04, M06, M11, Phase 2 |
| Actions on Objectives | M08–M12 and Phase 2 validation, evidence, reporting, and cleanup |

> [!warning] Do not force a one-to-one mapping
> A module may support several phases, and one phase may recur. The Cyber Kill Chain frames the operation; module guides and rules of engagement control the actual procedure.

## MITRE ATT&CK

MITRE ATT&CK is a complementary behavior-oriented knowledge base. M00 mentions it only to show that the Cyber Kill Chain is not the only useful model. Detailed ATT&CK use is outside this module.

# 11. Common Beginner Errors

> [!warning] Frequent M00 mistakes
> - Treating administrative access as authorization.
> - Trusting an interface name instead of checking its address and route.
> - Assuming ping proves a service works.
> - Assuming a route proves a target is reachable.
> - Changing several settings at once during troubleshooting.
> - Using `sudo` or broad permissions to suppress an error without understanding it.
> - Running recursive removal from the wrong directory.
> - Running a distribution upgrade during class.
> - Adding NAT or bridged networking to a vulnerable VM.
> - Reconfiguring or importing VMs instead of escalating.
> - Capturing every terminal command as a screenshot.
> - Recording output without interpretation.
> - Writing a conclusion that the evidence does not support.
> - Omitting material failures, assistance, limitations, or final state.
> - Treating the Cyber Kill Chain as a mandatory exact sequence.

> [!tip] Recovery habit
> Return to the last confirmed state. Read the error, inspect actual state, change one justified variable, record the result, and stop before crossing a configuration or authorization boundary.

# Summary

> [!abstract] M00 in one view
> - Phase 1 builds and individually integrates capability; Phase 2 applies it collaboratively on a shared range.
> - Authorization, source, target, path, action, evidence, and final state must remain connected.
> - The assigned bare-metal Kali workstation is the normal course source system.
> - Linux work requires deliberate paths, permissions, processes, service inspection, packages, pipes, and troubleshooting.
> - Networking work follows the ladder from interface state to application or authentication state.
> - Vulnerable VMs remain isolated; students do not create networks or repair the baseline independently.
> - Obsidian notes and evidence should be chronological, reproducible, and minimum sufficient.
> - Text is preferred for exact output; regional screenshots preserve GUI or spatial context.
> - The Cyber Kill Chain is a useful high-level methodology, not an exact technical procedure.

# Self-Check

> [!question]- Check your understanding
> 1. What are the main purposes of Phase 1 and Phase 2?
> 2. What must be confirmed before a state-changing or remote command?
> 3. What is the stop-work sequence?
> 4. Why is root access not blanket authorization?
> 5. How do absolute and relative paths differ?
> 6. What does `rwxr-x---` mean, and what is its octal value?
> 7. How do a process, shell job, and service differ?
> 8. What does `sudo apt update` do, and what M00 command remains prohibited?
> 9. How do interface, address, route, neighbor, port, DNS, application, and authentication failures differ?
> 10. Why do local vulnerable targets normally use Host-only Adapter mode?
> 11. When is text evidence preferable to a screenshot?
> 12. What are observation, hypothesis, interpretation, result, and limitation?
> 13. What filename format is required for evidence?
> 14. What are the seven Cyber Kill Chain phases?
> 15. Why should later modules not be forced into a one-to-one Kill Chain mapping?

> [!success] Ready for M01, M02, and M03 when...
> You can operate the shell safely, manage ordinary files, interpret permissions, inspect process and service state, identify interfaces and routes, distinguish host and service availability, test DNS and connectivity, use the prebuilt Obsidian vault, capture minimum sufficient evidence, explain stop-work and authorization rules, and identify the role of later course modules within the Cyber Kill Chain.
