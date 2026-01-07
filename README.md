# 🌊 Deep Sea AI: Advanced eDNA Biodiversity Platform
### *Unlocking the Secrets of the Abyssal Ocean with Artificial Intelligence*

---

## 📖 PROJECT OVERVIEW
**What is this project?**
This is a state-of-the-art bioinformatics platform designed to analyze **Environmental DNA (eDNA)**. It uses **Artificial Intelligence (Deep Learning)** to identify organisms in water or sediment samples without needing to catch them.

**Why is this special?**
Traditional tools fail in the **Deep Sea** (Abyss) because we don't know most of the species down there.
*   **Problem**: You can't find a match in a database if the species has never been discovered!
*   **Our Solution**: This project uses **Unsupervised AI** to detect "Unknown" creatures and classify them as **Novel Taxa** based on their unique genomic patterns, rather than just looking up names in a list.

---

## 🚀 QUICK START GUIDE

### 1. Installation
The project comes with everything pre-configured.
1.  Open your terminal in the project folder.
2.  Install dependencies (if not already done):
    ```bash
    pip install -r requirements.txt
    ```
3.  Run the Application:
    ```bash
    streamlit run edna_biodiversity_analysis.py
    ```
4.  The app will open in your browser at `http://localhost:8501`.

---

## 🛠️ USER GUIDE: Understanding Every Option

### 1. The Sidebar: Choosing Your "Context"
The most important setting is the **Ecosystem Context** in the sidebar. This tells the AI what "brain" to use.

#### 🦈 Option A: "Riverine/Freshwater (Standard)"
*   **Best for**: Lakes, Rivers, Ponds.
*   **Technique**: Uses **Random Forest** (Traditional ML).
*   **Database**: Trained on common freshwater fish (Carp, Salmon, Perch).
*   **Use Case**: Monitoring local fish populations.

#### 🌊 Option B: "Deep Sea / Abyssal (Advanced AI)"
*   **Best for**: Ocean trenches, Hydrothermal vents, Deep sea sediments.
*   **Technique**: Uses **Deep Learning (Neural Networks)** + **Unsupervised Clustering**.
*   **Key Capability**: Can find **Novel Taxa** (aliens/unknowns).
*   **Simulation**: Uses a built-in simulation of Abyssal creatures (*Riftia*, *Bathymodiolus*).

#### 🛠️ Option C: "Custom (Universal)"
*   **Best for**: EVERYTHING else (Soil, Air, Coral Reefs, Gut Microbiome).
*   **Technique**: Universal Deep Learning.
*   **Key Capability**: You teach it! You upload a CSV, and it learns to recognize *your* specific organisms.

---

### 2. File Uploaders: Getting Data In

#### Main Uploader (Center of Screen)
*   **Accepts**: `.fasta`, `.fa`, `.fastq`, `.fq`.
*   **What is it?**: This is your **Query Data**—the unknown sequences you got from the sequencer that you want to identify.

#### Training Uploader (Sidebar - Custom Mode Only)
*   **Accepts**: `.csv`.
*   **What is it?**: This is your **Teacher**. It tells the AI what sequences look like.
*   **Format**: Must have two columns: `sequence` (the DNA letters) and `label` (the species name).

---

### 3. Analysis Modes: What do they do?

#### 🔍 Sequence Quality Control
*   **Purpose**: Cleaning your data.
*   **Action**: Removes "bad" reads that are too short or have too many errors ('N' bases).
*   **Output**: Charts showing sequence length and GC content (DNA strength).

#### 🏷️ Taxonomy Assignment (The Main Feature)
*   **Purpose**: Identifying WHO is in your sample.
*   **Action**: The AI reads every DNA sequence and assigns it a Name (Family/Species) and a Confidence Score (0-100%).
*   **Deep Sea Special**: In Deep Sea mode, it also calculates a **Novelty Score**. If a sequence is weird and unlike anything else, it flags it as a **Potential New Species**.

#### 🌍 Biodiversity Metrics
*   **Purpose**: Understanding the Ecosystem health.
*   **Action**: Calculates:
    *   **Richness**: How many different species?
    *   **Shannon Index**: How diverse is the community?
    *   **Genetic Heatmap**: A visual map of the DNA patterns (K-mers) for each family.

#### 🚀 Complete Pipeline
*   **Purpose**: One-click solution.
*   **Action**: Runs ALL of the above sequentially.

---

## 📂 DATASETS: What's in the folder?

I have generated **20+ Datasets** for you to use immediately. They are in the `datasets/` folder.

### `datasets/training/` (For Custom Mode)
*   Use these files in the **Sidebar Uploader**.
*   `deep_sea_reference_db.csv`: Contains real *Riftia* and *Bathymodiolus* sequences.
*   `Training_Set_1.csv` to `Training_Set_10.csv`: Large, randomized training files.

### `datasets/testing/` (For Analysis)
*   Use these files in the **Main Uploader**.
*   `real_deep_sea_samples.fasta`: Contains actual deep-sea sequences + "Unknowns" to test discovery.
*   `massive_voyage_data.fasta`: A huge file (1,000 sequences) to simulate a full expedition.

---

## 🧠 HOW IT WORKS (The Concept)

### 1. K-mer Analysis (The "Fingerprint")
The AI doesn't read DNA like a book. It breaks it into tiny chunks called **K-mers** (e.g., "ATG", "TGC", "GCA").
*   *Riftia worms* have lots of "GCC".
*   *Salmon* have lots of "ATA".
The AI counts these chunks to create a "Genetic Fingerprint" for every sequence.

### 2. Deep Learning (The Brain)
We use a **Multi-Layer Perceptron (MLP)**. It's a Neural Network that looks at the "Fingerprint" and acts like a human expert:
*"Hmm, high GC content, strange motif... this looks like a Hydrothermal Vent organism!"*

### 3. Unsupervised Discovery (The Alien Hunter)
We use **K-Means Clustering**. Imagine plotting every sequence on a map.
*   Cluster A = Worms.
*   Cluster B = Mussels.
*   **Outliers**: If a point lands far away from all clusters, the System flags it.
    *   *System says*: "I've never seen this before. It's biologically distinct. **This is likely a New Species!**"

---

## 📄 OUTPUTS

1.  **Results Table**: A browseable table of every sequence and its ID.
2.  **Download CSV**: Raw data for Excel.
3.  **Detailed Report (.txt)**: A text file summary with stats:
    *   "Total Sequences: 500"
    *   "Novel Taxa Found: 12"
    *   "Dominant Family: Riftia"

---

## 🎓 CITATION & CREDIT
If you use this tool for research, you are using an **AI-First Approach** to Biodiversity, moving beyond the limitations of static databases to discover the unknown.
