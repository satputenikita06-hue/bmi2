$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

Write-Host "Checking WSL status..."
wsl --status | Out-Host
wsl --update | Out-Host

$distros = @(wsl -l -q 2>$null | ForEach-Object { $_.Trim() } | Where-Object { $_ })
if (-not $distros -or $distros.Count -eq 0) {
    Write-Host "No distro registered. Installing Ubuntu..."
    wsl --install -d Ubuntu | Out-Host
    Write-Warning "If Windows asks for reboot, reboot and rerun this script."
    exit 1
}

$distro = $distros | Where-Object { $_ -like 'Ubuntu*' } | Select-Object -First 1
if (-not $distro) {
    $distro = $distros[0]
}

Write-Host "Using distro: $distro"

$wslCmd = "cd /mnt/c/Projects/bmi2 && bash setup_wsl.sh && bash build_apk_wsl.sh"
wsl -d $distro -u root -- bash -lc $wslCmd

Write-Host "If build succeeds, APK should be in C:\Projects\bmi2\bin\"
