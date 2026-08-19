---
id: CHEAT-14
title: AD ACLs, Delegation and DCSync
type: shared-quick-reference
status: validated
version: "1.0.0"
owner: TCOD
audience: [student]
export: include
last_reviewed: 2026-08-12
tags: []
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-19
---

# AD ACLs, Delegation and DCSync

## ACL Building Blocks

```text
Security principal  user/group/computer receiving rights
Object              user/group/OU/domain/GPO/etc.
ACE                 one allow/deny entry
ACL/DACL             collection of access-control entries
Inheritance          whether rights flow to child objects
Object-specific ACE  right limited to a property/object type
```

## High-Impact Rights

```text
GenericAll          broad control over object
GenericWrite        write selected properties
WriteDacl           modify object permissions
WriteOwner          change object owner
AddMember           modify group membership
ForceChangePassword reset another user's password
AllExtendedRights   extended operations such as password reset
DCSync              directory replication rights on domain root
```

The practical effect depends on object type, inheritance, deny ACEs, and protected-object behavior.

## Native Inspection

`dsacls`:

```cmd
dsacls "CN=<OBJECT>,OU=<OU>,DC=example,DC=local"
```

Domain root:

```cmd
dsacls "DC=example,DC=local"
```

PowerShell AD object:

```powershell
Get-ADUser '<USER>' -Properties *
Get-ADGroup '<GROUP>' -Properties Member,MemberOf,adminCount
```

PowerView where available:

```powershell
Get-DomainObjectAcl -Identity '<OBJECT>' -ResolveGUIDs
```

## Group Membership Control

Read:

```powershell
Get-ADGroupMember '<GROUP>'
```

Add, when explicitly authorized:

```powershell
Add-ADGroupMember \
  -Identity '<GROUP>' \
  -Members '<USER>'
```

Remove during reset:

```powershell
Remove-ADGroupMember \
  -Identity '<GROUP>' \
  -Members '<USER>' \
  -Confirm:$false
```

Always capture before/after state.

## Owner and DACL Changes

Changing ownership or ACLs modifies the environment and can break intended paths. Use only when the exercise requires it and record the original owner/ACL for restoration.

Original ACL export patterns:

```powershell
(Get-Acl 'AD:<DISTINGUISHED_NAME>').Access |
  Export-Csv original-acl.csv -NoTypeInformation
```

## DCSync Rights

The three commonly assigned replication rights are:

```text
Replicating Directory Changes
Replicating Directory Changes All
Replicating Directory Changes In Filtered Set
```

They are normally evaluated on the domain root.

Targeted validation:

```bash
impacket-secretsdump \
  '<DOMAIN>/<USER>:<PASSWORD>@<DC_IP>' \
  -just-dc-user krbtgt
```

Expected interpretations:

```text
Replication access denied → rights absent or token not updated
Credential material returned → DCSync capability proven
```

Use the narrowest test possible before broad extraction.

## Token and Membership Refresh

After group membership changes, an existing logon token or Kerberos ticket may not include the new group. Re-authenticate or obtain a fresh session/ticket before concluding the right is absent.

## Protected Objects

Check:

```powershell
Get-ADUser '<USER>' -Properties adminCount,MemberOf
Get-ADGroup '<GROUP>' -Properties adminCount,MemberOf
```

If an object becomes part of a protected administrative chain, SDProp can replace custom ACLs. Validate the design after time has passed and after reboot.

## BloodHound Validation

Do not stop at the graph:

```text
BloodHound edge
      ↓
Identify underlying object and permission
      ↓
Validate with dsacls/PowerView/ADUC
      ↓
Confirm token, inheritance, and protection state
      ↓
Perform minimal authorized action
```

## Reset Checklist

- Remove temporary group memberships.
- Restore changed owners.
- Restore original DACLs.
- Remove test users/groups if they were temporary.
- Delete DCSync output and credential material.
- Recollect BloodHound data if a clean graph is required.
- Verify intended permanent delegation remains.

## Common Mistakes

- Confusing control over a group with membership in the group.
- Assigning replication rights to the group but forgetting membership/token refresh.
- Nesting a delegated group into a protected admin chain and losing custom ACEs.
- Treating local administrator access to the DC as identical to DCSync.
- Performing a broad dump before a targeted proof.
- Failing to preserve the original ACL for reset.
