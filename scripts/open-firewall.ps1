# Lets friends on the home network reach this BG3 server: allows TCP 3725 (login), 8086 (world), 8087 (their
# launcher's updates) and 8116 (the Razorman Christmas realm) in - from the local
# subnet only (your home network), whatever Windows calls the network (Public or Private). Run once; it asks for administrator rights (Windows Firewall needs them). Re-running is harmless.
#   powershell -ExecutionPolicy Bypass -File scripts\open-firewall.ps1
$admin = ([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole(
    [Security.Principal.WindowsBuiltInRole]::Administrator)
if (-not $admin) {
    Start-Process powershell -Verb RunAs -ArgumentList "-NoProfile -ExecutionPolicy Bypass -File `"$PSCommandPath`""
    exit
}
foreach ($rule in @(@{ Name = 'BG3 WoW login (3725)'; Port = 3725 }, @{ Name = 'BG3 WoW world (8086)'; Port = 8086 },
                    @{ Name = 'BG3 WoW updates (8087)'; Port = 8087 }, @{ Name = 'BG3 Razorman world (8116)'; Port = 8116 })) {
    Get-NetFirewallRule -DisplayName $rule.Name -ErrorAction SilentlyContinue | Remove-NetFirewallRule
    New-NetFirewallRule -DisplayName $rule.Name -Direction Inbound -Protocol TCP -LocalPort $rule.Port -Action Allow `
        -Profile Any -RemoteAddress LocalSubnet | Out-Null
    Write-Host "allowed: $($rule.Name)"
}
Write-Host 'Done. Press Enter to close.'
Read-Host | Out-Null
