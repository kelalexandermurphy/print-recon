# Laboratory Deployment Checklist

**Date**: ___________  
**Lab Location**: ___________  
**Technician**: ___________

---

## Pre-Deployment (Before Arrival)

- [ ] Windows laptop prepared
- [ ] Python 3.8+ installed
- [ ] print-recon repository downloaded
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Server tested locally
- [ ] This checklist printed
- [ ] Notepad/pen for notes
- [ ] Camera/phone ready for photos
- [ ] Network cable (if needed)
- [ ] USB drive for backup

---

## Network Setup (Lab)

- [ ] Connected to lab network (Ethernet or WiFi)
- [ ] Verified IP address: `___.___.___.___ `
- [ ] Verified network connectivity (`ping 8.8.8.8`)
- [ ] Opened Windows Firewall port 9100
- [ ] Confirmed firewall rule exists

**Network Details:**
```
Laptop IP: ___.___.___.___ 
Subnet: ___.___.___.___
Gateway: ___.___.___.___
DNS: ___.___.___.___
```

---

## Capture Server

- [ ] Navigated to print-recon folder
- [ ] Started server: `python -m src.capture_server`
- [ ] Server displayed IP address
- [ ] IP matches laptop IP
- [ ] PowerShell window kept open

**Server Configuration:**
```
Advertised IP: ___.___.___.___ 
Port: 9100
Output directory: captured/
```

---

## Anton Paar DMA 4500 M

### Before Configuration
- [ ] 📸 Photo of current printer settings taken
- [ ] Current settings documented below

**Original Settings:**
```
Printer Type: _______________
IP Address: ___.___.___.___ 
Port: _____
Name: _______________
```

### Configuration
- [ ] Accessed Settings menu
- [ ] Navigated to Printer settings
- [ ] Changed to Network/RAW printer
- [ ] Entered laptop IP: `___.___.___.___ `
- [ ] Entered port: `9100`
- [ ] Saved configuration
- [ ] Exited settings

### Test Print
- [ ] Triggered test print
- [ ] Watched for connection in server window
- [ ] File received confirmation seen
- [ ] File saved to captured folder

**Capture Results:**
```
Source IP: ___.___.___.___ 
File size: _______ bytes
Format detected: _______________
Filename: _______________________
Time: _______
```

---

## UV Sulphur Analyzer

### Before Configuration
- [ ] 📸 Photo of current printer settings taken
- [ ] Current settings documented below

**Original Settings:**
```
Printer Type: _______________
IP Address: ___.___.___.___ 
Port: _____
Name: _______________
```

### Configuration
- [ ] Accessed Settings menu
- [ ] Found Printer configuration
- [ ] Changed to Network printer
- [ ] Entered laptop IP: `___.___.___.___ `
- [ ] Entered port: `9100`
- [ ] Saved configuration
- [ ] Exited settings

### Test Print
- [ ] Triggered test print
- [ ] Connection received in server
- [ ] File saved confirmation
- [ ] Capture successful

**Capture Results:**
```
Source IP: ___.___.___.___ 
File size: _______ bytes
Format detected: _______________
Filename: _______________________
Time: _______
```

---

## Verification

- [ ] Stopped capture server (Ctrl+C)
- [ ] Checked captured folder
- [ ] At least 2 files present
- [ ] Files have appropriate extensions
- [ ] Files are not 0 bytes
- [ ] Opened files to verify content
- [ ] Files copied to backup location

**Captured Files:**
```
1. _____________________ (_____ KB) [Anton Paar]
2. _____________________ (_____ KB) [UV Analyzer]
```

---

## CRITICAL: Restoration

### Anton Paar Restoration
- [ ] Opened Settings → Printer
- [ ] Restored original IP address
- [ ] Restored original port
- [ ] Restored original printer type
- [ ] Saved settings
- [ ] **TEST PRINT TO RICOH SUCCESSFUL**

### UV Analyzer Restoration
- [ ] Opened Settings → Printer
- [ ] Restored original configuration
- [ ] Saved settings
- [ ] **TEST PRINT TO RICOH SUCCESSFUL**

### Final Verification
- [ ] Both instruments printing to Ricoh normally
- [ ] Test print from Anton Paar → Ricoh ✓
- [ ] Test print from UV Analyzer → Ricoh ✓
- [ ] Lab staff confirms normal operation
- [ ] No production workflow disrupted

---

## Post-Deployment

- [ ] All files copied to USB/cloud
- [ ] Documentation complete
- [ ] Photos organized
- [ ] Server stopped and laptop disconnected
- [ ] Lab area left clean
- [ ] Lab staff thanked
- [ ] Instruments confirmed operational

---

## Issues Encountered

**Document any problems here:**

```
Issue 1: _______________________________
Solution: _______________________________

Issue 2: _______________________________
Solution: _______________________________

Issue 3: _______________________________
Solution: _______________________________
```

---

## Emergency Contacts

```
Lab Supervisor: _______________
Phone: _______________

IT Support: _______________
Phone: _______________

Instrument Vendor: _______________
Phone: _______________
```

---

## Sign-off

**Deployment Completed By:**  
Name: _______________  
Signature: _______________  
Date/Time: _______________

**Verified By Lab Staff:**  
Name: _______________  
Signature: _______________  
Date/Time: _______________

---

## Notes

```
Additional observations, recommendations, or findings:

_________________________________________________

_________________________________________________

_________________________________________________

_________________________________________________

_________________________________________________
```
