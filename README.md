# 🤖 JARVIS COMPARES - Docker Edition

**Engineering Document Comparison Tool with RED Rectangle Markup**

Compare PDF and JPEG engineering documents (P&ID diagrams, technical drawings, CAD exports) and automatically mark all changes with bold RED rectangles.

---

## 🎯 What This Does

Takes two documents (old vs new) and gives you:
- **Visual PDF** with RED rectangles around every change
- **Excel Report** with detailed change list
- **Side-by-side comparison** of original, revised, and marked versions

---

## 📦 What's Inside This Package

```
jarvis-compares-docker/
├── README.md                           ← You are here! Start here
├── Dockerfile                          ← Docker container blueprint
├── docker compose.yml                  ← Easy Docker startup file
├── requirements.txt                    ← Python dependencies
│
├── app/
│   ├── compare_engineering_docs.py    ← Main comparison engine (CLI)
│   ├── web_app.py                     ← Web interface (Flask)
│   ├── templates/
│   │   └── index.html                 ← Web UI page
│   └── static/
│       └── style.css                  ← Web UI styling
│
├── docs/
│   ├── 01_INSTALLATION_GUIDE.md       ← How to install Docker & setup
│   ├── 02_USAGE_CLI.md                ← How to use command-line
│   ├── 03_USAGE_WEB.md                ← How to use web interface
│   └── 04_TROUBLESHOOTING.md          ← Fix common problems
│
└── input/                              ← PUT YOUR PDFs HERE (auto-created)
    └── output/                         ← GET YOUR RESULTS HERE (auto-created)
```

---

## 🚀 Quick Start (3 Steps)

### Step 1: Install Docker Desktop
Download and install Docker Desktop for Windows 10:
👉 https://www.docker.com/products/docker-desktop

### Step 2: Start Jarvis Compares
1. Open **PowerShell** or **Command Prompt**
2. Navigate to this folder: `cd C:\path\to\jarvis-compares-docker`
3. Run: `docker compose up -d`
4. Wait 1-2 minutes for setup

### Step 3: Use It!

**Web Interface (Easiest):**
- Open browser: http://localhost:5000
- Drag & drop your 2 PDFs
- Click "Compare Documents"
- Download results

**Command Line:**
```bash
docker exec jarvis-compares python /app/compare_engineering_docs.py /input/old.pdf /input/new.pdf
```

---

## 📚 Full Documentation

**New to Docker?** Start here:
1. **[Installation Guide](docs/01_INSTALLATION_GUIDE.md)** - Install Docker Desktop step-by-step
2. **[Web Interface Guide](docs/03_USAGE_WEB.md)** - Use the web UI (recommended for beginners)
3. **[CLI Guide](docs/02_USAGE_CLI.md)** - Use command-line interface
4. **[Troubleshooting](docs/04_TROUBLESHOOTING.md)** - Fix common issues

---

## 🎓 Two Ways to Use Jarvis Compares

### Method 1: Web Interface (Recommended for Beginners)
✅ **Easy** - Just drag and drop files  
✅ **Visual** - See progress in browser  
✅ **No commands** - Click buttons only  

**How to use:**
1. Open: http://localhost:5000
2. Upload old PDF
3. Upload new PDF
4. Click "Compare"
5. Download results

👉 **[Full Web Guide](docs/03_USAGE_WEB.md)**

---

### Method 2: Command Line (For Advanced Users)
✅ **Fast** - Process multiple files  
✅ **Scriptable** - Automate comparisons  
✅ **Flexible** - Custom settings  

**How to use:**
```bash
# Basic comparison
docker exec jarvis-compares python /app/compare_engineering_docs.py /input/old.pdf /input/new.pdf

# High resolution
docker exec jarvis-compares python /app/compare_engineering_docs.py /input/old.pdf /input/new.pdf --dpi 300

# More sensitive detection
docker exec jarvis-compares python /app/compare_engineering_docs.py /input/old.pdf /input/new.pdf --sensitivity 0.10
```

👉 **[Full CLI Guide](docs/02_USAGE_CLI.md)**

---

## 📁 Shared Folders (Windows)

Your computer and Docker share these folders:

| Windows Folder | Docker Sees It As | Purpose |
|---------------|-------------------|---------|
| `jarvis-compares-docker/input/` | `/input/` | Put PDFs here |
| `jarvis-compares-docker/input/output/` | `/output/` | Get results here |

**Example:**
- You put: `C:\jarvis-compares-docker\input\drawing_v1.pdf`
- Docker sees: `/input/drawing_v1.pdf`
- Results appear: `C:\jarvis-compares-docker\input\output\comparison_marked.pdf`

---

## 🎛️ Container Management

### Start Jarvis Compares
```bash
docker compose up -d
```

### Stop Jarvis Compares
```bash
docker compose down
```

### Check if Running
```bash
docker ps
```
(Should see "jarvis-compares" in the list)

### View Logs (See What It's Doing)
```bash
docker logs jarvis-compares
```

### Restart Container
```bash
docker compose restart
```

---

## 🔧 Settings You Can Change

Edit `docker compose.yml` to customize:

```yaml
environment:
  - DEFAULT_DPI=200        # Change to 300 for higher quality
  - DEFAULT_SENSITIVITY=0.15  # Lower = more sensitive (0.10 - 0.30)
```

After changing, restart:
```bash
docker compose down
docker compose up -d
```

---

## 🆘 Common Issues

### "Docker not found"
➡️ Install Docker Desktop: https://www.docker.com/products/docker-desktop

### "Port 5000 already in use"
➡️ Change port in `docker compose.yml`:
```yaml
ports:
  - "5001:5000"  # Use 5001 instead
```

### "Cannot access files"
➡️ Make sure files are in `jarvis-compares-docker/input/` folder

### Web page won't load
➡️ Wait 1-2 minutes after starting, then try: http://localhost:5000

👉 **[Full Troubleshooting Guide](docs/04_TROUBLESHOOTING.md)**

---

## 📊 What You Get (Outputs)

### 1. Marked PDF (`comparison_marked.pdf`)
- **Left column**: Original document
- **Middle column**: Revised document
- **Right column**: Revised with RED rectangles around changes

### 2. Excel Report (`comparison_report.xlsx`)
- List of all changes
- Page numbers
- Change types (text, visual, table)
- Similarity scores

---

## 🎯 Supported Documents

- **P&ID Diagrams** ✅
- **Technical Drawings** ✅
- **Electrical Schematics** ✅
- **CAD Exports** ✅
- **Engineering Specifications** ✅
- **Multi-page PDFs** ✅
- **JPEG/PNG Images** ✅
- **Scanned Documents** ✅

---

## 💡 Tips for Best Results

1. **Use high-quality PDFs** - Better input = better output
2. **Start with default settings** - Then adjust if needed
3. **Check both outputs** - PDF for visual review, Excel for details
4. **Test on sample pages first** - Before processing large documents

---

## 🏗️ Built With

- **Python 3.11** - Programming language
- **OpenCV** - Computer vision for change detection
- **Flask** - Web interface
- **Docker** - Containerization
- **Poppler** - PDF processing

---

## 📝 Version

**Version:** 1.0  
**Docker Image:** jarvis-compares:latest  
**Python:** 3.11  
**Last Updated:** November 2025

---

## 🎓 Learn More

- **Docker Basics**: https://docs.docker.com/get-started/
- **What is Docker?**: https://www.docker.com/why-docker
- **Docker Desktop Help**: https://docs.docker.com/desktop/

---

## 🤝 Support

Having issues? Check these in order:

1. **[Troubleshooting Guide](docs/04_TROUBLESHOOTING.md)** - Common fixes
2. **Docker logs**: `docker logs jarvis-compares`
3. **Container status**: `docker ps -a`
4. **Restart**: `docker compose restart`

---

**Ready to start?** 👉 Open **[Installation Guide](docs/01_INSTALLATION_GUIDE.md)**
