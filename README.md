# Print Job Reconnaissance Tool

**Stage 1: Discover Print Protocol and Format**

This tool captures print jobs from laboratory instruments to determine:
1. What protocol they use (RAW/LPD/IPP)
2. What format the data is in (PDF/PostScript/PCL)
3. Whether data extraction is feasible

## Network Discovery

The capture server is **automatically discoverable** on Windows, macOS, and Linux:

| Protocol | Port | Windows | macOS/Linux |
|----------|------|---------|-------------|
| WS-Discovery | UDP 3702 | Native | - |
| mDNS/Bonjour | UDP 5353 | With Bonjour | Native |
| RAW Print | TCP 9100 | Manual | Manual |

**Windows devices will auto-discover the printer** - just search for "Print Capture Server" in Settings > Printers.

---

## 🤖 For AI Agents

**See [AI_AGENT_README.md](AI_AGENT_README.md) for complete automated setup instructions.**

Quick start for AI agents:
```bash
python setup.py
```

This will automatically:
- Verify Python 3.8+
- Install dependencies
- Configure firewall
- Run tests
- Display IP address
- Start capture server

---

## 👤 For Human Operators

### Quick Start (Automated)

**Simplest method - let the script do everything:**

```bash
python setup.py
```

Follow the prompts, configure your instruments, and start capturing.

### Quick Start (Manual)

### Prerequisites
- Windows 10/11 (x86_64) or Linux/macOS
- Python 3.8 or newer
- Administrator access (for firewall configuration)

### Installation

```bash
# Clone or download this repository
cd print-recon

# Install dependencies
pip install -r requirements.txt

# Run tests to verify installation
pytest tests/
```

### Usage

**1. Open Windows Firewall**
```powershell
# Run PowerShell as Administrator
New-NetFirewallRule -DisplayName "Print Capture RAW 9100" -Direction Inbound -LocalPort 9100 -Protocol TCP -Action Allow
```

**2. Start Capture Server**
```powershell
python -m src.capture_server
```

**Output:**
```
==================================================
PRINT JOB CAPTURE SERVER
==================================================

Configure your instruments to print to:
  → 192.168.1.100:9100

Saving captured jobs to: C:\...\print-recon\captured

Waiting for print jobs... (Ctrl+C to stop)
```

**3. Configure Instruments / Add Printer**

**Option A: Auto-Discovery (Windows 10/11)**
1. Open Settings > Devices > Printers & scanners
2. Click "Add a printer or scanner"
3. Wait for "Print Capture Server" to appear
4. Click Add device

**Option B: PowerShell Script (Windows)**
```powershell
# Run as Administrator on the SENDER device
.\install_printer.ps1 -ServerIP [Your-IP]
```

**Option C: Manual TCP/IP**
- IP Address: `[Your-IP]`
- Port: `9100`
- Driver: Generic / Text Only

**Option D: Lab Instruments**
- Point Anton Paar DMA 4500 M to: `[Your-IP]:9100`
- Point UV Sulphur Analyzer to: `[Your-IP]:9100`
- Print test reports

**4. Analyze Captured Files**
- Files saved to `captured/` folder
- Named with timestamp and source IP
- Format automatically detected
- Extensions set based on detected format (.pdf, .ps, .pcl, etc.)

---

## Laboratory Deployment

**For detailed field deployment instructions, see:**
- **[LABORATORY_WORKFLOW.md](LABORATORY_WORKFLOW.md)** - Complete step-by-step guide
- **[docs/LAB_CHECKLIST.md](docs/LAB_CHECKLIST.md)** - Printable checklist

**Timeline**: 60 minutes
- Network setup: 10 min
- Anton Paar configuration: 15 min
- UV Analyzer configuration: 15 min
- Verification: 10 min
- Restoration: 10 min

---

## How It Works

### Format Detection

The tool identifies print job formats using magic bytes:

| Format | Magic Bytes | Extension |
|--------|-------------|-----------|
| PDF | `%PDF-` | .pdf |
| PostScript | `%!PS-Adobe` | .ps |
| PCL | `\x1b\x45` | .pcl |
| PJL | `@PJL` | .pjl |
| Text | Printable ASCII | .txt |
| Unknown | - | .bin |

### Capture Process

1. **TCP Server** listens on port 9100 (RAW printing protocol)
2. **Discovery Services** advertise printer on network:
   - WS-Discovery (UDP 3702) for Windows native discovery
   - mDNS/Bonjour (UDP 5353) for Apple/Linux discovery
3. **Instrument/Device** discovers printer and connects
4. **FormatDetector** analyzes magic bytes
5. **File** saved with timestamp, source IP, and appropriate extension
6. **Log** records format, size, and confidence level

### Discovery Protocols

| Protocol | Port | Use Case | Library |
|----------|------|----------|---------|
| WS-Discovery | UDP 3702 | Windows auto-discovery | WSDiscovery |
| mDNS/Bonjour | UDP 5353 | macOS/Linux/iTunes | zeroconf |
| RAW/JetDirect | TCP 9100 | Direct printing | Built-in |

---

## Project Structure

```
print-recon/
├── src/
│   ├── capture_server.py        # TCP server for capturing jobs
│   ├── format_detector.py       # Format identification engine
│   ├── discovery_service.py     # mDNS/Bonjour discovery (Apple/Linux)
│   ├── wsd_discovery_service.py # WS-Discovery (Windows native)
│   └── __init__.py
├── tests/
│   ├── test_capture_server.py   # Server tests
│   ├── test_format_detector.py  # Format detection tests
│   └── __init__.py
├── docs/
│   └── LAB_CHECKLIST.md         # Printable field checklist
├── captured/                    # Default output directory (created on first run)
├── setup.py                     # Automated setup script
├── install_printer.ps1          # Windows printer installation script
├── LABORATORY_WORKFLOW.md       # Detailed deployment guide
├── requirements.txt             # Python dependencies
└── README.md                    # This file
```

---

## Testing

Run the test suite to verify functionality:

```powershell
# Run all tests
pytest tests/ -v

# Run specific test file
pytest tests/test_format_detector.py -v

# Run with coverage
pytest tests/ --cov=src --cov-report=term-missing
```

**Expected Output:**
```
tests/test_capture_server.py::TestCaptureServer::test_init PASSED
tests/test_capture_server.py::TestCaptureServer::test_get_local_ip PASSED
tests/test_capture_server.py::TestCaptureServer::test_handle_connection_pdf PASSED
tests/test_capture_server.py::TestCaptureServer::test_handle_connection_postscript PASSED
tests/test_format_detector.py::TestFormatDetector::test_detect_pdf PASSED
tests/test_format_detector.py::TestFormatDetector::test_detect_postscript PASSED
tests/test_format_detector.py::TestFormatDetector::test_detect_pcl PASSED
tests/test_format_detector.py::TestFormatDetector::test_detect_pjl PASSED
tests/test_format_detector.py::TestFormatDetector::test_detect_text PASSED
tests/test_format_detector.py::TestFormatDetector::test_detect_unknown PASSED
tests/test_format_detector.py::TestFormatDetector::test_detect_empty PASSED

======== 11 passed in 0.45s ========
```

---

## Troubleshooting

### Issue: "Permission denied" when starting server

**Cause**: Port 9100 already in use or requires elevation

**Solution**:
```powershell
# Check what's using port 9100
netstat -ano | findstr :9100

# Use alternative port
python -m src.capture_server --port 9101
```

### Issue: Printer not auto-discovered on Windows

**Checklist**:
1. Verify WS-Discovery is running: `netstat -an | findstr 3702`
2. Ensure devices are on the same subnet
3. Check Windows Firewall allows UDP 3702 and TCP 9100
4. Try refreshing printer search
5. Use manual TCP/IP setup as fallback: IP + Port 9100

### Issue: Instrument shows "Printer not found"

**Checklist**:
1. Verify laptop IP: `ipconfig`
2. Verify server is running (PowerShell window open)
3. Test firewall: `Test-NetConnection -ComputerName localhost -Port 9100`
4. Ping laptop from another device
5. Temporarily disable Windows Firewall (testing only)

### Issue: Connection received but no data

**Possible causes**:
- Instrument requires specific handshake
- Protocol mismatch (not RAW on port 9100)
- Job canceled before sending

**Debug**:
```powershell
# Enable debug logging
python -m src.capture_server --debug
```

### Issue: Format detected as "unknown"

**This is expected** for some instruments. The tool still captures the raw data for post-lab analysis.

Check first bytes:
```powershell
Format-Hex captured\filename.bin | Select-Object -First 5
```

---

## What's Next?

### After Successful Capture

1. **Analyze captured files**
   - Determine actual format used
   - Test if text is extractable
   - Verify sample names and densities are present

2. **Plan Stage 2**
   - If PDF: Use existing extraction code from POC
   - If PostScript: Plan PS→PDF conversion
   - If other: Design appropriate extraction method

3. **Build Full System**
   - Implement print interception on Linux
   - Integrate with extraction and validation logic
   - Deploy to production with Ricoh printer forwarding

---

## Important Notes

### ⚠️ ALWAYS RESTORE INSTRUMENT SETTINGS

Before leaving the lab:
- Restore Anton Paar to original printer
- Restore UV Analyzer to original printer
- **Test print** to confirm Ricoh printer works
- Do not leave instruments pointing to capture server

### 🔒 Security Considerations

- The capture server accepts **any connection** on port 9100
- Do not run on production networks long-term
- For lab testing only (closed environment)
- Disable firewall rule after testing:
  ```powershell
  Remove-NetFirewallRule -DisplayName "Print Capture RAW 9100"
  ```

### 📊 Data Privacy

- Captured files may contain sensitive sample data
- Store securely and delete after analysis
- Follow lab data handling policies

---

## Support

For issues during deployment:
1. Check LABORATORY_WORKFLOW.md troubleshooting section
2. Review captured files in `captured/` folder
3. Check server logs in console output
4. Document issues in LAB_CHECKLIST.md

---

## Related Documentation

- **[LABORATORY_WORKFLOW.md](LABORATORY_WORKFLOW.md)** - Complete deployment guide with timeline
- **[docs/LAB_CHECKLIST.md](docs/LAB_CHECKLIST.md)** - Printable checklist for field work
- **[../PDF_STRUCTURE_REFERENCE.md](../PDF_STRUCTURE_REFERENCE.md)** - POC extraction patterns (if PDF format)
- **[../STAGE_1_HANDOFF.md](../STAGE_1_HANDOFF.md)** - Context and strategy

---

## License

Internal tool for laboratory use.
