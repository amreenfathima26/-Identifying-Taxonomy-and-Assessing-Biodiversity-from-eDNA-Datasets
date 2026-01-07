# 🌍 Quick Access: Realtime Deep Sea Datasets

Finding clean, prepared deep-sea datasets can be hard. Below are **direct links** to high-quality resources you can download immediately.

## 📥 Direct Download Links to Realtime Data

| Organism / Project | Type | Data Description | Direct Link / Source |
| :--- | :--- | :--- | :--- |
| **Riftia pachyptila** | Sequence | Giant Tube Worm 18S rRNA sequences (FASTA) | [NCBI Download (Example)](https://www.ncbi.nlm.nih.gov/nuccore/?term=Riftia+pachyptila+18S+rRNA) <br> *(Click "Send to" -> "File" -> "Format: FASTA")* |
| **Tara Oceans** | Metagenome | Global Ocean Eukaryotic 18S V9 (OTU Table) | [Download from Zenodo](https://zenodo.org/record/3768510/files/Tara_Oceans_18S_V9_OTU_Table.zip?download=1) |
| **Deep Sea Sediment** | Raw Reads | Mariana Trench Sediment Metagenome | [MGnify Study](https://www.ebi.ac.uk/metagenomics/studies/MGYS00005786#analysis) <br> *(Go to "Download" tab for FASTQ)* |
| **COI Barcode DB** | Database | BOLD Systems (Deep Sea Specimen Data) | [BOLD Data Portal](http://www.boldsystems.org/index.php/TaxBrowser_Taxonpage?taxid=87#) |

## 🛠️ How to Download & Use Them

### 1. Downloading from NCBI (Easiest Method)
1.  Click the **Riftia pachyptila** link above.
2.  On the NCBI page, you will see a list of sequences.
3.  Click the **"Send to"** dropdown at the top right.
4.  Select **"File"**.
5.  Change Format to **"FASTA"**.
6.  Click **"Create File"**.
7.  Save it as `riftia_sequences.fasta` on your Desktop.

### 2. Using "Custom Mode" in the Platform
Once you have downloaded a file (e.g., `riftia_sequences.fasta`):

1.  **Open the App**: `http://localhost:8501`.
2.  **Select Context**: `Custom (Universal)`.
3.  **Prepare Training Data**:
    *   Create a simple CSV named `my_deep_sea_training.csv` in Excel/Notepad.
    *   Columns: `sequence`, `label`.
    *   Copy-paste ~5-10 sequences from your downloaded FASTA into this CSV and label them (e.g., "Riftia_worm").
4.  **Upload**:
    *   Upload `my_deep_sea_training.csv` to the **Sidebar Uploader**.
    *   Upload your downloaded `riftia_sequences.fasta` to the **Main Uploader**.
5.  **Run Pipeline**: The AI will now recognize the specific organisms from your downloaded file!

## 📦 Using the "Massive" Datasets I Generated
I have also pre-generated **20 datasets** for you in the `datasets/` folder:
- **`datasets/training/`**: 10 CSV files ready for "Custom Mode" training.
- **`datasets/testing/`**: 10 FASTA files ready for main analysis.

**Try this combo:**
*   **Training**: Upload `datasets/training/Training_Set_1.csv` to Sidebar.
*   **Testing**: Upload `datasets/testing/Voyage_Sample_1.fasta` to Main Area.
