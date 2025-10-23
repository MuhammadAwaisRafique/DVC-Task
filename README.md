# DVC Version Control - Class Activity

## Setup

**DVC Local Storage Configured:**
- Data files are stored in: `../dvc-storage/`
- Only metadata (.dvc files) goes to GitHub
- Use `dvc push` to store data in local storage
- Use `dvc pull` to retrieve data from local storage

## Quick Start

### 1. Store First Version
```bash
python dvc_workflow.py
# This stores version_1 hash
```

### 2. Make Changes & Store Second Version
```bash
# Edit data.csv, then:
dvc add data.csv
git add .
git commit -m "Second version"
# Run script to store version_2
```

### 3. Revert to First Version
```bash
# Use the stored hash to revert
git checkout <hash>
dvc checkout
```

## Files
- `data.csv` - Your data file
- `versions.json` - Stored version hashes
- `activity.log` - Activity log
- `dvc_workflow.py` - Main script

## Version Hashes

**Version 1:**
- Git: `ab716501d10cf4d0f3c20a03db5589ca0b71006f`
- DVC: `1b3a23cb43cb0bb189a07ec82d1d8f50`

**Version 2:**
- Git: `d19298f6e271dcced70f65db6ca7ed2abba57654`
- DVC: `3a6c2fcf38181110b75cf558393ab933`

✅ Reverted back to Version 1 successfully!

