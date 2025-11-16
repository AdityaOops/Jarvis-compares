# 📁 Input Folder

## 🎯 What This Folder Is For

**PUT YOUR PDF AND IMAGE FILES HERE**

This folder is where you place the documents you want to compare.

---

## 📋 How to Use

### For Web Interface:

Just upload files through the browser - they get processed automatically.

### For Command Line:

1. Copy your files here:
   ```
   input\old_document.pdf
   input\new_document.pdf
   ```

2. Run comparison:
   ```powershell
   docker exec jarvis-compares python /app/compare_engineering_docs.py /input/old_document.pdf /input/new_document.pdf
   ```

---

## 📂 Folder Structure

```
input/
├── README.md          ← You are here
├── output/            ← Your results appear here
├── your_old.pdf       ← Place your old documents here
└── your_new.pdf       ← Place your new documents here
```

---

## ✅ Supported File Types

- PDF (`.pdf`)
- JPEG (`.jpg`, `.jpeg`)
- PNG (`.png`)
- TIFF (`.tiff`)
- BMP (`.bmp`)

---

## 💡 Tips

1. **Keep files organized:**
   - Use clear file names
   - Example: `drawing_rev_a.pdf`, `drawing_rev_b.pdf`

2. **Don't put too many files:**
   - Only files you're actively comparing
   - Archive old files elsewhere

3. **File size limit:**
   - Web interface: 100 MB max
   - Command line: No limit (but slower for large files)

4. **This folder is shared with Docker:**
   - Docker sees this as `/input/`
   - Your Windows sees this as `jarvis-compares-docker\input\`

---

## 📍 Results Location

After comparison, find results in:
```
input\output\TIMESTAMP\
  ├── comparison_marked.pdf
  └── comparison_report.xlsx
```

Each comparison creates a new timestamp folder.

---

**Ready to compare?** → [Web Guide](../docs/03_USAGE_WEB.md) or [CLI Guide](../docs/02_USAGE_CLI.md)
