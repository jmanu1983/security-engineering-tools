<#
.SYNOPSIS
    SSH Remote Configuration Auditor for AEPU devices.

.DESCRIPTION
    Reads hostnames from the Windows hosts file and checks each AEPU device
    via SSH for the expected JMX Remote configuration. Results are written
    to a CSV report.

.PARAMETER PlinkPath
    Path to the plink.exe SSH client. Default: plink.exe (must be in PATH).

.PARAMETER OutputFile
    Path to the output CSV report. Default: .\aepu_audit_report.csv

.PARAMETER SshUser
    SSH username for connecting to remote devices. Default: root

.EXAMPLE
    .\ssh_audit.ps1 -SshUser root
#>

param(
    [string]$PlinkPath   = "plink.exe",
    [string]$OutputFile  = ".\aepu_audit_report.csv",
    [string]$SshUser     = "root"
)

# Prompt for SSH password securely
$securePassword = Read-Host -Prompt "Enter SSH password for $SshUser" -AsSecureString
$plainPassword  = [Runtime.InteropServices.Marshal]::PtrToStringAuto(
    [Runtime.InteropServices.Marshal]::SecureStringToBSTR($securePassword)
)

$hostsFile = "$env:SystemRoot\System32\drivers\etc\hosts"

# Initialize CSV report
"Hostname,Status,Timestamp" | Out-File -FilePath $OutputFile -Encoding UTF8
$timestamp = Get-Date -Format "yyyy-MM-dd HH:mm:ss"

Write-Host "Starting AEPU JMX Remote audit..." -ForegroundColor Cyan

Get-Content $hostsFile |
    Where-Object { $_ -notmatch "^\s*#" -and $_.Trim() -ne "" } |
    ForEach-Object {
        $line = $_.Trim()
        if ($line -match "^\d{1,3}(\.\d{1,3}){3}\s+(\S+)") {
            $hostname = $Matches[2]
            Write-Host "  Checking $hostname..." -NoNewline

            try {
                $sshCommand = "grep '<JMXREMOTE_PORT=`\"5555#`\">' /etc/config/aepuconfig"
                $result = & $PlinkPath -ssh "$SshUser@$hostname" -pw $plainPassword -batch -C $sshCommand 2>&1

                $status = if ($result -match "JMXREMOTE_PORT") { "OK" } else { "NOT_CONFIGURED" }
            }
            catch {
                $status = "CONNECTION_ERROR"
            }

            Write-Host " $status"
            "$hostname,$status,$timestamp" | Out-File -FilePath $OutputFile -Append -Encoding UTF8
        }
    }

Write-Host "`nAudit complete. Report saved to: $OutputFile" -ForegroundColor Green
