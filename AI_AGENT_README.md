# AI Agent Instructions - Print Reconnaissance Tool

**This file contains instructions specifically for AI agents to set up and run this tool.**

---

## Objective

Set up a Windows computer to capture print jobs from laboratory instruments (Anton Paar DMA 4500 M and UV Sulphur Analyzer) to determine their protocol and data format.

---

## Automated Setup (Recommended)

Run the automated setup script that will:
1. Verify Python 3.8+ is installed
2. Install all dependencies
3. Configure Windows Firewall (port 9100)
4. Run pre-flight tests to verify everything works
5. Display the IP address for instrument configuration
6. Start the capture server

### Command

```bash
python setup.py
```

### Expected Output

```
================================================================================
            PRINT RECONNAISSANCE TOOL - AUTOMATED SETUP
================================================================================

ℹ Checking Python version...
✓ Python 3.12.4 detected
ℹ Checking platform...
✓ Running on Windows
ℹ Installing dependencies...
✓ Dependencies installed successfully
ℹ Running pre-flight tests...
✓ All tests passed (11/11)
✓ Output directory ready: captured/
ℹ Checking if port 9100 is available...
✓ Port 9100 is available
ℹ Configuring Windows Firewall for port 9100...
✓ Firewall rule created successfully

================================================================================
                      CONFIGURATION COMPLETE
================================================================================

Configure your instruments to print to:

  IP Address: 192.168.1.100
  Port: 9100

Steps:
  1. Anton Paar DMA 4500 M:
     Settings → Printer → Network Printer
     IP: 192.168.1.100, Port: 9100

  2. UV Sulphur Analyzer:
     Settings → Printer → Network Printer
     IP: 192.168.1.100, Port: 9100

Captured files will be saved to:
  C:\Users\...\print-recon\captured

⚠ REMEMBER:
  • Photo instrument settings BEFORE changing
  • Restore instruments to Ricoh printer BEFORE leaving lab
  • Test print from both instruments after restoration

Press ENTER to start the capture server...
```

---

## Manual Setup (If Automated Fails)

### Step 1: Verify Python

```bash
python --version
# Expected: Python 3.8.0 or newer
```

If Python is not installed or version is too old:
- Download from https://www.python.org/downloads/
- Install Python 3.8 or newer
- Ensure "Add to PATH" is checked during installation

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

Expected output:
```
Successfully installed pytest-X.X.X
```

### Step 3: Run Tests

```bash
python -m pytest tests/ -v
```

Expected output:
```
======== 11 passed in 0.01s ========
```

If tests fail, diagnose and fix before proceeding.

### Step 4: Configure Firewall

On Windows, open PowerShell as Administrator:

```powershell
New-NetFirewallRule -DisplayName "Print Capture RAW 9100" -Direction Inbound -LocalPort 9100 -Protocol TCP -Action Allow
```

On Linux/macOS:
```bash
sudo ufw allow 9100/tcp
# or
sudo iptables -A INPUT -p tcp --dport 9100 -j ACCEPT
```

### Step 5: Start Capture Server

```bash
python -m src.capture_server
```

Expected output:
```
==================================================
PRINT JOB CAPTURE SERVER
==================================================

Configure your instruments to print to:
  → 192.168.1.100:9100

Saving captured jobs to: C:\...\print-recon\captured

Waiting for print jobs... (Ctrl+C to stop)
```

---

## Verification Checklist

After running setup, verify:

- [ ] Python 3.8+ is installed
- [ ] Dependencies installed successfully
- [ ] All 11 tests pass
- [ ] Port 9100 is available
- [ ] Firewall allows port 9100
- [ ] Capture server starts without errors
- [ ] IP address is displayed correctly
- [ ] `captured/` directory exists

---

## Expected Workflow

### 1. Server Starts
```
Waiting for print jobs... (Ctrl+C to stop)
```

### 2. Instrument Prints (First Connection)
```
[Connection from 192.168.1.50]
[Received 245,678 bytes]
[Format detected: PDF (high confidence)]
[Saved to: captured/2026-01-20_14-30-15_192.168.1.50.pdf]
[Details: {'version': '1.4'}]
```

### 3. Instrument Prints (Second Connection)
```
[Connection from 192.168.1.51]
[Received 119,057 bytes]
[Format detected: PostScript (high confidence)]
[Saved to: captured/2026-01-20_14-48-22_192.168.1.51.ps]
[Details: {'version': '3.0'}]
```

### 4. User Stops Server
```
^C

[Server stopped by user]
```

### 5. Verify Captured Files
```bash
ls captured/
# Expected: 2+ files with detected formats
```

---

## Troubleshooting

### Issue: "No module named 'pytest'"

**Solution:**
```bash
pip install pytest
```

### Issue: "Permission denied" on port 9100

**Solution:**
Try an alternative port:
```bash
python -m src.capture_server --port 9101
```

Then configure instruments to use port 9101 instead.

### Issue: Firewall configuration fails

**Solution:**
Run PowerShell as Administrator, or manually configure firewall through Windows Defender Firewall settings.

### Issue: Tests fail

**Diagnosis:**
```bash
python -m pytest tests/ -v --tb=short
```

Check which specific tests are failing and review error messages.

### Issue: Server starts but no IP displayed

**Diagnosis:**
Network connectivity issue. Verify network connection:
```bash
ipconfig  # Windows
ifconfig  # Linux/macOS
```

---

## Success Criteria

The setup is successful when:

1. ✅ `python setup.py` completes without errors
2. ✅ All 11 tests pass
3. ✅ Server displays valid IP address
4. ✅ Server starts and waits for connections
5. ✅ After test prints, files appear in `captured/` folder
6. ✅ Files have correct extensions (.pdf, .ps, .pcl, etc.)
7. ✅ Files are non-zero size
8. ✅ Files can be opened and viewed

---

## Output Files

After capturing print jobs, the `captured/` directory will contain:

```
captured/
├── 2026-01-20_14-30-15_192.168.1.50.pdf    # Anton Paar
└── 2026-01-20_14-48-22_192.168.1.51.pdf    # UV Analyzer
```

File naming convention:
- `YYYY-MM-DD_HH-MM-SS_[source-ip].[extension]`

---

## What to Report Back

After successful capture, provide:

1. **Number of files captured**: X files
2. **Detected formats**: 
   - Anton Paar (IP: X.X.X.X): PDF / PostScript / PCL / Unknown
   - UV Analyzer (IP: X.X.X.X): PDF / PostScript / PCL / Unknown
3. **File sizes**: 
   - Anton Paar: XXX KB
   - UV Analyzer: XXX KB
4. **Can files be opened?**: Yes / No
5. **Is text selectable?**: Yes / No (if PDF/PS)

---

## Critical Safety Reminders

**For AI agents coordinating with human operators:**

1. **Before changing instrument settings:**
   - Instruct human to photograph current printer settings
   - Document original IP, port, and printer type

2. **Before leaving laboratory:**
   - Verify instruments are restored to Ricoh printer
   - Confirm test prints go to Ricoh printer
   - Do NOT leave instruments pointing to capture server

3. **Data handling:**
   - Copy `captured/` folder to secure location
   - Files may contain sensitive sample data
   - Follow laboratory data policies

---

## Next Steps After Capture

1. Copy files to development environment
2. Analyze detected formats
3. Test extraction feasibility
4. Report findings for Stage 2 planning

---

## Command Reference

| Command | Purpose |
|---------|---------|
| `python setup.py` | Run full automated setup |
| `python setup.py --check-only` | Run checks without starting server |
| `python -m pytest tests/ -v` | Run all tests |
| `python -m src.capture_server` | Start server manually |
| `ipconfig` | Check local IP (Windows) |
| `ls captured/` | List captured files |

---

## File Structure

```
print-recon/
├── setup.py                   # ← RUN THIS FIRST
├── src/
│   ├── capture_server.py      # TCP server
│   └── format_detector.py     # Format detection
├── tests/                     # 11 automated tests
├── captured/                  # Output directory (created automatically)
├── requirements.txt           # Python dependencies
└── AI_AGENT_README.md        # This file
```

---

## Environment Requirements

- **OS**: Windows 10/11 (primary), Linux/macOS (secondary)
- **Python**: 3.8 or newer
- **Network**: Connected to lab network (same subnet as instruments)
- **Permissions**: Administrator (for firewall configuration)
- **Disk Space**: ~100 MB free (for captured files)

---

## Execution Time Estimate

- Initial setup: 2-5 minutes
- Capture per instrument: 1-2 minutes each
- Total: ~10 minutes from start to verified captures

---

This tool is designed for Stage 1 reconnaissance only. After determining the actual format used by instruments, proceed to Stage 2 (full interception system).
