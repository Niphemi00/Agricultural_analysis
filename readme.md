# 📊 Agricultural Data Analysis & Visualization

This project focuses on analyzing agricultural productivity data collected from farmers across various states in Nigeria. Using Python for data cleaning & processing and Power BI for interactive visualizations, the goal is to derive actionable insights for academic research and support agricultural agencies in decision-making.

---

## 📁 Project Overview

* **Dataset Source:** [data.gov.ng](https://data.gov.ng)
* **Objective:** Analyze farmer-level data to understand productivity patterns, resource utilization, and performance gaps.
* **Target Audience:** Academic researchers, agricultural agencies, policy-makers.

---

## 🗂 Dataset Description

The dataset contains records of registered farmers with the following key attributes:

| Column Name             | Description                          |
| ----------------------- | ------------------------------------ |
| Farmer\_ID              | Unique identifier for each farmer    |
| State                   | State where the farmer operates      |
| Yield\_kg\_per\_hectare | Crop yield in kilograms per hectare  |
| Fertilizer\_Used        | Indicates if fertilizer was used     |
| Irrigation              | Indicates if irrigation was used     |
| Reported\_Income\_NGN   | Income reported by the farmer in NGN |
| Season                  | Planting season (e.g., Wet, Dry)     |

---

## 🧹 Data Cleaning & Processing (Python)

### Steps Taken:

1. **Data Import & Exploration:**
   Loaded raw CSV data and explored column types, null values, and inconsistencies.

2. **Handling Missing Values:**

   * Filled missing `Fertilizer_Used` and `Irrigation` with 'No' (binary indicator).
   * Removed records with no `Farmer_ID` or yield data.
   * Treated empty `Reported_Income_NGN` as null for separate analysis.

3. **Feature Engineering:**

   * Created calculated fields like `Above Average Yield` to flag farmers performing above state/national average.

4. **Data Export:**

   * Cleaned data was exported as `cleaned_data.csv` for Power BI consumption.

---

## 📊 Data Visualization (Power BI)

### Visuals Created:

* **State-wise Farmer Distribution (Bar Chart)**
* **Yield Performance by State (Column Chart)**
* **Farming Funnel:**
  Total Registered → Reporting Income → Using Fertilizer → With Irrigation → Above Average Yield.
* **Average Yield vs Target Yield (Gauge Visual)**
* **Correlation Heatmap (Yield, Income, Fertilizer, Irrigation)**
* **Treemaps for Farmer Clusters**
* **KPIs (Cards) for Total Farmers, Average Yield, Income**

### Tooltips Used:

* Detailed farmer count
* Fertilizer & irrigation usage % in state
* Yield comparison to national target

---

## 🛠 Tools & Technologies Used

| Phase             | Tools Used             | Purpose                                         |
| ----------------- | ---------------------- | ----------------------------------------------- |
| **Cleaning**      | Python (pandas, numpy) | Data wrangling, null handling, feature creation |
| **Processing**    | Python, Excel          | Data transformation, export                     |
| **Reporting**     | Power BI               | DAX measures, calculated columns, KPI Cards     |
| **Visualization** | Power BI               | Charts, Funnels, Maps, Gauges, Treemaps         |

---

## 🚧 Challenges & Solutions

| Challenge                                  | How We Overcame                                                          |
| ------------------------------------------ | ------------------------------------------------------------------------ |
| Inconsistent Fertilizer/Irrigation entries | Converted blanks to 'No', standardized values                            |
| Missing Yield values                       | Removed rows with critical nulls, preserving data integrity              |
| Complex funnel visualization logic         | Created DAX measures with SWITCH and calculated tables                   |
| Correlating multiple indicators            | Built correlation matrix visualization with Power BI's correlation chart |
| Styling & Color Scaling                    | Used custom green shades & tone variants for visual clarity              |

---

## 📈 Key Insights Derived

* Fertilizer and irrigation significantly boost yields in most states.
* A noticeable gap exists between average yield and national targets.
* Some states have higher registration but underperform in yield.
* Income reporting is inconsistent, requiring better data collection policies.

---

## ✅ Recommendations

* **Enhance Fertilizer & Irrigation Adoption** in underperforming regions.
* **Improve Farmer Data Reporting** processes for income and yields.
* **Targeted Support Programs** for states lagging in productivity.
* **Encourage Data-Driven Policies** using similar analytical dashboards.

---

## 🗂 Suggested Folder Structure

```
/data
    cleaned_data.csv
    raw_data.csv

/notebooks
    data_cleaning.ipynb

/reports
    PowerBI_Dashboard.pbix
    Final_Report.pdf

/visuals
    charts/
    treemaps/
    gauge_visuals/

/README.md
```

---
