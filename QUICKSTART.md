# 🚀 QUICK START - Jarvis Compares Docker

**For Complete Beginners - Get Running in 15 Minutes**

---

## ⏱️ Time Required

- **If Docker already installed:** 5 minutes
- **If need to install Docker:** 15-30 minutes

---

## ✅ Step 1: Install Docker Desktop (10-15 min)

### Download:
1. Go to: **https://www.docker.com/products/docker-desktop**
2. Click **"Download for Windows"**
3. Wait for download (500 MB)

### Install:
1. Run the installer
2. Check ✅ all boxes
3. Click "Install"
4. Restart your computer when done
5. Docker Desktop starts automatically after restart

### Verify:
1. Look for whale icon 🐳 in system tray (bottom right)
2. Icon should be steady (not spinning)

**✅ Docker installed!**

---

## 📁 Step 2: Setup Files (2 min)

### Extract ZIP:
1. Find `jarvis-compares-docker.zip`
2. Right-click → "Extract All"
3. Choose location (e.g., Desktop or Documents)
4. Click "Extract"

**You should now have a folder:** `jarvis-compares-docker`

---

## 🚀 Step 3: Start Jarvis Compares (3 min)

### Open PowerShell in Project Folder:
1. Open File Explorer
2. Navigate to `jarvis-compares-docker` folder
3. Click in the address bar (top)
4. Type: `powershell`
5. Press Enter

**PowerShell opens!**

### Start Container:
In PowerShell, type:
```powershell
docker compose up -d --build
```
(Note: Modern Docker uses `docker compose` - two words, no hyphen!)

Press Enter.

**First time takes 5-15 minutes** (downloads everything needed)

You'll see lots of text - this is normal! ✅

**When you see:** `✅ Container jarvis-compares Started`  
**→ Ready to use!**

---

## 🌐 Step 4: Open Web Interface (30 sec)

1. Open any web browser (Chrome, Edge, Firefox)
2. Type: **http://localhost:5000**
3. Press Enter

**You should see Jarvis Compares page!** 🎉

---

## 📄 Step 5: Compare Your First Documents (2 min)

### Upload Files:
1. Click **"Choose File"** under "Old/Original Document"
2. Select your first PDF
3. Click **"Choose File"** under "New/Revised Document"
4. Select your second PDF

### Start Comparison:
1. Click **"🚀 Compare Documents"** button
2. Wait (30 sec - 5 min depending on file size)
3. Progress bar shows status

### Download Results:
1. Click **"📑 Download Marked PDF"** → Get visual comparison
2. Click **"📊 Download Excel Report"** → Get detailed report

**Done!** 🎉

---

## 📍 Where Are My Files?

### Put PDFs here:
```
jarvis-compares-docker\input\
```

### Get results here:
```
jarvis-compares-docker\input\output\TIMESTAMP\
```

---

## 🛑 How to Stop

When you're done:
```powershell
docker compose down
```

---

## 🔄 How to Start Again Later

1. Open PowerShell in `jarvis-compares-docker` folder
2. Run:
   ```powershell
   docker compose up -d
   ```
3. Wait 30 seconds
4. Open: http://localhost:5000

---

## 🆘 Troubleshooting Quick Fixes

### Web page won't load?
- Wait 1-2 minutes after starting
- Press F5 to refresh
- Check Docker Desktop is running (whale icon in tray)

### Docker won't start?
- Restart computer
- Make sure you have Windows 10 Pro/Enterprise/Education
- Or Windows 10 Home with version 2004+

### Port 5000 error?
1. Open `docker compose.yml` in Notepad
2. Change `"5000:5000"` to `"5001:5000"`
3. Save file
4. Run: `docker compose down` then `docker compose up -d`
5. Access at: http://localhost:5001

### Need more help?
See: [Full Troubleshooting Guide](docs/04_TROUBLESHOOTING.md)

---

## 📚 Next Steps

**Beginner? Start here:**
1. ✅ [Installation Guide](docs/01_INSTALLATION_GUIDE.md) - Detailed setup with screenshots
2. ✅ [Web Interface Guide](docs/03_USAGE_WEB.md) - How to use the web UI

**Advanced users:**
1. ✅ [CLI Guide](docs/02_USAGE_CLI.md) - Command line usage
2. ✅ [Troubleshooting](docs/04_TROUBLESHOOTING.md) - Fix any issues

---

## 💡 Daily Usage

**Every time you want to use Jarvis Compares:**

1. Make sure Docker Desktop is running (🐳 in system tray)
2. Open browser: http://localhost:5000
3. Upload files
4. Compare
5. Download results

**That's it!** ✨

---

## ⚙️ Settings Explained

### DPI (Resolution):
- **150** = Fast but lower quality
- **200** = Default - balanced ✅ Recommended
- **300** = High quality but slower

### Sensitivity:
- **0.10** = Very sensitive (catches tiny changes)
- **0.15** = Default - balanced ✅ Recommended
- **0.25** = Less sensitive (major changes only)

**Tip:** Start with defaults, adjust if needed!

---

## 🎯 What You Get

### Marked PDF:
- Side-by-side comparison
- RED rectangles around every change
- Original | Revised | Marked with changes

### Excel Report:
- List of all changes
- Page numbers
- Change types
- Details and previews

---

## 🎓 Remember

1. **Docker must be running** - Check for whale icon 🐳
2. **First start is slow** - Downloads packages (one-time)
3. **Large files take time** - Be patient
4. **Keep results organized** - Clean up old comparisons
5. **Default settings work great** - Don't overthink it!

---

**🎉 That's it! You're ready to compare documents!**

**Questions?** Check the full [README](README.md) or [Troubleshooting Guide](docs/04_TROUBLESHOOTING.md)
