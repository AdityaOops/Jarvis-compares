# 🌐 Web Interface Usage Guide - Jarvis Compares

**Easy Document Comparison Through Your Browser**

---

## 🎯 Why Use the Web Interface?

### Perfect For:
- ✅ **Beginners** - No command line needed
- ✅ **Quick comparisons** - Drag, drop, done
- ✅ **Visual feedback** - See progress in real-time
- ✅ **Occasional use** - Easy to remember
- ✅ **Demonstrations** - Show others how it works

### Benefits:
- 🖱️ Point and click interface
- 📊 Live progress updates
- 📥 One-click download
- 🎨 Visual settings adjustment
- 📱 Works on any device with browser

---

## 🚀 Getting Started

### Step 1: Make Sure Jarvis Compares is Running

1. Open PowerShell in your `jarvis-compares-docker` folder
2. Run:
   ```powershell
   docker compose up -d
   ```
3. Wait 30-60 seconds for startup

**Verify it's running:**
```powershell
docker ps
```

You should see `jarvis-compares` with status "Up".

### Step 2: Open Your Browser

1. Open any web browser:
   - **Chrome** (recommended)
   - **Edge**
   - **Firefox**
   - **Safari**

2. Type this address: **http://localhost:5000**

3. Press **Enter**

**You should see the Jarvis Compares homepage!** 🎉

---

## 📋 Using the Web Interface

### Overview of the Page

When you open http://localhost:5000, you'll see:

1. **Header** - Title and description
2. **How It Works** - Step-by-step instructions
3. **Upload Section** - Two file upload boxes
4. **Settings** - DPI and Sensitivity controls
5. **Compare Button** - Big blue button to start
6. **Recent Comparisons** - View past results

---

## 📤 Step-by-Step: Compare Documents

### Step 1: Upload Old/Original Document

1. Click **"Choose File"** under "Old/Original Document"
2. Browse to your file
3. Select the PDF or image file
4. Click **"Open"**

**You'll see:** ✅ Filename and size displayed

**Supported formats:**
- PDF (`.pdf`)
- JPEG (`.jpg`, `.jpeg`)
- PNG (`.png`)
- TIFF (`.tiff`)
- BMP (`.bmp`)

**Maximum file size:** 100 MB per file

### Step 2: Upload New/Revised Document

1. Click **"Choose File"** under "New/Revised Document"
2. Browse to your file
3. Select the PDF or image file
4. Click **"Open"**

**You'll see:** ✅ Filename and size displayed

### Step 3: Adjust Settings (Optional)

**You can use the default settings or customize:**

#### DPI (Resolution)

- **What it does:** Controls image quality
- **Default:** 200
- **Range:** 50 - 600

**Presets available:**
- ⚡ **Fast (Low Quality):** DPI 150, good for quick checks
- ⚖️ **Balanced (Recommended):** DPI 200, default setting
- 🎯 **High Quality (Slow):** DPI 300, for detailed work

**Manual adjustment:**
- Type a number in the box (50-600)
- Or use the slider

**Recommendations:**
```
100-150: Quick checks, draft quality
200:     Default - balanced (recommended)
300:     High quality technical drawings
400+:    Precision work (very slow)
```

#### Sensitivity

- **What it does:** Controls how small a change must be to detect it
- **Default:** 0.15
- **Range:** 0.05 - 0.50

**Lower number = More sensitive** (catches tiny changes)  
**Higher number = Less sensitive** (only major changes)

**Recommendations:**
```
0.05-0.08: Very sensitive - may find noise
0.10-0.15: Good for technical drawings (recommended)
0.15-0.20: Balanced - default
0.25-0.40: Less sensitive - major changes only
```

### Step 4: Start Comparison

1. Click the **"🚀 Compare Documents"** button
2. **Wait** while processing (see progress bar)

**Processing time:**
- Small PDFs (1-5 pages): 30 seconds - 2 minutes
- Medium PDFs (10-20 pages): 2-5 minutes
- Large PDFs (50+ pages): 10-30 minutes
- High DPI adds more time

**What's happening:**
1. Files uploaded to server
2. PDFs converted to images
3. Text extracted
4. Visual comparison performed
5. RED rectangles drawn
6. PDF and Excel created

### Step 5: Download Results

When complete, you'll see two download buttons:

1. **📑 Download Marked PDF**
   - Click to download visual comparison
   - PDF with RED rectangles around changes
   - Side-by-side: Original | Revised | Marked

2. **📊 Download Excel Report**
   - Click to download detailed report
   - Spreadsheet with all changes listed
   - Page numbers, change types, details

**Files also saved locally in:**
```
jarvis-compares-docker\input\output\TIMESTAMP\
```

### Step 6: Compare Another Document

Click **"🔄 Compare Another Document"** to start fresh.

---

## 🎛️ Understanding Settings

### DPI Settings in Detail

**What is DPI?**
- DPI = Dots Per Inch
- Higher DPI = More detail captured
- Higher DPI = Longer processing time

**Visual Examples:**

**100 DPI:**
- Very pixelated
- Fast (few seconds per page)
- Good for: Quick preview

**200 DPI (Default):**
- Good clarity
- Moderate speed (10-30 seconds per page)
- Good for: Most engineering documents

**300 DPI:**
- High clarity
- Slower (30-60 seconds per page)
- Good for: Detailed technical drawings

**400+ DPI:**
- Very high clarity
- Very slow (1-2 minutes per page)
- Good for: Precision CAD work

### Sensitivity Settings in Detail

**What is Sensitivity?**
- Threshold for detecting differences
- Lower = detects smaller changes
- Higher = only detects larger changes

**Visual Examples:**

**0.05 (Very Sensitive):**
- Catches: Text reflow, slight shading, tiny symbols
- Risk: May mark noise as changes
- Good for: Critical safety documents

**0.10:**
- Catches: Small dimension changes, minor text edits
- Balanced: Good accuracy vs false positives
- Good for: Technical drawings

**0.15 (Default):**
- Catches: Normal changes in engineering docs
- Reliable: Few false positives
- Good for: General use

**0.25:**
- Catches: Only significant changes
- Conservative: Misses subtle changes
- Good for: Quick overview comparisons

**0.40+:**
- Catches: Major layout changes only
- Very conservative
- Good for: Different versions comparison

---

## 📊 Understanding Results

### Marked PDF Explained

The PDF has **three columns per page:**

**Left Column: Original**
- Shows the old/original document
- No markings

**Middle Column: Revised**
- Shows the new/revised document
- No markings

**Right Column: Changes Marked**
- Shows the new/revised document
- RED rectangles around all changes
- Bold 5px red outlines
- Minimal padding (5px)

**Each page includes:**
- Page number
- Labels for each column
- High-resolution output

**RED Rectangle Specs:**
- Color: RGB(255, 0, 0) - Pure red
- Thickness: 5 pixels
- Shape: Rectangle (not circle or cloud)
- Padding: 5 pixels around change region

### Excel Report Explained

**Columns:**

1. **Page**
   - Page number where change occurs
   - Starts from 1

2. **Change Type**
   - `text_change` - Text content modified
   - `table_change` - Table structure changed
   - `visual_change` - Visual/graphical change

3. **Details**
   - For text: Similarity score (0.0 - 1.0)
   - For visual: Number of regions changed
   - For tables: Count of old vs new tables

4. **Old Content**
   - Preview of original text (first 100 chars)
   - Empty for visual changes

5. **New Content**
   - Preview of revised text (first 100 chars)
   - Empty for visual changes

**Use the Excel report to:**
- Get exact page numbers for each change
- Understand types of changes
- Navigate large documents efficiently
- Track changes for documentation

---

## 📁 Viewing Recent Comparisons

### Access Past Results

1. Scroll to bottom of page
2. Find **"Recent Comparisons"** section
3. Click **"🔍 Show Recent Results"**

**You'll see a table with:**
- Date/Time of comparison
- Link to download PDF
- Link to download Excel
- File sizes

### Results are Saved

All comparisons are saved in:
```
jarvis-compares-docker\input\output\
```

Each comparison gets a timestamp folder:
```
YYYYMMDD_HHMMSS\
  ├── comparison_marked.pdf
  └── comparison_report.xlsx
```

**Example:**
```
20251115_143025\
  ├── comparison_marked.pdf
  └── comparison_report.xlsx
```

---

## 🎯 Real-World Examples

### Example 1: P&ID Diagram Review

**Scenario:** Engineering review of process diagram

**Settings:**
- DPI: 300 (need to see symbols clearly)
- Sensitivity: 0.12 (catch symbol changes)

**Steps:**
1. Upload old P&ID: `PID-001-RevA.pdf`
2. Upload new P&ID: `PID-001-RevB.pdf`
3. Set DPI to 300
4. Set Sensitivity to 0.12
5. Click Compare
6. Download both PDF and Excel
7. Review changes in PDF visually
8. Use Excel to document changes

### Example 2: Quick Drawing Check

**Scenario:** Quick check if anything changed

**Settings:**
- DPI: 150 (fast)
- Sensitivity: 0.20 (major changes only)

**Steps:**
1. Upload both files
2. Click preset: ⚡ Fast
3. Click Compare
4. Quick review in browser
5. If changes found, re-run with higher quality

### Example 3: Specification Document

**Scenario:** Compare two versions of spec document

**Settings:**
- DPI: 200 (balanced)
- Sensitivity: 0.15 (default)

**Steps:**
1. Upload 50-page specification docs
2. Use default settings
3. Click Compare
4. Get coffee ☕ (takes 5-10 minutes)
5. Download Excel report
6. Use Excel to find specific changes
7. Review those pages in PDF

### Example 4: Scanned Images

**Scenario:** Compare scanned drawings (JPEG files)

**Settings:**
- DPI: 200 (images already have DPI)
- Sensitivity: 0.15

**Steps:**
1. Upload JPEG files instead of PDFs
2. Use default settings
3. Compare
4. Results same as PDF

---

## 🔧 Troubleshooting Web Interface

### Page Won't Load (http://localhost:5000)

**Solutions:**

1. **Check container is running:**
   ```powershell
   docker ps
   ```
   Should see `jarvis-compares`

2. **Wait longer:**
   - First startup takes 1-2 minutes
   - Refresh page after waiting

3. **Try different browser:**
   - Chrome
   - Edge
   - Firefox

4. **Check port:**
   - Maybe using different port (5001, 8080)
   - Check `docker compose.yml` for port number

5. **Restart container:**
   ```powershell
   docker compose restart
   ```

### Upload Fails

**Common causes:**

1. **File too large (>100MB)**
   - Solution: Split PDF into smaller parts
   - Or: Use command line (no size limit)

2. **Wrong file type**
   - Solution: Convert to PDF first
   - Allowed: PDF, JPEG, PNG, TIFF, BMP

3. **File name has special characters**
   - Solution: Rename file (use letters, numbers, dash, underscore only)

### Processing Hangs/Freezes

**Solutions:**

1. **Wait longer:**
   - Large files take time
   - High DPI takes longer
   - Check logs: `docker logs jarvis-compares`

2. **Reduce settings:**
   - Lower DPI (try 150)
   - Higher sensitivity (try 0.25)

3. **Restart comparison:**
   - Refresh page
   - Upload again

4. **Check computer resources:**
   - Close other programs
   - Check Task Manager (Ctrl+Shift+Esc)
   - Make sure you have free RAM

### Download Links Don't Work

**Solutions:**

1. **Wait for completion:**
   - Make sure green "Complete" message appears
   - Don't click downloads too soon

2. **Check popup blocker:**
   - Allow popups for localhost
   - Try different browser

3. **Files still saved locally:**
   ```
   jarvis-compares-docker\input\output\
   ```

### "Error" Message Appears

**Read the error message!**

Common errors:
- "Both files required" → Upload both old and new
- "Invalid file type" → Use PDF or supported image
- "File too large" → Reduce file size or use CLI
- "Comparison failed" → Check logs for details

**Check logs:**
```powershell
docker logs jarvis-compares
```

---

## 💡 Pro Tips

1. **Bookmark the page:**
   - Bookmark http://localhost:5000
   - Easy access every time

2. **Test settings first:**
   - Try with one page
   - Adjust DPI/sensitivity
   - Then process full document

3. **Use presets:**
   - ⚡ Fast - for quick checks
   - ⚖️ Balanced - most situations
   - 🎯 Quality - final reviews

4. **Keep browser tab open:**
   - Don't close while processing
   - You can minimize browser

5. **Organize results:**
   - Rename output folders
   - Create project folders:
     ```
     output\
       ├── project1\
       ├── project2\
       └── archives\
     ```

6. **Clean old results:**
   - Delete old comparison folders
   - Saves disk space

---

## 🎓 Keyboard Shortcuts

Browser shortcuts that help:

- **F5** - Refresh page
- **Ctrl+Click** - Open link in new tab
- **F11** - Fullscreen mode
- **Ctrl+D** - Bookmark page
- **Ctrl+W** - Close tab

---

## 📚 Next Steps

- ✅ Learn command line: [CLI Usage Guide](02_USAGE_CLI.md)
- ✅ Need help?: [Troubleshooting Guide](04_TROUBLESHOOTING.md)
- ✅ Go back to: [Installation Guide](01_INSTALLATION_GUIDE.md)

---

**Happy Comparing! 🎉**
