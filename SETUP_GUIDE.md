# 📖 Detailed Setup Guide
### eDNA Biodiversity Analysis Platform (Deep Sea AI Edition) This guide will walk you through setting up the eDNA Biodiversity Analysis Platform on your local machine.

---

## 📋 System Requirements
*   **OS**: Windows 10/11, macOS, or Linux.
*   **Python**: Version 3.8 or higher.
*   **RAM**: 4 GB minimum (8 GB recommended for large datasets).

---

## 🛠️ Step-by-Step Installation

### Step 1: Install Python
Ensure Python is installed and added to your PATH.
- **Windows**: [Download here](https://www.python.org/downloads/) (Check "Add Python to PATH" during install).
- **Mac/Linux**: Usually pre-installed, or use `brew install python3`.

### Step 2: Extract Project
Unzip the `edna-platform` folder to your desktop.

### Step 3: Create a Virtual Environment (Crucial!)
Open your terminal/command prompt inside the project folder:

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```
*(You should see `(venv)` appear in your terminal name)*

### Step 4: Install Dependencies
Run this command to install all AI and Web libraries:
```bash
pip install -r requirements.txt
```

### Step 5: Run the App
Launch the platform:
```bash
streamlit run edna_biodiversity_app.py
```
A browser window will open automatically at `http://localhost:8501`.

---

## 📂 Using the Included Datasets
This project comes with **20+ Realtime Datasets** ready to use.

### 1. Training Data (for Custom Mode)
*   **Location**: `datasets/training/`
*   **File Type**: `.csv`
*   **Usage**: Upload these to the **Sidebar Uploader** when in "Custom Mode" to teach the AI.

### 2. Testing Data (for Analysis)
*   **Location**: `datasets/testing/`
*   **File Type**: `.fasta`
*   **Usage**: Upload these to the **Main Uploader** in the center of the screen.

---

## ❓ Troubleshooting

**Q: "Command not found" error?**
A: Make sure you activated the virtual environment (`Step 3`) before running `streamlit`.

**Q: The app doesn't open?**
A: Manually type `http://localhost:8501` into Chrome or Edge.

**Q: "Missing dependencies"?**
A: Run `pip install -r requirements.txt` again and check for red error messages.
