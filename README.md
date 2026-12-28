# EDA-Airbnb-analysis

# 🗽 NYC Airbnb Market Analysis (2019)

An exploratory data analysis (EDA) project examining New York City's 2019 Airbnb market. Using Python, Pandas, Matplotlib, and Seaborn, this analysis uncovers trends in pricing, neighborhood popularity, property types, host activity, and seasonal availability—specifically focusing on budget-friendly, short-to-medium-term stays.

---

## 📊 Project Overview

The goal of this project is to clean raw listing data and answer **20 key business questions** regarding NYC's short-term rental landscape. 

### Key Analytical Steps:
1. **Data Cleaning & Preprocessing:** 
   - Handled missing values (`reviews_per_month` imputed with `0`, missing names labeled `'Not available'`).
   - Removed duplicate listing IDs and standardized geographic coordinates.
   - Filtered out extreme outliers to focus on **standard budget listings** (`price > $0` and `< $100/night`) and **non-annual leases** (`minimum_nights < 365`).
2. **Exploratory Data Analysis (EDA):**
   - Neighborhood and borough-level demand and pricing breakdowns.
   - Room type distribution and price comparisons.
   - Time-series tracking based on review activity.
   - Correlation matrices and outlier detection across price, availability, and review counts.

---

## 🛠️ Tech Stack

* **Python 3.x**
* **Pandas & NumPy** – Data manipulation, cleaning, aggregation, and statistical analysis.
* **Matplotlib & Seaborn** – Data visualization (bar charts, line plots, pie charts, heatmaps, pairplots, and boxplots).

---

## 📁 Repository Structure

```text
├── Airbnb_NYC_2019.csv       # Dataset (NYC Open Data / Kaggle)
├── airbnb_analysis.py        # Main Python script containing data cleaning & 20 EDA tasks
└── README.md                 # Project documentation
```

---

## 🚀 How to Run

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd nyc-airbnb-analysis
   ```

2. **Install required libraries:**
   ```bash
   pip install pandas numpy matplotlib seaborn
   ```

3. **Run the script:**
   Ensure `Airbnb_NYC_2019.csv` is in the root directory, then execute:
   ```bash
   python airbnb_analysis.py
