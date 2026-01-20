# 🚀 START HERE

## What This Repository Does

Captures print jobs from laboratory instruments to determine what format they use (PDF, PostScript, PCL, etc.).

---

## ⚡ Quick Start (For Everyone)

**ONE COMMAND TO SET UP EVERYTHING:**

```bash
python setup.py
```

This automated script will:
1. ✅ Check Python version (needs 3.8+)
2. ✅ Install all dependencies
3. ✅ Configure Windows Firewall (port 9100)
4. ✅ Run tests to verify everything works (11 tests)
5. ✅ Create output directory
6. ✅ Display your IP address for instruments
7. ✅ Start the capture server

---

## 🤖 For AI Agents

**See:** [AI_AGENT_README.md](AI_AGENT_README.md)

The setup script is fully automated and reports success/failure for each step.

Expected outcome:
- All 11 tests pass
- Server starts and displays IP address
- Ready to capture print jobs

---

## 👤 For Human Users

**See:** [LABORATORY_WORKFLOW.md](LABORATORY_WORKFLOW.md) for complete 60-minute guide

**Quick reference:**
1. Run `python setup.py`
2. Note the IP address displayed
3. Configure instruments:
   - Anton Paar: Settings → Printer → Network → [IP]:9100
   - UV Analyzer: Settings → Printer → Network → [IP]:9100
4. Print test reports
5. Check `captured/` folder for files
6. **IMPORTANT**: Restore instruments to Ricoh printer before leaving!

---

## 📁 What Gets Captured

After instruments print, you'll have files like:

```
captured/
├── 2026-01-20_14-30-15_192.168.1.50.pdf    # From Anton Paar
└── 2026-01-20_14-48-22_192.168.1.51.pdf    # From UV Analyzer
```

These files tell you:
- What format the instruments use
- Whether text extraction is possible
- How to build the full system (Stage 2)

---

## 📖 Documentation Guide

**Choose your path:**

| I Am... | Read This |
|---------|-----------|
| 🤖 AI Agent | [AI_AGENT_README.md](AI_AGENT_README.md) |
| 👤 Going to lab | [LABORATORY_WORKFLOW.md](LABORATORY_WORKFLOW.md) |
| 📋 Want checklist | [docs/LAB_CHECKLIST.md](docs/LAB_CHECKLIST.md) |
| ⚡ Want quick reference | [QUICK_START_LAB.md](QUICK_START_LAB.md) |
| 🔧 Technical details | [README.md](README.md) |
| 📊 Post-deployment | [DEPLOYMENT_SUMMARY.md](DEPLOYMENT_SUMMARY.md) |

---

## ✅ Success Looks Like

After running `python setup.py`, you should see:

```
✓ Python 3.12.4 detected
✓ Dependencies installed successfully
✓ All tests passed (11/11)
✓ Output directory ready: captured/
✓ Port 9100 is available
✓ Firewall rule created successfully

Configure your instruments to print to:
  IP Address: 192.168.1.100
  Port: 9100
```

After test prints, you should see:

```
[Connection from 192.168.1.50]
[Received 245,678 bytes]
[Format detected: PDF (high confidence)]
[Saved to: captured/2026-01-20_14-30-15_192.168.1.50.pdf]
```

---

## ⚠️ Important Reminders

1. **Photo instrument settings** before changing them
2. **Restore instruments** to Ricoh printer before leaving lab
3. **Test print** from both after restoration
4. **Copy captured files** to backup location

---

## 🆘 Troubleshooting

### Setup fails?

```bash
python setup.py --check-only
```

This runs all checks without starting the server, showing exactly what failed.

### Need help?

See [AI_AGENT_README.md](AI_AGENT_README.md) "Troubleshooting" section for common issues and solutions.

---

## 🎯 Expected Timeline

- **Setup**: 2-5 minutes (run `python setup.py`)
- **Configure instruments**: 10 minutes each
- **Capture**: 1-2 minutes per print
- **Restore**: 10 minutes
- **Total**: ~45-60 minutes

---

## 📦 What's Included

```
print-recon/
├── setup.py                   ⭐ RUN THIS FIRST
├── AI_AGENT_README.md         🤖 For AI agents
├── LABORATORY_WORKFLOW.md     📋 Complete guide
├── QUICK_START_LAB.md         ⚡ Quick reference
├── src/                       💻 Python code
├── tests/                     ✅ 11 automated tests
└── captured/                  📁 Output directory
```

---

## 🚀 Ready?

Just run:

```bash
python setup.py
```

And follow the prompts!

---

*This is Stage 1 reconnaissance. After determining the format, proceed to Stage 2 (full interception system).*
