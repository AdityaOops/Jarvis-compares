# 📦 Installation Guide - Jarvis Compares Docker

**For Windows 10 Beginners** - Step-by-step guide with screenshots

---

## 🎯 What You Need

Before starting, make sure you have:
- ✅ Windows 10 (64-bit) Pro, Enterprise, or Education
- ✅ At least 4GB RAM (8GB recommended)
- ✅ At least 10GB free disk space
- ✅ Administrator access to your computer

---

## Step 1: Install Docker Desktop

### 1.1 Download Docker Desktop

1. Open your web browser (Chrome, Edge, Firefox)
2. Go to: **https://www.docker.com/products/docker-desktop**
3. Click the **"Download for Windows"** button
4. Wait for the file to download (about 500MB, takes 2-10 minutes depending on your internet)

### 1.2 Install Docker Desktop

1. Find the downloaded file (usually in `Downloads` folder)
   - File name: `Docker Desktop Installer.exe`
2. **Double-click** the installer file
3. If Windows asks "Do you want to allow this app to make changes?" → Click **"Yes"**
4. Installation wizard will appear:
   - Check ✅ **"Enable Hyper-V Windows Features"** (if shown)
   - Check ✅ **"Install required Windows components for WSL 2"**
   - Click **"Ok"** or **"Install"**
5. Wait for installation (takes 5-10 minutes)
6. When done, click **"Close and restart"** or **"Restart now"**
7. **Your computer will restart** - this is normal!

### 1.3 Start Docker Desktop (After Restart)

1. After your computer restarts, Docker Desktop should start automatically
2. If not, click **Start menu** → Search for **"Docker Desktop"** → Click it
3. Wait for Docker to start (you'll see a whale icon in your system tray)
4. First time setup:
   - You might see a tutorial → You can skip it or complete it
   - Accept the service agreement if prompted
5. When Docker is ready, you'll see: **"Docker Desktop is running"**

**✅ Docker is now installed!**

---

## Step 2: Verify Docker Installation

### 2.1 Open PowerShell

1. Press **Windows key + X**
2. Click **"Windows PowerShell"** or **"Terminal"**
3. A blue or black window will appear - this is PowerShell

### 2.2 Check Docker Version

In PowerShell, type this command and press **Enter**:

```powershell
docker --version
```

**You should see something like:**
```
Docker version 24.0.7, build xyz123
```

If you see this, Docker is working! ✅

**If you see an error:**
- Make sure Docker Desktop is running (check system tray for whale icon)
- Restart Docker Desktop
- Restart your computer
- See [Troubleshooting](#troubleshooting) section below

---

## Step 3: Download Jarvis Compares Files

### Option A: If You Have the ZIP File

1. Locate the `jarvis-compares-docker.zip` file
2. **Right-click** on it → **"Extract All..."**
3. Choose where to extract (e.g., `C:\Users\YourName\Documents\`)
4. Click **"Extract"**
5. A new folder called `jarvis-compares-docker` will be created

### Option B: If You Have Individual Files

1. Create a new folder:
   - Open **File Explorer** (Windows key + E)
   - Go to `C:\Users\YourName\Documents\`
   - Right-click → **"New"** → **"Folder"**
   - Name it: `jarvis-compares-docker`
2. Copy all Jarvis Compares files into this folder

**Your folder should contain:**
```
jarvis-compares-docker/
├── README.md
├── Dockerfile
├── docker compose.yml
├── requirements.txt
├── app/
├── docs/
└── input/ (created automatically)
```

---

## Step 4: Navigate to Project Folder

### 4.1 Open PowerShell in the Correct Location

**Method 1 (Easy):**
1. Open **File Explorer** (Windows key + E)
2. Navigate to your `jarvis-compares-docker` folder
3. Click in the **address bar** (top of window where it shows the path)
4. Type: `powershell` and press **Enter**
5. PowerShell opens in that exact folder!

**Method 2 (Command Line):**
1. Open PowerShell (Windows key + X → Windows PowerShell)
2. Type this command (change the path if needed):
   ```powershell
   cd C:\Users\YourName\Documents\jarvis-compares-docker
   ```
3. Press **Enter**

### 4.2 Verify You're in the Right Place

Type this command:
```powershell
dir
```

You should see files like:
- `README.md`
- `Dockerfile`
- `docker compose.yml`
- `app` (folder)

If you don't see these, you're in the wrong folder. Go back to Step 4.1.

---

## Step 5: Build and Start Jarvis Compares

### 5.1 Build the Docker Image

In PowerShell (in the `jarvis-compares-docker` folder), type:

```powershell
docker compose up -d --build
```

Press **Enter**.

**What happens:**
1. Docker reads the configuration files
2. Downloads necessary components (Python, libraries)
3. Builds the Jarvis Compares container
4. Starts the container

**This takes 5-15 minutes the first time** (downloading about 500MB-1GB).

You'll see lots of text scrolling by - this is normal!

When done, you'll see:
```
✅ Container jarvis-compares  Started
```

### 5.2 Verify Container is Running

Type this command:
```powershell
docker ps
```

You should see a table with a row for `jarvis-compares`. 

**Important columns:**
- **STATUS**: Should say "Up X seconds" or "Up X minutes"
- **PORTS**: Should show `0.0.0.0:5000->5000/tcp`

**✅ If you see this, Jarvis Compares is running!**

---

## Step 6: Access Jarvis Compares

### 6.1 Open Web Interface

1. Open your web browser (Chrome, Edge, Firefox)
2. Type this in the address bar: **http://localhost:5000**
3. Press **Enter**

**You should see the Jarvis Compares web page!** 🎉

If the page doesn't load immediately:
- Wait 30-60 seconds (container might still be starting)
- Refresh the page (F5)
- Check that Docker Desktop is running

### 6.2 Test It Out

1. Prepare two PDF files you want to compare
2. Click **"Choose File"** for Old Document
3. Select your first PDF
4. Click **"Choose File"** for New Document
5. Select your second PDF
6. Click **"🚀 Compare Documents"**
7. Wait for processing (takes 30 seconds to several minutes depending on file size)
8. Download your results!

---

## 📁 File Locations (Important!)

### Where to Put Your PDFs

Put your PDF files in the `input` folder:

**Full Path Example:**
```
C:\Users\YourName\Documents\jarvis-compares-docker\input\
```

The `input` folder is created automatically when you start the container.

### Where to Find Results

Results appear in the `output` folder inside `input`:

**Full Path Example:**
```
C:\Users\YourName\Documents\jarvis-compares-docker\input\output\
```

Each comparison creates a folder with timestamp, containing:
- `comparison_marked.pdf` - Visual comparison with RED rectangles
- `comparison_report.xlsx` - Detailed Excel report

---

## 🛠️ Managing Jarvis Compares

### Starting Jarvis Compares

If you've stopped Jarvis Compares or restarted your computer:

1. Open PowerShell in `jarvis-compares-docker` folder
2. Run:
   ```powershell
   docker compose up -d
   ```
3. Wait 10-30 seconds
4. Access at: http://localhost:5000

### Stopping Jarvis Compares

1. Open PowerShell in `jarvis-compares-docker` folder
2. Run:
   ```powershell
   docker compose down
   ```

This stops the container and frees up system resources.

### Viewing Logs (See What's Happening)

```powershell
docker logs jarvis-compares
```

Or follow logs in real-time:
```powershell
docker logs jarvis-compares -f
```
(Press Ctrl+C to stop following)

### Restarting Jarvis Compares

```powershell
docker compose restart
```

### Checking Status

```powershell
docker ps
```

If `jarvis-compares` appears in the list → It's running ✅  
If it doesn't appear → It's stopped ❌

---

## 🔧 Troubleshooting

### Docker Desktop Won't Start

**Symptoms:** Docker Desktop icon shows error, or won't start

**Solutions:**
1. **Check virtualization is enabled in BIOS:**
   - Restart computer
   - Enter BIOS (usually F2, F10, or Del key during startup)
   - Look for "Virtualization" or "VT-x" or "AMD-V"
   - Enable it
   - Save and exit BIOS

2. **Enable Hyper-V (Windows 10 Pro/Enterprise):**
   - Open **Control Panel**
   - → **Programs**
   - → **Turn Windows features on or off**
   - Check ✅ **Hyper-V**
   - Click OK
   - Restart computer

3. **Update Windows:**
   - Open **Settings** (Windows key + I)
   - → **Update & Security**
   - → **Check for updates**
   - Install all updates
   - Restart computer

### "docker: command not found"

**Solution:**
1. Make sure Docker Desktop is running (check system tray)
2. Restart Docker Desktop
3. Close and reopen PowerShell
4. Restart computer

### Port 5000 Already in Use

**Symptoms:** Error says "port 5000 is already allocated"

**Solution:**
1. Open `docker compose.yml` file in Notepad
2. Find line: `- "5000:5000"`
3. Change to: `- "5001:5000"` (or any unused port like 8080, 8888)
4. Save file
5. Restart container:
   ```powershell
   docker compose down
   docker compose up -d
   ```
6. Access at new port: http://localhost:5001

### Web Page Won't Load

**Solutions:**
1. **Wait 1-2 minutes** after starting (first time takes longer)
2. **Check container is running:**
   ```powershell
   docker ps
   ```
3. **Check logs for errors:**
   ```powershell
   docker logs jarvis-compares
   ```
4. **Restart container:**
   ```powershell
   docker compose restart
   ```
5. **Try different browser** (Chrome, Edge, Firefox)

### Container Keeps Stopping

**Solutions:**
1. **Check logs:**
   ```powershell
   docker logs jarvis-compares
   ```
2. **Rebuild container:**
   ```powershell
   docker compose down
   docker compose up -d --build
   ```
3. **Increase Docker memory:**
   - Open Docker Desktop
   - Click Settings (gear icon)
   - → Resources
   - Increase Memory to 4GB or more
   - Click "Apply & Restart"

### Can't Access Files in Input Folder

**Solution:**
1. Make sure files are in: `jarvis-compares-docker\input\`
2. Check file permissions (right-click → Properties → Security)
3. Restart container:
   ```powershell
   docker compose restart
   ```

### Out of Disk Space

**Solution:**
1. **Clean up Docker:**
   ```powershell
   docker system prune -a
   ```
   Type `y` when asked to confirm
2. **Delete old results:**
   - Go to `jarvis-compares-docker\input\output\`
   - Delete old comparison folders

---

## 📚 Next Steps

Now that Jarvis Compares is installed:

1. ✅ **Try the Web Interface:** [Web Usage Guide](03_USAGE_WEB.md)
2. ✅ **Learn Command Line:** [CLI Usage Guide](02_USAGE_CLI.md)
3. ✅ **Read Troubleshooting:** [Troubleshooting Guide](04_TROUBLESHOOTING.md)

---

## 💡 Tips for Beginners

1. **Keep Docker Desktop Running:**
   - Docker Desktop must be running for Jarvis Compares to work
   - You'll see a whale icon in the system tray when it's running

2. **One Command to Remember:**
   ```powershell
   docker compose up -d
   ```
   This starts everything!

3. **Bookmark the Web Page:**
   - Bookmark http://localhost:5000 in your browser
   - Easy access whenever you need it

4. **Create Desktop Shortcut:**
   - Right-click `jarvis-compares-docker` folder
   - Send to → Desktop (create shortcut)
   - Quick access to your files

5. **Regular Cleanup:**
   - Delete old results from `input\output\` folder
   - Keeps your disk space free

---

## 🆘 Still Having Issues?

If you're still stuck:

1. **Read the logs:**
   ```powershell
   docker logs jarvis-compares
   ```

2. **Check Docker Desktop:**
   - Open Docker Desktop
   - Check for error messages
   - Make sure it says "Running"

3. **Restart everything:**
   ```powershell
   docker compose down
   docker system prune -f
   docker compose up -d --build
   ```

4. **Last resort - Complete reset:**
   ```powershell
   docker compose down -v
   docker system prune -a -f
   docker compose up -d --build
   ```

---

**🎉 Congratulations! Jarvis Compares is now installed!**

Ready to use it? → [Web Interface Guide](03_USAGE_WEB.md)
