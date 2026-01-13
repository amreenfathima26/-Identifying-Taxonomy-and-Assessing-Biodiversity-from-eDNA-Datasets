# 🚀 Deployment Guide: eDNA Biodiversity Platform

This guide will help you deploy your Streamlit application to **Streamlit Cloud**, which is the easiest and best way to host Streamlit apps for **100% FREE**.

## Prerequisites

1.  **GitHub Account**: You need a GitHub account.
2.  **Streamlit Cloud Account**: Sign up at [share.streamlit.io](https://share.streamlit.io/) using your GitHub account.

## Step 1: Push to GitHub

(If you haven't already pushed your code based on the previous steps)

1.  Create a **New Repository** on GitHub (e.g., named `edna-biodiversity-platform`).
2.  **Do not** initialize with a README, .gitignore, or license (we already have them).
3.  Run the following commands in your terminal (replace `YOUR_USERNAME` and `YOUR_REPO_URL`):

```bash
git remote add origin https://github.com/YOUR_USERNAME/edna-biodiversity-platform.git
git branch -M main
git push -u origin main
```

## Step 2: Deploy to Streamlit Cloud

1.  Go to [share.streamlit.io](https://share.streamlit.io/).
2.  Click the **"New app"** button.
3.  **Repository**: Select your new repository (`edna-biodiversity-platform`).
4.  **Branch**: Select `main`.
5.  **Main file path**: Enter `edna_biodiversity_app.py`.
6.  Click **"Deploy!"**.

## Step 3: Wait for Build

Streamlit Cloud will now build your app. It will:
- Clone your repository.
- Detect `requirements.txt` and install all dependencies (Streamlit, Biopython, Pandas, etc.).
- Launch the app.

Once finished, you will see your app live at a URL like `https://edna-biodiversity-platform.streamlit.app/`.

## Troubleshooting

-   **"Module not found" error**: check the logs on the right side of the Streamlit Cloud dashboard. Usually, this means a package is missing from `requirements.txt`.
-   **App crashing**: Ensure the `datasets` folder was pushed to GitHub if the app relies on it.

## 🌟 Success!
Your eDNA Biodiversity Analysis Platform is now live on the web!
