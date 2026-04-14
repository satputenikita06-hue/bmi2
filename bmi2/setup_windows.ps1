$ErrorActionPreference = "Stop"

Set-Location $PSScriptRoot

function Ensure-WingetPackage {
    param(
        [Parameter(Mandatory=$true)]
        [string]$Id
    )

    Write-Host "Installing/ensuring package: $Id"
    winget install --id $Id -e --accept-source-agreements --accept-package-agreements | Out-Host
}

Write-Host "Detected OS:" $PSVersionTable.OS

if (-not (Get-Command py -ErrorAction SilentlyContinue)) {
    throw "Python launcher (py) not found. Install Python first."
}

$python312 = py -3.12 --version 2>$null
if (-not $python312) {
    Ensure-WingetPackage -Id "Python.Python.3.12"
}

if (Test-Path ".venv") {
    Remove-Item -Recurse -Force ".venv"
}

py -3.12 -m venv .venv
.\.venv\Scripts\python -m pip install --upgrade pip setuptools wheel
.\.venv\Scripts\python -m pip install -r requirements.txt

Ensure-WingetPackage -Id "EclipseAdoptium.Temurin.17.JDK"

$javaExe = Get-ChildItem 'C:\Program Files\Eclipse Adoptium' -Recurse -Filter java.exe -ErrorAction SilentlyContinue | Select-Object -First 1 -ExpandProperty FullName
if ($javaExe) {
    $javaHome = Split-Path (Split-Path $javaExe -Parent) -Parent
    setx JAVA_HOME "$javaHome" | Out-Null
    $env:JAVA_HOME = $javaHome
    $env:Path = "$javaHome\bin;" + $env:Path
}

$admin = ([Security.Principal.WindowsPrincipal] [Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)
if ($admin) {
    wsl --install -d Ubuntu
    Write-Host "WSL installation started. A reboot may be required."
} else {
    Write-Warning "WSL requires Administrator rights. Re-run this script in an elevated PowerShell to auto-install Ubuntu WSL."
    Write-Host "Admin command: wsl --install -d Ubuntu"
}

Write-Host "Windows setup completed."
