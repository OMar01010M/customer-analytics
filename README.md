#  Customer Analytics Pipeline — CSCI461 Assignment 1 (Fall 2025)

##  Student Information
**Name:** Omar Magdy Abdel Mawla - 1610400
          Zeyad mohamed abdelrahman - 202001281
          abdelrahman ibrahim helaly - 

**Course:** Introduction to Big Data (CSCI461)  
**Assignment:** #1 — Dockerized Data Pipeline

---

##  Project Overview
This project builds a complete **data analytics pipeline** for the *Sample - Superstore* dataset.  
The pipeline performs **data ingestion**, **preprocessing**, **analytics**, **visualization**, and **clustering** — all inside a Docker container.

Each stage outputs results into `.csv`, `.txt`, and `.png` files, which are collected in the `/results` folder automatically.

---

##  Project Structure

```
customer-analytics/
├── Dockerfile
├── ingest.py
├── preprocess.py
├── analytics.py
├── visualize.py
├── cluster.py
├── summary.sh
├── Sample - Superstore.csv
├── results/
│   ├── data_raw.csv
│   ├── data_preprocessed.csv
│   ├── insight1.txt
│   ├── insight2.txt
│   ├── insight3.txt
│   ├── summary_plot.png
│   └── clusters.txt
└── README.md
```

---

##  How to Build and Run

### 1 Build the Docker Image
```bash
docker build -t customer-analytics .
```

### 2 Start the Container
```bash
docker run -it -v "C:\Users\omarm\Desktop\customer-analytics:/app/pipeline" customer-analytics
```

### 3 Run Each Script in Order
Inside the container:
```bash
python ingest.py
python preprocess.py
python analytics.py
python visualize.py
python cluster.py
```

Each script prints progress messages and generates output files in `/app/pipeline`.

---

##  Script Descriptions

| Script | Function | Output |
|--------|-----------|---------|
| `ingest.py` | Reads the dataset and saves a clean copy | `data_raw.csv` |
| `preprocess.py` | Handles missing values, encodes text, scales numbers | `data_preprocessed.csv` |
| `analytics.py` | Produces insights on sales, profit, correlation | `insight1.txt`, `insight2.txt`, `insight3.txt` |
| `visualize.py` | Creates a correlation heatmap | `summary_plot.png` |
| `cluster.py` | Applies K-Means clustering | `clusters.txt` |
| `summary.sh` | Copies all outputs from container → host and cleans up | `/results/` folder |

---

##  Exporting Results

After all scripts finish running **(while the container is still running)**, open another Git Bash window on your host and run:

```bash
bash summary.sh
```

Expected output:
```
 Copying result files from container to ./results/ ...
 All available output files have been copied to ./results/
 Stopping container...
 Removing container...
 Cleanup complete! Results are saved in ./results/
```

---

##  Final Deliverables

All generated files are saved in the `/results/` folder:

| File | Description |
|------|--------------|
| `data_raw.csv` | Raw dataset copy |
| `data_preprocessed.csv` | Cleaned & transformed dataset |
| `insight1.txt` | Average sales per region |
| `insight2.txt` | Top 5 subcategories by profit |
| `insight3.txt` | Correlation between discount and profit |
| `summary_plot.png` | Visualization (correlation heatmap) |
| `clusters.txt` | K-Means cluster summary |

---

##  Screenshots to Include in Report

1. Docker image build success (`docker build -t customer-analytics .`)
2. Running container (`docker ps`)
3. Output of each script (`python ingest.py`, etc.)
4. Final `results/` folder on host
5. Visualization image (`summary_plot.png`)

---

##  Cleanup (Optional)

To remove all old containers:
```bash
docker rm -f $(docker ps -aq)
```

To remove the image:
```bash
docker rmi customer-analytics
```

---

##  Summary

This pipeline:
- Automates dataset ingestion, cleaning, analytics, visualization, and clustering  
- Runs fully inside Docker for reproducibility  
- Outputs results automatically to a shared `/results/` directory  

**End of Assignment — Customer Analytics Completed**