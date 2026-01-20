# Laboratory Workflow - Print Job Reconnaissance

## Quick Reference Guide for Field Deployment

**Duration**: 60 minutes  
**Goal**: Capture sample print jobs to determine format and protocol  
**Equipment**: Windows laptop with print-recon tool installed

---

## Pre-Lab Preparation (Before Arrival)

### On Your Windows Laptop:

1. **Install Python 3.8+** (if not already installed)
   - Download from python.org
   - Check: `python --version`

2. **Download print-recon repository**
   - Clone or download ZIP
   - Extract to Desktop

3. **Install dependencies**
   ```powershell
   cd Desktop\print-recon
   pip install -r requirements.txt
   ```

4. **Test the server locally**
   ```powershell
   python -m src.capture_server
   ```
   - Should display IP address
   - Press Ctrl+C to stop

5. **Bring to lab**:
   - ✅ Laptop with print-recon installed
   - ✅ Network cable (if WiFi unavailable)
   - ✅ This printed workflow guide
   - ✅ Notepad for documenting IP addresses
   - ✅ Camera/phone for photos of instrument screens

---

## Laboratory Timeline

| Time | Phase | Action |
|------|-------|--------|
| 0:00 | Setup | Connect laptop to lab network |
| 0:05 | Network | Configure Windows Firewall |
| 0:10 | Server | Start capture server |
| 0:15 | Anton Paar | Configure density meter printer |
| 0:25 | Anton Paar | Print test density report |
| 0:35 | UV Analyzer | Configure UV printer |
| 0:45 | UV Analyzer | Print test sulphur report |
| 0:50 | Verification | Check captured files |
| 0:55 | Restore | Reset instruments to original printer |
| 1:00 | Complete | Pack up and leave |

---

## Phase 1: Network Connection (0:00-0:05)

### Connect Laptop to Lab Network

**Option A: Wired (Recommended)**
1. Plug Ethernet cable into laptop
2. Wait for network connection
3. Open PowerShell
4. Run: `ipconfig`
5. **Document**: Write down your laptop's IP address
   - Example: `IPv4 Address: 192.168.1.100`

**Option B: WiFi**
1. Connect to lab WiFi network
2. Get password from lab staff
3. Run `ipconfig` to verify connection
4. **Document**: Note your WiFi IP address

### Document Network Information

```
Lab Network Details:
- Laptop IP: ___.___.___.___
- Subnet: ___.___.___.___
- Gateway: ___.___.___.___
```

---

## Phase 2: Windows Firewall (0:05-0:10)

### Open Port 9100 for Incoming Print Jobs

**In PowerShell (as Administrator):**

```powershell
# Open PowerShell as Admin
Start-Process powershell -Verb runAs

# Create firewall rule
New-NetFirewallRule -DisplayName "Print Capture RAW 9100" -Direction Inbound -LocalPort 9100 -Protocol TCP -Action Allow

# Verify rule was created
Get-NetFirewallRule -DisplayName "Print Capture RAW 9100"
```

**Expected Output:**
```
DisplayName: Print Capture RAW 9100
Enabled: True
Direction: Inbound
Action: Allow
```

✅ **Checkpoint**: Firewall rule created

---

## Phase 3: Start Capture Server (0:10-0:15)

### Launch the Capture Server

**In PowerShell:**

```powershell
cd Desktop\print-recon
python -m src.capture_server
```

**Expected Output:**
```
==================================================
PRINT JOB CAPTURE SERVER
==================================================

Configure your instruments to print to:
  → 192.168.1.100:9100

Saving captured jobs to: C:\Users\...\print-recon\captured

Waiting for print jobs... (Ctrl+C to stop)
```

✅ **Checkpoint**: Note the IP address displayed (should match your laptop IP)

**Document**:
```
Capture Server IP: ___.___.___.___
Port: 9100
```

**IMPORTANT**: Leave this PowerShell window open! Don't close it.

---

## Phase 4: Configure Anton Paar Density Meter (0:15-0:25)

### Physical Actions on Anton Paar DMA 4500 M

**Before you start**:
- 📸 **Take photo** of current printer settings (for restoration later)

**Navigation Path**:
1. Press **Menu** button on instrument
2. Navigate to **Settings** or **Setup**
3. Find **Printer** or **Print Settings** option
4. Select **Network Printer** or **IP Printer**

**Enter New Printer Configuration**:
- **Printer Type**: RAW / JetDirect / Network Printer
- **IP Address**: `[Your Laptop IP from Phase 3]`
- **Port**: `9100`
- **Example**: `192.168.1.100:9100`

**Document Original Settings**:
```
Anton Paar Original Printer:
- Type: _______________
- IP: ___.___.___.___
- Port: _____
```

**Save Settings**:
- Confirm/Save the new printer configuration
- Exit settings menu

✅ **Checkpoint**: Anton Paar now points to your laptop

---

## Phase 5: Print Test Density Report (0:25-0:35)

### Trigger a Test Print from Anton Paar

**Option A: Print Last Measurement**
1. Navigate to **Results** or **Measurements**
2. Select most recent measurement
3. Press **Print** button

**Option B: Print Stored Report**
1. Go to **Stored Results**
2. Select any sample measurement
3. Choose **Print Report**

**Watch Your Laptop**:
The capture server should display:
```
[Connection from 192.168.1.50]
[Received 245,678 bytes]
[Format detected: PDF (high confidence)]
[Saved to: captured\2026-01-20_14-30-15_192.168.1.50.pdf]
```

✅ **Checkpoint**: File captured from Anton Paar

**If nothing happens**:
1. Check Anton Paar display for error messages
2. Verify IP address was entered correctly
3. Ping your laptop from another device: `ping 192.168.1.100`
4. Check Windows Firewall is not blocking

---

## Phase 6: Configure UV Sulphur Analyzer (0:35-0:45)

### Physical Actions on UV Analyzer

**Before you start**:
- 📸 **Take photo** of current printer settings

**Navigation Path** (varies by model):
1. Access **Settings** or **Configuration** menu
2. Find **Printer Setup** or **Output Settings**
3. Select **Network Printer** option

**Enter New Printer Configuration**:
- **Printer Type**: RAW / Network / TCP
- **IP Address**: `[Your Laptop IP]`
- **Port**: `9100`

**Document Original Settings**:
```
UV Analyzer Original Printer:
- Type: _______________
- IP: ___.___.___.___
- Port: _____
```

**Save and Exit**

✅ **Checkpoint**: UV Analyzer configured

---

## Phase 7: Print Test UV Report (0:45-0:50)

### Trigger a Test Print from UV Analyzer

**Option A: Reprint Last Report**
1. Navigate to **Results** or **Reports**
2. Select recent sample
3. Press **Print**

**Option B: Print Current Measurement**
1. If analyzer has active measurement, print it
2. Or load a stored measurement and print

**Watch Your Laptop**:
```
[Connection from 192.168.1.51]
[Received 119,057 bytes]
[Format detected: PDF (high confidence)]
[Saved to: captured\2026-01-20_14-48-22_192.168.1.51.pdf]
```

✅ **Checkpoint**: File captured from UV Analyzer

---

## Phase 8: Verification (0:50-0:55)

### Check Captured Files

**Stop the server**:
- In the PowerShell window, press **Ctrl+C**

**Verify captured files**:
```powershell
cd captured
dir
```

**Expected files**:
- At least 2 files (one from each instrument)
- File extensions show detected format (.pdf, .ps, .pcl, etc.)
- File sizes should be reasonable (>10 KB)

**Quick inspection**:
```powershell
# Try to open files
start .  # Opens folder in Explorer
```

- Double-click each file to verify it's valid
- If PDF, should open and show the report
- If PostScript, may need viewer (that's okay, we have the data)

✅ **Checkpoint**: Both instruments captured successfully

### Document Findings

```
CAPTURED DATA SUMMARY:

Anton Paar DMA 4500 M:
- Source IP: ___.___.___.___
- File format: ___________
- File size: _______ bytes
- Can open file? Yes / No

UV Sulphur Analyzer:
- Source IP: ___.___.___.___
- File format: ___________
- File size: _______ bytes
- Can open file? Yes / No
```

---

## Phase 9: CRITICAL - Restore Original Settings (0:55-1:00)

### ⚠️ DO NOT LEAVE WITHOUT RESTORING PRINTERS ⚠️

### Restore Anton Paar Density Meter

1. Go back to **Settings → Printer**
2. Restore original printer configuration:
   - Use settings from Phase 4 documentation
   - Or use photo of original settings
3. **Test**: Print a measurement to confirm it goes to Ricoh printer
4. ✅ Verify paper comes out of production printer

### Restore UV Sulphur Analyzer

1. Go to **Settings → Printer**
2. Restore original configuration
   - Use Phase 6 documentation
3. **Test**: Print a report to verify Ricoh printer works
4. ✅ Verify paper comes out

### Final Verification

**Print test page from BOTH instruments to Ricoh printer**
- Anton Paar: One test measurement → Check Ricoh
- UV Analyzer: One test report → Check Ricoh

✅ **Checkpoint**: Both instruments printing normally again

---

## Phase 10: Clean Up and Departure (1:00)

### Before Leaving the Lab

**Laptop**:
- Copy captured files to USB drive or cloud storage
- Close PowerShell window
- Disconnect from network

**Lab**:
- Return instruments to normal operation
- Thank lab staff
- Confirm no production workflows disrupted

**Take with you**:
- ✅ Laptop with captured files
- ✅ Completed documentation notes
- ✅ Photos of instrument screens

---

## Post-Lab Analysis (At Office)

### Analyze Captured Files

1. **Open files in appropriate viewer**
   - PDF: Adobe Reader, browser
   - PostScript: Ghostscript, GSview
   - PCL: PCLReader, convert to PDF

2. **Verify data extraction is possible**
   - Can you read sample names?
   - Can you read density values?
   - Is text selectable (not image)?

3. **Update Stage 2 plan based on findings**
   - If PDF → Use existing extraction code
   - If PostScript → Plan PS→PDF conversion
   - If other → Plan appropriate extraction method

---

## Troubleshooting Guide

### Issue: Capture server shows "Permission denied" on port 9100

**Solution**:
```powershell
# Try alternative port 9101
python -m src.capture_server --port 9101

# Update instruments to use port 9101 instead
```

### Issue: Instrument shows "Printer not found"

**Checklist**:
1. Verify laptop IP is correct: `ipconfig`
2. Ping laptop from another device: `ping [laptop-ip]`
3. Check Windows Firewall rule exists
4. Try disabling Windows Firewall temporarily (for testing only)
5. Ensure capture server is running (PowerShell window open)

### Issue: Connection received but no data

**Possible causes**:
- Instrument sent job but data is empty
- Check `captured` folder for 0-byte files
- Instrument may require special handshake
- Try printing different document type

### Issue: Format detected as "unknown"

**This is okay!** 
- We still captured the raw data
- Post-lab analysis will determine format
- Check first bytes: `Format-Hex captured\filename.bin | Select-Object -First 5`

### Issue: Captured file won't open

**Expected for some formats**:
- PostScript files need special viewer
- PCL files are printer commands, not viewable documents
- Document format and size for post-lab analysis

---

## Emergency Rollback

### If Something Goes Wrong

**Symptoms**:
- Production printing is disrupted
- Lab staff needs immediate restoration
- You need to leave urgently

**Quick Restore**:
1. **Stop capture server** (Ctrl+C)
2. **Restore Anton Paar** to original printer (use photo/notes)
3. **Restore UV Analyzer** to original printer
4. **Test both instruments** print to Ricoh
5. **Leave only when confirmed working**

**If you can't restore settings**:
- Ask lab staff for original printer IP
- Common lab printer IPs: 192.168.1.10, .20, .50, .100
- Set printer type to: RAW, port 9100

---

## Success Criteria Checklist

Before leaving lab, confirm:

- [ ] Captured at least 1 file from Anton Paar
- [ ] Captured at least 1 file from UV Analyzer  
- [ ] Both files > 0 bytes
- [ ] Format detected (even if "unknown")
- [ ] Anton Paar restored to Ricoh printer
- [ ] UV Analyzer restored to Ricoh printer
- [ ] Test prints successful from both instruments
- [ ] Documentation notes complete
- [ ] Photos taken of instrument screens
- [ ] Files copied to backup location

---

## Contact Information

**If issues arise during deployment**:
```
Technical Support: _______________
Lab Supervisor: _______________
IT Contact: _______________
Emergency: _______________
```

---

## Next Steps (Post-Lab)

After successful capture:

1. **Analyze captured files** (determine actual format)
2. **Test extraction** (can we get sample names and densities?)
3. **Plan Stage 2** (build full interception system)
4. **Update architecture** (based on discovered format)

The reconnaissance is the foundation for Stage 2 implementation.
