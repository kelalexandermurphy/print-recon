# Quick Start - Laboratory Field Guide

**Print this page and bring to lab**

---

## Before You Leave for Lab

- [ ] Laptop has print-recon folder on Desktop
- [ ] Python 3.8+ installed
- [ ] Tested: `cd Desktop\print-recon && pytest tests/`
- [ ] Printed: LABORATORY_WORKFLOW.md
- [ ] Printed: docs/LAB_CHECKLIST.md
- [ ] Printed: This page
- [ ] Brought: Network cable, USB drive, camera

---

## In the Lab (60 minutes)

### Setup (10 minutes)

**1. Connect to network**
```powershell
# Note your IP address
ipconfig
# Write here: ___.___.___.___ 
```

**2. Open firewall** (PowerShell as Admin)
```powershell
New-NetFirewallRule -DisplayName "Print Capture RAW 9100" -Direction Inbound -LocalPort 9100 -Protocol TCP -Action Allow
```

**3. Start server**
```powershell
cd Desktop\print-recon
python -m src.capture_server
# Don't close this window!
```

---

### Anton Paar (15 minutes)

**Before changing anything:**
- 📸 **PHOTO of current printer settings**

**Configure:**
1. Menu → Settings → Printer
2. Change to: Network Printer
3. IP: [Your Laptop IP from above]
4. Port: 9100
5. Save

**Original settings (write down):**
```
Type: _______________
IP: ___.___.___.___ 
Port: _____
```

**Test:** Print one measurement

**Expected in server window:**
```
[Connection from ...]
[Format detected: ...]
[Saved to: ...]
```

---

### UV Analyzer (15 minutes)

**Before changing anything:**
- 📸 **PHOTO of current printer settings**

**Configure:**
1. Settings → Printer
2. Network Printer
3. IP: [Your Laptop IP]
4. Port: 9100
5. Save

**Original settings (write down):**
```
Type: _______________
IP: ___.___.___.___ 
Port: _____
```

**Test:** Print one report

---

### Verify (5 minutes)

**In server window:** Press Ctrl+C

**Check files:**
```powershell
cd captured
dir
# Should see 2+ files
```

**Document:**
```
Anton Paar: Format = ___________, Size = _____ KB
UV Analyzer: Format = ___________, Size = _____ KB
```

---

### ⚠️ RESTORE (15 minutes) - CRITICAL!

**Anton Paar:**
1. Settings → Printer
2. Restore original settings (use photo/notes)
3. **TEST PRINT** → Check Ricoh printer ✓

**UV Analyzer:**
1. Settings → Printer
2. Restore original settings (use photo)
3. **TEST PRINT** → Check Ricoh printer ✓

**Both must print to Ricoh before you leave!**

---

## Success Checklist

- [ ] 2+ files captured in `captured/` folder
- [ ] Formats detected (PDF/PS/PCL/other)
- [ ] Anton Paar restored and printing to Ricoh
- [ ] UV Analyzer restored and printing to Ricoh
- [ ] Files copied to USB drive
- [ ] Photos of instrument screens taken
- [ ] Notes completed

---

## Emergency Contacts

```
Lab Supervisor: _______________
IT Support: _______________
Phone: _______________
```

---

## Troubleshooting

**"Printer not found"**
- Check IP in server window matches IP configured on instrument
- Verify firewall rule: `Get-NetFirewallRule -DisplayName "Print Capture RAW 9100"`
- Ping laptop from another device

**Server not starting**
- Port already in use? Try: `python -m src.capture_server --port 9101`
- Then configure instruments to use port 9101

**Can't remember original printer settings**
- Check photos on camera
- Ask lab staff for Ricoh printer IP
- Common: 192.168.1.10 or 192.168.1.20, port 9100

---

## After Lab

Copy `captured/` folder to development machine and analyze files.

See **DEPLOYMENT_SUMMARY.md** for next steps.
