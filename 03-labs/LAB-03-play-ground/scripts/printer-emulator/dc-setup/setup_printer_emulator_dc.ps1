#requires -RunAsAdministrator
#requires -Modules ActiveDirectory,DnsServer

<#
Creates a narrowly scoped Active Directory identity for the Linux printer emulator.

Creates:
  - OU: Printer Emulator
  - User: svc_printer
  - Pre-staged computer: LOS-PRINTER
  - DNS A record for los-printer

Delegation:
  - svc_printer receives GenericAll only on the LOS-PRINTER computer object.
    This is intentionally broad on one disposable lab object, but does not
    grant rights over the OU, other computers, users, or the domain.

Run in an elevated Windows PowerShell console on hermanos-dc.
#>

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

# ---------------------------
# Change these values
# ---------------------------
$ServiceSam     = "svc_printer"
$ComputerName   = "LOS-PRINTER"     # Must match the Linux appliance hostname
$PrinterDnsName = "los-printer"
$PrinterIP      = "10.10.10.50"
$OuName         = "Printer Emulator"

Import-Module ActiveDirectory
Import-Module DnsServer

$Domain   = Get-ADDomain
$DomainDN = $Domain.DistinguishedName
$DnsRoot  = $Domain.DNSRoot
$NetBIOS  = $Domain.NetBIOSName
$OuDN     = "OU=$OuName,$DomainDN"

Write-Host "[1/5] Creating or locating the dedicated OU..." -ForegroundColor Cyan
$Ou = Get-ADOrganizationalUnit -LDAPFilter "(ou=$OuName)" `
    -SearchBase $DomainDN -SearchScope OneLevel -ErrorAction SilentlyContinue

if (-not $Ou) {
    $Ou = New-ADOrganizationalUnit `
        -Name $OuName `
        -Path $DomainDN `
        -ProtectedFromAccidentalDeletion $false `
        -PassThru
    Write-Host "Created: $($Ou.DistinguishedName)"
} else {
    Write-Host "Already exists: $($Ou.DistinguishedName)"
}

Write-Host "[2/5] Creating or locating svc_printer..." -ForegroundColor Cyan
$ServiceUser = Get-ADUser -Filter "SamAccountName -eq '$ServiceSam'" `
    -ErrorAction SilentlyContinue

if (-not $ServiceUser) {
    $Password = Read-Host `
        "Enter the password for $NetBIOS\$ServiceSam" `
        -AsSecureString

    $ServiceUser = New-ADUser `
        -Name $ServiceSam `
        -SamAccountName $ServiceSam `
        -UserPrincipalName "$ServiceSam@$DnsRoot" `
        -Path $OuDN `
        -AccountPassword $Password `
        -Enabled $true `
        -ChangePasswordAtLogon $false `
        -PasswordNeverExpires $true `
        -CannotChangePassword $true `
        -AccountNotDelegated $true `
        -Description "Dedicated LDAP and NTLM account for the isolated Linux printer emulator" `
        -PassThru

    Write-Host "Created: $($ServiceUser.UserPrincipalName)"
} else {
    Write-Host "Already exists: $($ServiceUser.UserPrincipalName)"
}

Write-Host "[3/5] Creating or locating the pre-staged computer object..." -ForegroundColor Cyan
$Computer = Get-ADComputer -Filter "SamAccountName -eq '$ComputerName`$'" `
    -ErrorAction SilentlyContinue

if (-not $Computer) {
    $Computer = New-ADComputer `
        -Name $ComputerName `
        -SamAccountName "$ComputerName`$" `
        -Path $OuDN `
        -Enabled $true `
        -Description "Pre-staged Linux CUPS/Flask printer emulator" `
        -PassThru

    Write-Host "Created: $($Computer.DistinguishedName)"
} else {
    Write-Host "Already exists: $($Computer.DistinguishedName)"
}

Write-Host "[4/5] Delegating rights only on the printer computer object..." -ForegroundColor Cyan
$Principal = "$NetBIOS\$ServiceSam"
$Grant     = "${Principal}:GA"

& dsacls.exe $Computer.DistinguishedName /G $Grant | Out-Host
if ($LASTEXITCODE -ne 0) {
    throw "dsacls failed with exit code $LASTEXITCODE."
}

Write-Host "[5/5] Creating or replacing the DNS A record..." -ForegroundColor Cyan
$ExistingRecord = Get-DnsServerResourceRecord `
    -ZoneName $DnsRoot `
    -Name $PrinterDnsName `
    -RRType A `
    -ErrorAction SilentlyContinue

if ($ExistingRecord) {
    $ExistingRecord | Remove-DnsServerResourceRecord `
        -ZoneName $DnsRoot `
        -Force
}

Add-DnsServerResourceRecordA `
    -ZoneName $DnsRoot `
    -Name $PrinterDnsName `
    -IPv4Address $PrinterIP

Write-Host ""
Write-Host "DC preparation completed." -ForegroundColor Green
Write-Host ""
Write-Host "Use these values in the printer web interface:"
Write-Host "  DC hostname:       $env:COMPUTERNAME"
Write-Host "  DC IP:             Enter the static IP of this DC"
Write-Host "  DNS domain:        $DnsRoot"
Write-Host "  NetBIOS domain:    $NetBIOS"
Write-Host "  AD username:       $ServiceSam"
Write-Host "  LDAP transport:    LDAP"
Write-Host "  LDAP port:         389"
Write-Host "  LDAP base DN:      $DomainDN"
Write-Host "  Appliance hostname:$($ComputerName.ToLower())"
Write-Host "  Printer DNS name:  $PrinterDnsName.$DnsRoot"
Write-Host ""
Write-Host "Do not add svc_printer to Domain Admins, Account Operators, or Protected Users."
