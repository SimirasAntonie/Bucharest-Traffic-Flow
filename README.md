# 🚦 Bucharest Traffic Flow Analytics Engine

![PostgreSQL](https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Data Engineering](https://img.shields.io/badge/Data_Engineering-FF6F00?style=for-the-badge&logo=databricks&logoColor=white)

## 📌 Project Overview
This project is an end-to-end **Data Engineering and SQL Analytics pipeline** designed to process, store, and analyze real-world urban traffic telemetry. 

The project handles a massive volume of data containing GPS trajectories, real-time speeds, and congestion metrics. The primary goal is to demonstrate the ability to handle Big Data ingestion, write complex SQL analytical queries, and dramatically optimize database performance using advanced indexing strategies.

---

## 📊 Dataset Information: BTFD
The **Bucharest Traffic Flow Dataset (BTFD)** is a real-world telemetry resource retrieved from the **HERE Traffic API**. It was originally designed for research on load balancing in Vehicular Edge Computing (VEC).

* **Full Dataset:** 1.49 GB (~9.47 Million rows). Due to GitHub's file size limits, the full CSV is not included in this repository. It can be downloaded automatically using the included `kaggle_download.py` script.
* **Sample Data:** A representative sample of the first **100,000 rows** is included in `data/sample.csv` for immediate testing and development without downloading the full dataset.
* **Timeframe:** March 25, 2025 – March 30, 2025
* **Location:** Bucharest, Romania

### Data Dictionary
The table `bucharesttraffic` includes the following 8 key attributes:

| Column | Description | Technical Note |
| :--- | :--- | :--- |
| **sourceUpdated** | Data collection timestamp | ISO format from HERE Traffic API. |
| **description** | Road segment location | Street name or textual location identifier. |
| **length_m** | Segment length | Measured in meters (m). |
| **points** | Road geometry | Polyline representation (lat/lng points). |
| **freeFlow_mps** | Reference speed | Ideal speed (m/s) under zero congestion. |
| **speed_mps** | Actual speed | Real-time measured vehicle speed (m/s). |
| **jamFactor** | Congestion metric | Score from 0.0 (free) to 10.0 (standstill). |
| **confidence** | Data reliability | 0.0 to 1.0 (values > 0.7 = real-time data). |

---

## 📂 Repository Structure
```text
.
├── data/
│   ├── sample.csv              # Sample dataset (100k rows) for quick testing
│   └── (btfd.csv)              # Full dataset (generated via kaggle script)
├── assets/
│   └── traffic_insights.png    # Generated visualization (rush hour analysis)
├── 01_schema.sql               # Database structure and table creation
├── 02_analytics.sql            # Advanced analytical queries (CTEs, Window Functions)
├── 03_indexes.sql              # Performance optimization and Partial Indexing
├── kaggle_download.py          # Automated dataset extraction script
├── ingest_traffic_data.py      # Python ETL Pipeline (Pandas, SQLAlchemy)
└── visualize_traffic.py        # Matplotlib Dashboard generation script
```

---

## 🚀 Architecture & Pipeline

### 1. Big Data ETL Ingestion (`ingest_traffic_data.py`)
- Standard visual database import tools often fail when handling 1.5 GB CSV files. To solve this, I built a Python ETL pipeline using `pandas` and `SQLAlchemy`.
- The script reads the 9.47M rows in **chunks of 100,000 records**, cleans the column names, parses the timestamps, and safely loads them into PostgreSQL without exceeding system RAM limits.

### 2. Database Schema (`01_schema.sql`)
- Designed a robust relational schema tailored for large-scale spatiotemporal data.
- Utilized `BIGSERIAL` for primary keys to prevent integer overflow and `TEXT` for GPS polylines to ensure data integrity across millions of rows.

### 3. Advanced Analytical Queries (`02_analytics.sql`)
Extracted actionable business intelligence (KPIs) using advanced PostgreSQL features:
- **Hotspot Detection:** Used `RANK()` and `PARTITION BY` Window Functions to identify the top 10 most congested streets per day based on Jam Factor and speed drops.
- **Rush Hour Analysis:** Aggregated 9.5 million rows by hour to calculate the inverse correlation between average city speed and congestion severity.
- **Data Quality Filtering:** Filtered out interpolated/historical data, calculating metrics strictly on rows with a `confidence >= 0.7`.

### 4. Query Performance Tuning (`03_indexes.sql`)
- Querying a 1.5 GB table sequentially is highly inefficient. I conducted execution time analysis using `EXPLAIN ANALYZE`.
- **The "Game Changer" (Partial Indexing):** Instead of indexing all 9.5 million rows, I created a **Partial Index** (`WHERE jamfactor >= 8.0`). This reduced the index disk size by over 90% and made real-time "Severe Traffic Jam" alerts run in sub-milliseconds.
- Implemented **Composite** and **Descending Indexes** to optimize time-series sorting and Window Functions.

### 5. Data Visualization (`visualize_traffic.py`)
- Built a Python script that connects directly to the PostgreSQL database to fetch the aggregated temporal data.
- Used `matplotlib` to generate a dual-axis chart proving the inverse relationship between speed and congestion during morning and evening commutes.

---

## 📈 Data Insights: Rush Hour Dynamics
The chart below was generated directly from the SQL database. It clearly visualizes the morning (08:00) and evening (17:00) commute bottlenecks in Bucharest, showing how the average speed drops as the Jam Factor spikes.

![Bucharest Traffic Insights](assets/traffic_insights.png)

---

## 🛠️ Key SQL Concepts Demonstrated
- **Window Functions:** `RANK()`, `PARTITION BY`
- **Aggregations & Grouping:** `EXTRACT()`, `ROUND()`, `AVG()`
- **Performance Tuning:** Execution Plans, Partial Indexes, Composite Indexes
- **Data Engineering:** API Extraction, Memory-safe Python chunking, Database Connections (SQLAlchemy/psycopg2)

---

## 💻 How to Run Locally

1. **Install Dependencies:**
   ```bash
   pip install pandas sqlalchemy psycopg2 matplotlib kagglehub
   ```

2. **Prepare the Data:**
   * **To use the 100k sample:** The ETL script defaults to `data/sample.csv`. You can skip to step 3.
   * **To use the full 9.47M dataset:** Run the automated extraction script to download the 1.5GB CSV directly into the `data/` folder, then update the `csv_file` variable in `ingest_traffic_data.py` to point to `data/btfd.csv`.
     ```bash
     python kaggle_download.py
     ```

3. **Setup the Database:**
   Run `01_schema.sql` in your PostgreSQL environment to create the required table structure.

4. **Run the ETL Pipeline:**
   ```bash
   python ingest_traffic_data.py
   ```

5. **Analyze & Optimize:**
   Run `02_analytics.sql` to view the data insights, then run `03_indexes.sql` to apply the performance tuning.

6. **Visualize:**
   ```bash
   python visualize_traffic.py
   ```