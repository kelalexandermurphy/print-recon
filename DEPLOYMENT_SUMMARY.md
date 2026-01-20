# Print Reconnaissance Tool - Deployment Summary

## ✅ Tool Status: READY FOR LABORATORY DEPLOYMENT

All tests passing: **11/11**

---

## What You Have

A complete reconnaissance tool to capture print jobs from laboratory instruments and determine their format.

### Files Created

```
print-recon/
├── src/
│   ├── capture_server.py          ✅ TCP server (port 9100)
│   ├── format_detector.py         ✅ Format identification
│   └── __init__.py
├── tests/
│   ├── test_capture_server.py     ✅ 4 tests passing
│   ├── test_format_detector.py    ✅ 7 tests passing
│   └── __init__.py
├── docs/
│   └── LAB_CHECKLIST.md          ✅ Printable checklist
├── LABORATORY_WORKFLOW.md         ✅ Step-by-step guide
├── DEPLOYMENT_SUMMARY.md          ✅ This file
├── README.md                      ✅ Complete documentation
└── requirements.txt               ✅ Dependencies (pytest)
```

---

## What It Does

1. **Listens** on port 9100 (RAW printing protocol)
2. **Accepts** connections from laboratory instruments
3. **Captures** raw print job data
4. **Detects** format (PDF, PostScript, PCL, etc.)
5. **Saves** files with timestamp and source IP
6. **Reports** format, size, and confidence level

---

## Before You Go to the Lab

### On Your Windows Laptop:

1. **Verify Python installation**
   ```powershell
   python --version
   # Should show 3.8 or newer
   ```

2. **Copy print-recon folder to Desktop**
   - Entire `print-recon` directory
   - All subdirectories and files

3. **Install dependencies**
   ```powershell
   cd Desktop\print-recon
   pip install -r requirements.txt
   ```

4. **Run tests to verify**
   ```powershell
   pytest tests/ -v
   # Should show: 11 passed
   ```

5. **Print these documents**:
   - [ ] `LABORATORY_WORKFLOW.md` (complete guide)
   - [ ] `docs/LAB_CHECKLIST.md` (field checklist)

6. **Bring**:
   - [ ] Laptop with tool installed
   - [ ] Network cable (if WiFi unavailable)
   - [ ] Printed guides
   - [ ] Notepad for notes
   - [ ] Camera/phone for photos
   - [ ] USB drive for backup

---

## Quick Start (In the Lab)

### 1. Network Setup (5 min)
```powershell
# Connect to network, check IP
ipconfig

# Note your IP address: ___.___.___.___ 
```

### 2. Firewall (5 min)
```powershell
# Open PowerShell as Admin
New-NetFirewallRule -DisplayName "Print Capture RAW 9100" -Direction Inbound -LocalPort 9100 -Protocol TCP -Action Allow
```

### 3. Start Server (1 min)
```powershell
cd Desktop\print-recon
python -m src.capture_server

# Note displayed IP address
```

### 4. Configure Anton Paar (10 min)
- 📸 Photo current settings
- Settings → Printer → Network Printer
- IP: [Your Laptop IP]
- Port: 9100
- Test print

### 5. Configure UV Analyzer (10 min)
- 📸 Photo current settings
- Settings → Printer → Network Printer
- IP: [Your Laptop IP]
- Port: 9100
- Test print

### 6. Verify Captures (5 min)
```powershell
# Stop server: Ctrl+C
cd captured
dir
# Should see 2+ files with detected formats
```

### 7. ⚠️ RESTORE INSTRUMENTS (10 min)
- Restore Anton Paar to Ricoh printer
- Restore UV Analyzer to Ricoh printer
- **Test print both to confirm**

---

## Expected Results

After successful deployment, you'll have:

### Captured Files

```
captured/
├── 2026-01-20_14-30-15_192.168.1.50.pdf   (Anton Paar)
└── 2026-01-20_14-48-22_192.168.1.51.pdf   (UV Analyzer)
```

### Format Information

The server displays for each capture:
```
[Connection from 192.168.1.50]
[Received 245,678 bytes]
[Format detected: PDF (high confidence)]
[Saved to: captured/2026-01-20_14-30-15_192.168.1.50.pdf]
```

### What You Learn

- **Protocol**: RAW on port 9100 (confirmed)
- **Format**: PDF, PostScript, PCL, or other
- **Size**: Typical job size
- **Source**: Which instrument has which IP
- **Extractability**: Can files be opened and read?

---

## Post-Lab Analysis

### 1. Inspect Captured Files

**If PDF detected**:
```powershell
# Open in browser or Adobe Reader
start captured\*.pdf
```
- ✅ Can you see the report?
- ✅ Can you select text?
- ✅ Can you read sample names and densities?

**If PostScript detected**:
```powershell
# Need Ghostscript or GSview
# Or convert to PDF for viewing
```

**If other format**:
```powershell
# Check first bytes
Format-Hex captured\filename.bin | Select-Object -First 5
```

### 2. Verify Data Extraction

Open file and check:
- [ ] Sample ID/Job number visible
- [ ] Density value visible
- [ ] Text is selectable (not image)
- [ ] Format is consistent with POC assumptions

### 3. Plan Stage 2

**If format is PDF**:
- ✅ Use existing POC extraction code
- ✅ Use proven regex patterns
- ✅ Proceed directly to Stage 2

**If format is PostScript**:
- Plan PS→PDF conversion
- Test with Ghostscript
- Adapt extraction logic

**If format is unknown**:
- Research format specification
- Design custom extraction
- May need OCR if image-based

---

## Success Criteria

Before leaving lab:

- [x] Tool installed and tested
- [ ] Firewall configured
- [ ] Server runs successfully
- [ ] Anton Paar configured and test printed
- [ ] UV Analyzer configured and test printed
- [ ] At least 2 files captured
- [ ] Formats detected
- [ ] **Anton Paar restored to Ricoh**
- [ ] **UV Analyzer restored to Ricoh**
- [ ] **Test prints successful from both**
- [ ] Files copied to backup
- [ ] Documentation completed

---

## Troubleshooting Quick Reference

| Issue | Quick Fix |
|-------|-----------|
| "Permission denied" on port 9100 | Try port 9101: `--port 9101` |
| "Printer not found" from instrument | Check IP, verify firewall, ping laptop |
| Connection but no data | Normal timeout behavior, check captured/ folder |
| Format "unknown" | Expected - analyze raw bytes post-lab |
| Can't restore settings | Use photos, ask lab staff for Ricoh IP |

---

## Safety Reminders

### ⚠️ CRITICAL

1. **Always photo** instrument settings before changing
2. **Always restore** instruments before leaving
3. **Always test** Ricoh printing works after restoration
4. **Never leave** instruments pointing to capture server

### 🔒 Security

- Only run in closed lab environment
- Delete captured data after analysis
- Disable firewall rule after testing
- Follow lab data handling policies

---

## Timeline

**Total**: 60 minutes

| Phase | Time | Critical? |
|-------|------|-----------|
| Network setup | 5 min | Yes |
| Firewall config | 5 min | Yes |
| Start server | 1 min | Yes |
| Anton Paar config | 10 min | No |
| Anton Paar print | 5 min | No |
| UV config | 10 min | No |
| UV print | 5 min | No |
| Verify captures | 5 min | Yes |
| **Restore instruments** | **10 min** | **CRITICAL** |
| Pack up | 4 min | No |

---

## Contact During Deployment

If issues arise:
```
Lab Supervisor: _______________
IT Support: _______________
Instrument Vendor: _______________
```

---

## Next Steps

### After Successful Lab Visit

1. **Copy files** to development machine
2. **Analyze formats** detected
3. **Test extraction** with POC code
4. **Update Stage 2 plan** based on findings
5. **Build full system** with confidence

### If PDF Format Confirmed

The POC system in `../src/` is ready to use:
- ✅ Extraction patterns proven
- ✅ Database schema ready
- ✅ Validation logic complete
- ✅ All tests passing

Just need to integrate with CUPS/print server.

### If Other Format

- Adapt extraction logic
- Keep validation and database unchanged
- Convert or parse as needed
- Business logic remains the same

---

## Documentation Reference

For detailed instructions during deployment:

1. **LABORATORY_WORKFLOW.md** - Complete guide with timeline
2. **docs/LAB_CHECKLIST.md** - Printable checklist
3. **README.md** - Technical reference
4. **../PDF_STRUCTURE_REFERENCE.md** - Extraction patterns (if PDF)
5. **../STAGE_1_HANDOFF.md** - Project context

---

## Tool Capabilities

### Format Detection

| Format | Magic Bytes | Confidence | Extension |
|--------|-------------|------------|-----------|
| PDF | `%PDF-` | High | .pdf |
| PostScript | `%!PS-Adobe` | High | .ps |
| PCL | `\x1b\x45` | High | .pcl |
| PJL | `@PJL` | High | .pjl |
| Text | ASCII | Medium | .txt |
| Unknown | - | Low | .bin |

### Server Features

- Listens on 0.0.0.0:9100 (all interfaces)
- Accepts unlimited connections
- 5-second timeout for data reception
- Automatic format detection
- Timestamped filenames
- Source IP tracking
- Comprehensive logging
- Graceful shutdown (Ctrl+C)

---

## You're Ready!

The tool is complete and tested. Follow the **LABORATORY_WORKFLOW.md** guide when you get to the lab.

Good luck with the deployment! 🚀

---

## Quick Command Reference

```powershell
# Check Python version
python --version

# Install dependencies
pip install -r requirements.txt

# Run tests
pytest tests/ -v

# Configure firewall
New-NetFirewallRule -DisplayName "Print Capture RAW 9100" -Direction Inbound -LocalPort 9100 -Protocol TCP -Allow

# Start server
python -m src.capture_server

# Check captured files
cd captured && dir

# View captured file
start filename.pdf

# Stop server
Ctrl+C
```
