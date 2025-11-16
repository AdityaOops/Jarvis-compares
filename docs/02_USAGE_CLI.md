# 💻 Command Line Usage Guide - Jarvis Compares

**Using Jarvis Compares from PowerShell/Terminal**

---

## 🎯 When to Use Command Line vs Web Interface

### Use Web Interface (Easier):
- ✅ One-time comparisons
- ✅ New to Docker/command line
- ✅ Prefer visual interface
- ✅ Occasional use

### Use Command Line (More Powerful):
- ✅ Batch processing (multiple files)
- ✅ Automation/scripting
- ✅ Custom settings per file
- ✅ Integration with other tools
- ✅ Remote server access

---

## 📋 Prerequisites

Before using command line:

1. ✅ Docker Desktop is installed and running
2. ✅ Jarvis Compares container is running
3. ✅ You have PowerShell or Terminal open

**Check if container is running:**
```powershell
docker ps
```

You should see `jarvis-compares` in the list.

**If not running, start it:**
```powershell
cd C:\path\to\jarvis-compares-docker
docker compose up -d
```

---

## 🚀 Basic Usage

### Step 1: Put Your Files in the Input Folder

Copy your PDFs to:
```
C:\Users\YourName\Documents\jarvis-compares-docker\input\
```

Example files:
- `input\old_drawing.pdf`
- `input\new_drawing.pdf`

### Step 2: Run the Comparison

Open PowerShell and run:

```powershell
docker exec jarvis-compares python /app/compare_engineering_docs.py /input/old_drawing.pdf /input/new_drawing.pdf
```

### Step 3: Get Your Results

Results appear in:
```
C:\Users\YourName\Documents\jarvis-compares-docker\input\output\
```

Files:
- `comparison_marked.pdf` - Visual comparison with RED rectangles
- `comparison_report.xlsx` - Detailed Excel report

---

## 📝 Command Syntax Explained

### Basic Command Structure:

```powershell
docker exec jarvis-compares python /app/compare_engineering_docs.py [OLD_FILE] [NEW_FILE] [OPTIONS]
```

**Parts Explained:**
- `docker exec` - Run a command inside Docker
- `jarvis-compares` - Container name
- `python /app/compare_engineering_docs.py` - The comparison script
- `[OLD_FILE]` - Path to old/original document
- `[NEW_FILE]` - Path to new/revised document
- `[OPTIONS]` - Optional settings (DPI, sensitivity, etc.)

### File Paths:

**Important:** Inside Docker, paths use `/input/` not `C:\`

**Windows Path → Docker Path:**
```
C:\...\jarvis-compares-docker\input\file.pdf  →  /input/file.pdf
```

**Examples:**
```powershell
# Windows sees:
C:\Users\John\Documents\jarvis-compares-docker\input\drawing_v1.pdf

# Docker command uses:
docker exec jarvis-compares python /app/compare_engineering_docs.py /input/drawing_v1.pdf /input/drawing_v2.pdf
```

---

## ⚙️ Advanced Options

### Custom DPI (Resolution)

Higher DPI = Better quality but slower

```powershell
# Default DPI (200)
docker exec jarvis-compares python /app/compare_engineering_docs.py /input/old.pdf /input/new.pdf

# High quality (300 DPI)
docker exec jarvis-compares python /app/compare_engineering_docs.py /input/old.pdf /input/new.pdf --dpi 300

# Fast processing (150 DPI)
docker exec jarvis-compares python /app/compare_engineering_docs.py /input/old.pdf /input/new.pdf --dpi 150

# Very high quality (400 DPI) - slow!
docker exec jarvis-compares python /app/compare_engineering_docs.py /input/old.pdf /input/new.pdf --dpi 400
```

**DPI Recommendations:**
- **100-150:** Quick checks, draft quality
- **200:** Default - balanced (recommended)
- **300:** High quality technical drawings
- **400+:** Precision work (very slow)

### Custom Sensitivity

Lower sensitivity = Detects smaller changes

```powershell
# Default sensitivity (0.15)
docker exec jarvis-compares python /app/compare_engineering_docs.py /input/old.pdf /input/new.pdf

# More sensitive - catches small changes (0.10)
docker exec jarvis-compares python /app/compare_engineering_docs.py /input/old.pdf /input/new.pdf --sensitivity 0.10

# Less sensitive - only major changes (0.25)
docker exec jarvis-compares python /app/compare_engineering_docs.py /input/old.pdf /input/new.pdf --sensitivity 0.25

# Very sensitive - every tiny difference (0.05)
docker exec jarvis-compares python /app/compare_engineering_docs.py /input/old.pdf /input/new.pdf --sensitivity 0.05
```

**Sensitivity Recommendations:**
- **0.05-0.08:** Very sensitive - may have false positives
- **0.10-0.15:** Good for technical drawings (recommended)
- **0.15-0.20:** Balanced - default
- **0.25-0.40:** Less sensitive - only major changes

### Custom Output Directory

Save results to a specific folder:

```powershell
# Create project folder in output
docker exec jarvis-compares python /app/compare_engineering_docs.py /input/old.pdf /input/new.pdf --output-dir /output/project1

# Results will be in: input\output\project1\
```

### Combine Multiple Options

```powershell
# High quality + very sensitive
docker exec jarvis-compares python /app/compare_engineering_docs.py /input/old.pdf /input/new.pdf --dpi 300 --sensitivity 0.10

# Fast + less sensitive
docker exec jarvis-compares python /app/compare_engineering_docs.py /input/old.pdf /input/new.pdf --dpi 150 --sensitivity 0.25

# Custom everything
docker exec jarvis-compares python /app/compare_engineering_docs.py /input/drawing_v1.pdf /input/drawing_v2.pdf --dpi 250 --sensitivity 0.12 --output-dir /output/my_project
```

---

## 📊 Real-World Examples

### Example 1: P&ID Diagram Comparison

**Scenario:** Comparing two P&ID diagrams, need high accuracy

```powershell
docker exec jarvis-compares python /app/compare_engineering_docs.py /input/pid_rev_a.pdf /input/pid_rev_b.pdf --dpi 300 --sensitivity 0.12
```

**Why these settings:**
- DPI 300: Captures symbol details
- Sensitivity 0.12: Balances detection vs noise

### Example 2: Quick Draft Comparison

**Scenario:** Quick check of two versions

```powershell
docker exec jarvis-compares python /app/compare_engineering_docs.py /input/draft_v1.pdf /input/draft_v2.pdf --dpi 150 --sensitivity 0.20
```

**Why these settings:**
- DPI 150: Fast processing
- Sensitivity 0.20: Only significant changes

### Example 3: CAD Drawing with Fine Details

**Scenario:** Precise CAD export comparison

```powershell
docker exec jarvis-compares python /app/compare_engineering_docs.py /input/cad_old.pdf /input/cad_new.pdf --dpi 400 --sensitivity 0.08
```

**Why these settings:**
- DPI 400: Maximum detail preservation
- Sensitivity 0.08: Catches dimension changes

### Example 4: Batch Processing Multiple Files

**Scenario:** Compare multiple document pairs

Create a PowerShell script (`compare_all.ps1`):

```powershell
# compare_all.ps1 - Compare multiple document pairs

# Document pair 1
docker exec jarvis-compares python /app/compare_engineering_docs.py /input/spec_v1.pdf /input/spec_v2.pdf --output-dir /output/specs

# Document pair 2
docker exec jarvis-compares python /app/compare_engineering_docs.py /input/drawing_a.pdf /input/drawing_b.pdf --output-dir /output/drawings

# Document pair 3
docker exec jarvis-compares python /app/compare_engineering_docs.py /input/pid_old.pdf /input/pid_new.pdf --output-dir /output/pids --dpi 300

Write-Host "All comparisons complete!"
```

**Run the script:**
```powershell
.\compare_all.ps1
```

### Example 5: Image Files (JPEG/PNG)

**Scenario:** Compare scanned images or screenshots

```powershell
docker exec jarvis-compares python /app/compare_engineering_docs.py /input/scan_before.jpg /input/scan_after.jpg --dpi 200
```

**Supported formats:** PDF, JPEG, JPG, PNG, TIFF, BMP

---

## 🔍 Understanding the Output

### Console Output Explained

```
🤖 Jarvis Compares - Engineering Document Comparison Tool
============================================================

📄 Loading documents...
  Old: /input/old.pdf
  New: /input/new.pdf
  Loaded 5 pages from old document
  Loaded 5 pages from new document

📝 Extracting text and table content...
  Found 2 text/table changes

🎨 Performing visual comparison...
  Processing page 5/5...
  Visual comparison complete: 8 change regions found

💾 Saving results...
  ✅ Marked PDF saved: /output/comparison_marked.pdf
  📊 Comparison report saved: /output/comparison_report.xlsx

✅ Comparison complete!

Results:
  - Marked PDF: /output/comparison_marked.pdf
  - Excel Report: /output/comparison_report.xlsx
  - Total changes: 10
```

**Key Information:**
- **Loaded X pages:** Number of pages in each document
- **Found X text/table changes:** Text or table modifications
- **X change regions found:** Visual differences detected
- **Total changes:** Combined text + visual changes

---

## 🛠️ Troubleshooting CLI

### "No such file or directory"

**Problem:** File path is wrong

**Solution:**
```powershell
# Wrong (Windows path)
docker exec jarvis-compares python /app/compare_engineering_docs.py C:\input\file.pdf /input/file2.pdf

# Correct (Docker path)
docker exec jarvis-compares python /app/compare_engineering_docs.py /input/file.pdf /input/file2.pdf
```

### "Container jarvis-compares is not running"

**Problem:** Container is stopped

**Solution:**
```powershell
cd C:\path\to\jarvis-compares-docker
docker compose up -d
# Wait 30 seconds
docker exec jarvis-compares python /app/compare_engineering_docs.py /input/old.pdf /input/new.pdf
```

### Command is Too Long

**Problem:** Typing long commands is tedious

**Solution:** Create shortcuts/aliases

**PowerShell Profile:**
```powershell
# Edit profile
notepad $PROFILE

# Add this function:
function Compare-Docs {
    param($old, $new, $dpi=200, $sens=0.15)
    docker exec jarvis-compares python /app/compare_engineering_docs.py "/input/$old" "/input/$new" --dpi $dpi --sensitivity $sens
}

# Save and restart PowerShell

# Now use like this:
Compare-Docs "old.pdf" "new.pdf"
Compare-Docs "old.pdf" "new.pdf" -dpi 300
Compare-Docs "old.pdf" "new.pdf" -dpi 300 -sens 0.10
```

### "Permission denied"

**Problem:** File permissions issue

**Solution:**
1. Make sure files are in `input` folder
2. Check file isn't open in another program
3. Try copying file to new name
4. Restart container: `docker compose restart`

---

## 📚 Command Reference

### Quick Reference Card

```powershell
# Basic comparison
docker exec jarvis-compares python /app/compare_engineering_docs.py /input/OLD.pdf /input/NEW.pdf

# High quality
docker exec jarvis-compares python /app/compare_engineering_docs.py /input/OLD.pdf /input/NEW.pdf --dpi 300

# More sensitive
docker exec jarvis-compares python /app/compare_engineering_docs.py /input/OLD.pdf /input/NEW.pdf --sensitivity 0.10

# Custom output folder
docker exec jarvis-compares python /app/compare_engineering_docs.py /input/OLD.pdf /input/NEW.pdf --output-dir /output/PROJECT

# All options
docker exec jarvis-compares python /app/compare_engineering_docs.py /input/OLD.pdf /input/NEW.pdf --dpi 300 --sensitivity 0.10 --output-dir /output/PROJECT

# Get help
docker exec jarvis-compares python /app/compare_engineering_docs.py --help
```

---

## 💡 Pro Tips

1. **Create a Scripts Folder:**
   - Save common commands as `.ps1` files
   - Double-click to run

2. **Use Tab Completion:**
   - Type `/input/` then press Tab
   - PowerShell shows available files

3. **View Results Quickly:**
   ```powershell
   # Open output folder
   explorer.exe input\output
   ```

4. **Check What's Processing:**
   ```powershell
   docker logs jarvis-compares -f
   ```

5. **Process Overnight:**
   - Queue multiple large files
   - Let them process while you sleep

---

## 🎓 Next Steps

- ✅ Try the Web Interface: [Web Usage Guide](03_USAGE_WEB.md)
- ✅ Learn more advanced Docker: [Docker Documentation](https://docs.docker.com)
- ✅ Troubleshooting help: [Troubleshooting Guide](04_TROUBLESHOOTING.md)

---

**Questions? Check the [Troubleshooting Guide](04_TROUBLESHOOTING.md)!**
