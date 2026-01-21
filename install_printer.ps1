#Requires -RunAsAdministrator
<#
.SYNOPSIS
    Installs Print Capture Server as a printer on Windows 10/11.

.DESCRIPTION
    This script creates a TCP/IP printer port and printer pointing to the
    Print Capture Server. Run this on any Windows machine that needs to
    print to the capture server.

.PARAMETER ServerIP
    IP address of the capture server. If not specified, will be auto-detected
    via mDNS or prompted.

.PARAMETER Port
    TCP port (default 9100)

.PARAMETER PrinterName
    Name for the printer (default "Print Capture Server")

.EXAMPLE
    .\install_printer.ps1 -ServerIP 192.168.24.39
#>

param(
    [string]$ServerIP = "",
    [int]$Port = 9100,
    [string]$PrinterName = "Print Capture Server"
)

$ErrorActionPreference = "Stop"

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Print Capture Server - Printer Setup" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Auto-detect server IP if not provided
if ([string]::IsNullOrEmpty($ServerIP)) {
    Write-Host "[INFO] Scanning for Print Capture Server on network..." -ForegroundColor Yellow

    # Try to find via network scan on common subnet
    $localIP = (Get-NetIPAddress -AddressFamily IPv4 | Where-Object { $_.InterfaceAlias -notmatch "Loopback" -and $_.IPAddress -notmatch "^169\." } | Select-Object -First 1).IPAddress
    $subnet = $localIP -replace "\.\d+$", ""

    Write-Host "[INFO] Your IP: $localIP" -ForegroundColor Gray
    Write-Host "[INFO] Scanning subnet: $subnet.0/24 for port $Port..." -ForegroundColor Gray

    $found = @()
    1..254 | ForEach-Object -Parallel {
        $ip = "$using:subnet.$_"
        $tcp = New-Object System.Net.Sockets.TcpClient
        try {
            $result = $tcp.BeginConnect($ip, $using:Port, $null, $null)
            $wait = $result.AsyncWaitHandle.WaitOne(100)
            if ($wait -and $tcp.Connected) {
                $ip
            }
        } catch { }
        finally { $tcp.Close() }
    } -ThrottleLimit 50 | ForEach-Object { $found += $_ }

    if ($found.Count -eq 0) {
        Write-Host "[WARN] No capture server found automatically." -ForegroundColor Yellow
        $ServerIP = Read-Host "Enter the capture server IP address"
    } elseif ($found.Count -eq 1) {
        $ServerIP = $found[0]
        Write-Host "[OK] Found capture server at: $ServerIP" -ForegroundColor Green
    } else {
        Write-Host "[INFO] Multiple servers found:" -ForegroundColor Yellow
        for ($i = 0; $i -lt $found.Count; $i++) {
            Write-Host "  $($i + 1). $($found[$i])"
        }
        $choice = Read-Host "Select server (1-$($found.Count))"
        $ServerIP = $found[[int]$choice - 1]
    }
}

Write-Host ""
Write-Host "[INFO] Installing printer:" -ForegroundColor Cyan
Write-Host "  Server: $ServerIP" -ForegroundColor White
Write-Host "  Port:   $Port" -ForegroundColor White
Write-Host "  Name:   $PrinterName" -ForegroundColor White
Write-Host ""

# Step 1: Add Generic / Text Only driver if not present
Write-Host "[1/4] Checking printer driver..." -ForegroundColor Yellow
$driver = Get-PrinterDriver -Name "Generic / Text Only" -ErrorAction SilentlyContinue
if (-not $driver) {
    Write-Host "      Adding Generic / Text Only driver..." -ForegroundColor Gray
    Add-PrinterDriver -Name "Generic / Text Only"
    Write-Host "[OK]  Driver installed" -ForegroundColor Green
} else {
    Write-Host "[OK]  Driver already installed" -ForegroundColor Green
}

# Step 2: Create TCP/IP port
$portName = "TCP_${ServerIP}_${Port}"
Write-Host "[2/4] Creating printer port: $portName" -ForegroundColor Yellow
$existingPort = Get-PrinterPort -Name $portName -ErrorAction SilentlyContinue
if ($existingPort) {
    Write-Host "[OK]  Port already exists" -ForegroundColor Green
} else {
    Add-PrinterPort -Name $portName -PrinterHostAddress $ServerIP -PortNumber $Port
    Write-Host "[OK]  Port created" -ForegroundColor Green
}

# Step 3: Create printer
Write-Host "[3/4] Creating printer: $PrinterName" -ForegroundColor Yellow
$existingPrinter = Get-Printer -Name $PrinterName -ErrorAction SilentlyContinue
if ($existingPrinter) {
    Write-Host "[WARN] Printer already exists - updating port..." -ForegroundColor Yellow
    Set-Printer -Name $PrinterName -PortName $portName
    Write-Host "[OK]  Printer updated" -ForegroundColor Green
} else {
    Add-Printer -Name $PrinterName -DriverName "Generic / Text Only" -PortName $portName
    Write-Host "[OK]  Printer created" -ForegroundColor Green
}

# Step 4: Test connection
Write-Host "[4/4] Testing connection to $ServerIP`:$Port..." -ForegroundColor Yellow
$tcp = New-Object System.Net.Sockets.TcpClient
try {
    $tcp.Connect($ServerIP, $Port)
    Write-Host "[OK]  Connection successful!" -ForegroundColor Green
    $tcp.Close()
} catch {
    Write-Host "[WARN] Could not connect - server may not be running" -ForegroundColor Yellow
    Write-Host "       Start the capture server with: python setup.py" -ForegroundColor Gray
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Green
Write-Host "  Installation Complete!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""
Write-Host "The printer '$PrinterName' is now available." -ForegroundColor White
Write-Host ""
Write-Host "To print a test page:" -ForegroundColor Cyan
Write-Host "  1. Open Settings -> Devices -> Printers & scanners" -ForegroundColor White
Write-Host "  2. Select '$PrinterName'" -ForegroundColor White
Write-Host "  3. Click 'Manage' -> 'Print a test page'" -ForegroundColor White
Write-Host ""
