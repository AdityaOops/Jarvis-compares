# 📤 Output Folder

## 🎯 What This Folder Is For

**YOUR COMPARISON RESULTS APPEAR HERE AUTOMATICALLY**

Every time you compare documents, Jarvis Compares creates a new folder here with the results.

---

## 📂 Folder Structure

```
output/
├── README.md                    ← You are here
├── 20251115_143025/             ← Example comparison (timestamp)
│   ├── comparison_marked.pdf    ← Visual comparison with RED rectangles
│   └── comparison_report.xlsx   ← Detailed Excel report
├── 20251115_150130/             ← Another comparison
│   ├── comparison_marked.pdf
│   └── comparison_report.xlsx
└── ...
```

---

## 🔢 Timestamp Format

Each folder name is a timestamp:

**Format:** `YYYYMMDD_HHMMSS`

**Example:** `20251115_143025`
- 2025-11-15 (November 15, 2025)
- 14:30:25 (2:30:25 PM)

This makes it easy to find recent comparisons and keeps results organized.

---

## 📑 What's Inside Each Folder

### 1. comparison_marked.pdf

**Visual comparison document with:**
- Three columns per page:
  - Left: Original document
  - Middle: Revised document
  - Right: Revised with RED rectangles around changes
- High-resolution output
- Ready to print or share

### 2. comparison_report.xlsx

**Detailed Excel spreadsheet with:**
- List of all changes
- Page numbers
- Change types (text, table, visual)
- Similarity scores
- Content previews

---

## 🧹 Cleanup Tips

### This folder can get large!

**Regularly clean up old results:**

1. **Keep recent comparisons** (last week/month)
2. **Archive important results** (copy elsewhere)
3. **Delete old folders** you don't need

**To delete old results:**
1. Open this folder in File Explorer
2. Select old timestamp folders
3. Delete (Shift+Delete for permanent)

**Space savings:**
- Each comparison: 5-50 MB
- After 100 comparisons: 500MB - 5GB
- Clean monthly to save space

---

## 📥 Accessing Results

### From Web Interface:

1. Open http://localhost:5000
2. Scroll to "Recent Comparisons"
3. Click "Show Recent Results"
4. Download files directly

### From File Explorer:

1. Open File Explorer
2. Navigate to: `jarvis-compares-docker\input\output\`
3. Open timestamp folder
4. Double-click PDF or Excel file

### From Command Line:

```powershell
# Open output folder
explorer.exe input\output

# Or specific result
explorer.exe input\output\20251115_143025
```

---

## 💡 Organization Tips

### Create Project Folders:

You can organize results by project:

```
output/
├── project_alpha/
│   ├── 20251115_143025/
│   └── 20251115_150130/
├── project_beta/
│   └── 20251116_091500/
└── archives/
    └── old_comparisons/
```

Just create folders and move timestamp folders into them!

---

## 🔒 Important Notes

1. **Auto-created:** This folder is created automatically by Docker
2. **Results persist:** Files stay even after restarting Docker
3. **Safe to delete:** Can delete old results anytime
4. **Shared with Docker:** Docker sees this as `/output/`
5. **No backups:** Results are only here - backup if important!

---

## 🎓 Best Practices

1. **Review results promptly:**
   - Don't let hundreds of comparisons accumulate
   - Review and archive important ones

2. **Meaningful names:**
   - Rename timestamp folders to project names
   - Example: `20251115_143025` → `PID_RevA_vs_RevB`

3. **Export important results:**
   - Copy to project folders
   - Upload to SharePoint/Google Drive
   - Keep separate from this folder

4. **Monthly cleanup:**
   - Set calendar reminder
   - Delete old, unneeded results
   - Keep system lean

---

**Need help?** → [Troubleshooting Guide](../docs/04_TROUBLESHOOTING.md)
