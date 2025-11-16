# 🔧 Troubleshooting Guide - Jarvis Compares Docker

**Solutions to Common Problems - Beginner Friendly**

---

## 🆘 Quick Help Decision Tree

**Start here →**

1. **Can't install Docker Desktop?** → [Installation Issues](#installation-issues)
2. **Docker installed but won't start?** → [Docker Desktop Issues](#docker-desktop-issues)
3. **Container won't start?** → [Container Issues](#container-issues)
4. **Web page won't load?** → [Web Interface Issues](#web-interface-issues)
5. **Comparison fails or errors?** → [Comparison Issues](#comparison-issues)
6. **Performance is slow?** → [Performance Issues](#performance-issues)
7. **Files not accessible?** → [File Access Issues](#file-access-issues)

---

## 🐳 Installation Issues

### Problem: "Windows version not supported"

**Symptoms:**
- Installer says Windows 10 Home not supported
- Or: Installer requires Windows 10 Pro/Enterprise

**Solutions:**

**Option 1: Upgrade Windows (Recommended)**
1. Open Settings → Update & Security → Activation
2. Click "Go to Store"
3. Purchase Windows 10 Pro upgrade (~$100)

**Option 2: Use Docker Toolbox (Legacy)**
1. Uninstall Docker Desktop
2. Download Docker Toolbox: https://github.com/docker/toolbox/releases
3. Install Docker Toolbox
4. Use Docker Quickstart Terminal instead of PowerShell
5. Note: Different setup, older technology

**Option 3: Enable WSL 2 on Windows 10 Home**
1. Update to Windows 10 version 2004+ (free)
2. Enable WSL 2
3. Install Docker Desktop with WSL 2 backend

### Problem: "Virtualization disabled in BIOS"

**Symptoms:**
- Error about VT-x, AMD-V, or virtualization
- Docker won't start after installation

**Solution:**

**Enable virtualization in BIOS:**
1. Restart computer
2. Press BIOS key during startup:
   - Dell: F2 or F12
   - HP: F10 or Esc
   - Lenovo: F1 or F2
   - ASUS: F2 or Del
   - Others: Look for message during boot
3. Find virtualization setting:
   - Might be called: VT-x, AMD-V, Virtualization Technology, SVM
   - Usually in: Advanced → CPU Configuration
4. Set to **Enabled**
5. Save and exit (usually F10)
6. Computer restarts
7. Try Docker Desktop again

### Problem: "Hyper-V cannot be installed"

**Symptoms:**
- Error about Hyper-V during installation
- Windows 10 Home version

**Solution:**

**For Windows 10 Home:** Cannot use Hyper-V, use WSL 2 instead
1. Update Windows to version 2004 or newer
2. Install WSL 2:
   ```powershell
   wsl --install
   ```
3. Restart computer
4. Install Docker Desktop with WSL 2 backend

**For Windows 10 Pro/Enterprise:**
1. Open Control Panel
2. → Programs
3. → Turn Windows features on or off
4. Check ✅ Hyper-V
5. Click OK
6. Restart computer
7. Install Docker Desktop

---

## 🐋 Docker Desktop Issues

### Problem: Docker Desktop won't start

**Symptoms:**
- Whale icon shows error
- "Docker Desktop stopped" message

**Solutions:**

**Solution 1: Restart Docker Desktop**
1. Right-click Docker whale icon in system tray
2. Click "Quit Docker Desktop"
3. Wait 10 seconds
4. Start menu → Docker Desktop
5. Wait 1-2 minutes

**Solution 2: Restart computer**
- Sometimes a full restart fixes it

**Solution 3: Reset Docker Desktop**
1. Right-click whale icon → Troubleshoot
2. Click "Reset to factory defaults"
3. Confirm reset
4. Wait for reset (takes 5 minutes)
5. Start Docker Desktop

**Solution 4: Reinstall Docker Desktop**
1. Uninstall Docker Desktop:
   - Settings → Apps → Docker Desktop → Uninstall
2. Restart computer
3. Delete folders:
   - `C:\Program Files\Docker`
   - `C:\ProgramData\Docker`
   - `%APPDATA%\Docker`
4. Download fresh installer
5. Install again

### Problem: "WSL 2 installation is incomplete"

**Symptoms:**
- Docker Desktop shows WSL 2 error
- "WSL 2 kernel update" required

**Solution:**

1. Download WSL 2 kernel update:
   - Go to: https://aka.ms/wsl2kernel
   - Download: WSL2 Linux kernel update package
2. Run the installer
3. Restart Docker Desktop

### Problem: Docker Desktop uses too much memory/CPU

**Symptoms:**
- Computer is slow
- Task Manager shows Docker using lots of resources

**Solution:**

**Adjust resource limits:**
1. Open Docker Desktop
2. Click Settings (gear icon)
3. → Resources
4. Adjust sliders:
   - **CPUs:** Reduce to 2-4
   - **Memory:** Reduce to 2-4 GB
   - **Disk:** Keep at default
5. Click "Apply & Restart"

---

## 📦 Container Issues

### Problem: Container won't start

**Symptoms:**
- `docker compose up -d` fails
- Error messages about port or volume

**Solutions:**

**Check logs first:**
```powershell
docker logs jarvis-compares
```

**Solution 1: Port already in use**

Error: "port 5000 is already allocated"

Fix:
1. Open `docker compose.yml` in Notepad
2. Find line: `- "5000:5000"`
3. Change to: `- "5001:5000"`
4. Save file
5. Run: `docker compose down`
6. Run: `docker compose up -d`
7. Access at: http://localhost:5001

**Solution 2: Volume mount failed**

Error: "Error response from daemon: invalid mount config"

Fix:
1. Make sure `input` folder exists
2. Create it manually:
   ```powershell
   mkdir input
   mkdir input\output
   ```
3. Restart: `docker compose up -d`

**Solution 3: Build failed**

Error during `docker compose up --build`

Fix:
1. Check internet connection (needs to download packages)
2. Clear Docker cache:
   ```powershell
   docker system prune -a -f
   ```
3. Rebuild:
   ```powershell
   docker compose up -d --build
   ```

### Problem: Container keeps restarting

**Symptoms:**
- `docker ps` shows "Restarting" status
- Container appears, disappears, appears again

**Solution:**

**Check what's wrong:**
```powershell
docker logs jarvis-compares
```

Look for error messages at the end.

**Common causes:**

1. **Python error:**
   - Rebuild: `docker compose up -d --build`

2. **Port conflict:**
   - Change port in docker compose.yml

3. **Out of memory:**
   - Increase Docker memory (Settings → Resources)
   - Or reduce file sizes

### Problem: "Container not found"

**Symptoms:**
- `docker exec` says container doesn't exist
- `docker ps` shows nothing

**Solution:**

**Start the container:**
```powershell
cd C:\path\to\jarvis-compares-docker
docker compose up -d
```

**Wait 30-60 seconds, then check:**
```powershell
docker ps
```

Should see `jarvis-compares` in the list.

---

## 🌐 Web Interface Issues

### Problem: http://localhost:5000 won't load

**Symptoms:**
- Browser shows "Can't reach this page"
- Or "Connection refused"

**Solutions:**

**Solution 1: Wait and refresh**
1. Wait 1-2 minutes after starting container
2. Press F5 to refresh browser
3. Try again

**Solution 2: Check container is running**
```powershell
docker ps
```

Should show `jarvis-compares` with "Up" status.

If not:
```powershell
docker compose up -d
```

**Solution 3: Check correct port**

Look at `docker compose.yml` for port number:
- If `5000:5000` → use http://localhost:5000
- If `5001:5000` → use http://localhost:5001
- If `8080:5000` → use http://localhost:8080

**Solution 4: Try different browser**
- Chrome
- Edge
- Firefox

**Solution 5: Clear browser cache**
1. Ctrl+Shift+Delete
2. Clear browsing data
3. Try again

**Solution 6: Check firewall**
1. Windows Defender Firewall
2. Allow "Docker Desktop" through firewall
3. Or temporarily disable firewall to test

### Problem: Upload fails

**Symptoms:**
- File won't upload
- Error after clicking "Choose File"

**Solutions:**

**Check file size:**
- Maximum: 100 MB per file
- If larger, split PDF or reduce quality

**Check file type:**
- Must be: PDF, JPEG, PNG, TIFF, BMP
- If other format, convert to PDF first

**Check file name:**
- Avoid special characters: `& % $ # @`
- Use only: letters, numbers, dash, underscore
- Example good name: `drawing_rev_a.pdf`

**Check file isn't locked:**
- Close file if open in Adobe, browser, etc.
- Try copying file to new name

### Problem: Processing never completes

**Symptoms:**
- Progress bar stuck
- No error, just hangs

**Solutions:**

**Check logs:**
```powershell
docker logs jarvis-compares -f
```

Press Ctrl+C to stop following.

**Wait longer:**
- Large files take time
- High DPI = slower
- 50-page PDF at 300 DPI = 15-30 minutes

**Reduce settings:**
1. Refresh page
2. Upload again
3. Use DPI 150
4. Use Sensitivity 0.20
5. Try again

**Restart container:**
```powershell
docker compose restart
```

---

## ⚙️ Comparison Issues

### Problem: No changes detected (but there are changes)

**Symptoms:**
- Excel shows 0 changes
- PDF has no RED rectangles
- But you know documents differ

**Solutions:**

**Sensitivity too high:**
- Lower sensitivity: try 0.10 or 0.08
- Catches smaller differences

**DPI too low:**
- Increase DPI to 300
- Captures more detail

**Documents are same:**
- Double-check you uploaded correct files
- Compare file sizes, modification dates

**Wrong file format:**
- Some formats don't preserve details
- Try exporting as higher quality PDF

### Problem: Too many false positives

**Symptoms:**
- Hundreds of change regions
- RED rectangles everywhere
- Most aren't real changes

**Solutions:**

**Sensitivity too low:**
- Increase sensitivity: try 0.20 or 0.25
- Ignores noise

**Scanned documents:**
- Scan quality inconsistent
- Try higher DPI: 300
- Or reduce sensitivity: 0.25

**Compression artifacts:**
- PDF compression can cause noise
- Re-export PDFs with less compression

**Watermarks changed:**
- If watermark differs, will trigger changes
- Remove watermarks before comparing

### Problem: Comparison fails with error

**Symptoms:**
- Error message appears
- No results generated

**Solutions:**

**Check error message:**

**"Cannot read PDF"**
- PDF might be password-protected
- Remove password first
- Or PDF is corrupted - try opening in Adobe

**"Out of memory"**
- File too large or DPI too high
- Reduce DPI: try 150
- Or split PDF into smaller parts
- Or increase Docker memory (Settings → Resources)

**"File not found"**
- File not in `/input/` folder
- Check file path
- Make sure using Docker path: `/input/file.pdf`

**"Invalid file format"**
- Use supported formats: PDF, JPEG, PNG, TIFF, BMP
- Convert other formats to PDF first

**Check logs for details:**
```powershell
docker logs jarvis-compares
```

---

## 🐌 Performance Issues

### Problem: Very slow processing

**Symptoms:**
- Takes hours for small files
- Computer freezes

**Solutions:**

**Reduce DPI:**
- Try DPI 150 or even 100
- Significant speed increase

**Increase Docker resources:**
1. Docker Desktop → Settings → Resources
2. Increase CPUs to 4
3. Increase Memory to 4-8 GB
4. Apply & Restart

**Close other programs:**
- Free up RAM and CPU
- Close browser tabs, applications

**Process overnight:**
- For large files, start before sleep
- Let it run overnight

**Split large PDFs:**
1. Use PDF splitter tool
2. Process in batches
3. Combine results

### Problem: Computer runs hot/loud

**Symptoms:**
- Fans spinning fast
- Computer hot to touch

**This is normal for:**
- High DPI processing
- Large files
- Extended runs

**To reduce:**
- Lower DPI
- Process fewer pages at once
- Give computer breaks between comparisons
- Ensure good ventilation

---

## 📁 File Access Issues

### Problem: Can't find output files

**Symptoms:**
- Comparison complete but no files
- Can't locate results

**Solution:**

**Check correct folder:**
```
C:\Users\YourName\Documents\jarvis-compares-docker\input\output\
```

**Check timestamp folders:**
- Each comparison creates dated folder
- Format: `YYYYMMDD_HHMMSS`
- Example: `20251115_143025`

**Check inside timestamp folder:**
```
20251115_143025\
  ├── comparison_marked.pdf
  └── comparison_report.xlsx
```

**Use Recent Comparisons:**
- Open web interface
- Scroll to "Recent Comparisons"
- Click "Show Recent Results"
- Download from there

### Problem: Files won't open

**Symptoms:**
- PDF or Excel won't open
- Error opening file

**Solutions:**

**For PDF:**
- Install Adobe Reader (free)
- Or use browser to open
- Or use Edge (built into Windows)

**For Excel:**
- Install Microsoft Excel
- Or use free alternatives:
  - LibreOffice Calc
  - Google Sheets (upload to Drive)
- Or Excel Online (free, browser-based)

**File corrupted:**
- Re-run comparison
- Check if file is 0 bytes (if so, comparison failed)

### Problem: Permission denied errors

**Symptoms:**
- Can't save files
- Can't access input folder

**Solutions:**

**Check file permissions:**
1. Right-click `input` folder
2. Properties → Security
3. Make sure your user has "Full control"
4. Apply to all files/folders

**Run PowerShell as administrator:**
1. Right-click PowerShell
2. "Run as administrator"
3. Navigate to folder
4. Run docker commands

**File in use:**
- Close all PDFs/Excel files
- Try again

---

## 🔍 Advanced Troubleshooting

### Complete Reset (Nuclear Option)

**If nothing else works:**

```powershell
# Stop and remove everything
docker compose down -v

# Remove all Docker images and containers
docker system prune -a -f

# Rebuild from scratch
docker compose up -d --build
```

**Warning:** This deletes everything Docker-related. You'll need to rebuild.

### Check Docker System

**System info:**
```powershell
docker info
```

**Disk usage:**
```powershell
docker system df
```

**Clean up disk space:**
```powershell
docker system prune -a
```

### View Detailed Logs

**Container logs:**
```powershell
# Last 100 lines
docker logs jarvis-compares --tail 100

# Follow live
docker logs jarvis-compares -f

# With timestamps
docker logs jarvis-compares --timestamps
```

**Docker Desktop logs:**
1. Docker Desktop → Troubleshoot
2. Get support
3. View logs

---

## 📞 Getting More Help

### Before Asking for Help

**Gather this information:**

1. **Error message** (copy exact text)
2. **Docker version:** `docker --version`
3. **Container status:** `docker ps -a`
4. **Logs:** `docker logs jarvis-compares --tail 50`
5. **What you tried** already
6. **File details** (size, type, number of pages)

### Resources

**Docker Documentation:**
- https://docs.docker.com/desktop/troubleshoot/overview/

**Docker Forums:**
- https://forums.docker.com/

**Stack Overflow:**
- Tag: `docker`, `docker compose`

---

## ✅ Prevention Tips

**Avoid problems before they start:**

1. **Keep Docker updated:**
   - Docker Desktop → Check for updates

2. **Regular cleanup:**
   ```powershell
   docker system prune
   ```
   Run weekly or monthly

3. **Monitor disk space:**
   - Keep at least 10GB free
   - Docker needs space for images

4. **Restart Docker weekly:**
   - Prevents memory leaks
   - Fresh start

5. **Don't modify core files:**
   - Dockerfile, docker compose.yml
   - Unless you know what you're doing

6. **Backup important results:**
   - Copy output files elsewhere
   - Don't rely on `output` folder forever

7. **Use recommended settings:**
   - DPI 200, Sensitivity 0.15
   - These are tested and reliable

---

## 🎓 Understanding Error Messages

### Common Docker Errors

**"docker: command not found"**
- Docker not installed or not in PATH
- Restart computer or reinstall Docker

**"Cannot connect to Docker daemon"**
- Docker Desktop not running
- Start Docker Desktop

**"Permission denied"**
- Need administrator rights
- Or file/folder permissions issue

**"Port already in use"**
- Another service using port 5000
- Change port in docker compose.yml

**"No space left on device"**
- Disk full
- Clean up disk space and Docker: `docker system prune -a`

### Common Python Errors

**"ModuleNotFoundError"**
- Python package missing
- Rebuild container: `docker compose up -d --build`

**"FileNotFoundError"**
- File path wrong
- Check using Docker paths: `/input/file.pdf`

**"MemoryError"**
- Not enough RAM
- Reduce DPI or increase Docker memory

**"TimeoutError"**
- Processing took too long
- Reduce file size or DPI

---

**Still stuck? Double-check the [Installation Guide](01_INSTALLATION_GUIDE.md)!**
