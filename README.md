# E-commerce Profitability Simulation & BI Dashboard

## Key Highlights

* End-to-end project: SQL → Python → Power BI
* Based on real (anonymized) e-commerce data
* Focus on profitability, not just reporting
* Includes scenario simulation and risk assessment

---

## Project Overview

This project is an end-to-end profitability analysis and simulation built to evaluate the financial sustainability of an e-commerce business.

Using real operational data (anonymized), the project combines SQL data extraction, Python-based financial modeling, and Power BI visualization to assess business performance, advertising efficiency, and risk exposure.

The goal is not only to calculate profit, but to provide a structured decision-support tool that explains how and why the business is (or is not) profitable.

---

## Key Result

The analysis shows that the business is profitable overall but highly dependent on advertising efficiency, with certain periods falling below the break-even threshold, indicating potential operational risk.

---

## Business Problem

E-commerce businesses are highly dependent on paid advertising performance. Small changes in:

* Advertising efficiency (ROAS)
* Refund rate
* Cost structure

can significantly impact profitability and long-term sustainability.

This project was designed to answer a key business question:

**Is the business financially sustainable under current performance conditions?**

---

## Project Architecture

This project follows a complete data workflow:

### 🟢 Data Layer (SQL)

* Data extracted from a relational database using SQL queries
* Includes key operational variables: revenue, ad spend, and cost of goods

### 🔵 Analytics Layer (Python)

* Data processing and monthly extrapolation from a representative weekly sample
* Financial modeling including:

  * Profit calculation
  * ROAS
  * Break-even analysis
  * Margin of safety
* Scenario simulation (pessimistic vs optimistic)
* Business risk classification

### 🟣 Visualization Layer (Power BI)

* Interactive dashboard for business analysis
* KPI tracking:

  * ROAS vs Break-even
  * Margin of Safety
  * Total Profit & Revenue
* Trend analysis (profit and ROAS evolution)
* Ad efficiency analysis (scatter plot with performance segmentation)
* Key insights summarizing business performance

---

## Methodology

The model works as follows:

1. Load structured data from a SQL database
2. Estimate monthly revenue and costs using daily averages from a representative week
3. Calculate:

   * Monthly Profit
   * Gross Margin
   * Net Margin
   * ROAS (Return on Ad Spend)
4. Estimate the break-even ROAS
5. Simulate pessimistic and optimistic scenarios
6. Evaluate business risk based on margin of safety
7. Visualize results in Power BI for decision-making

---

## Key Financial Metrics

### ROAS (Return on Ad Spend)

Revenue divided by advertising spend.
Measures dependency on paid traffic efficiency.

### Break-even ROAS

Minimum ROAS required to reach zero profit given the current cost structure.

### Margin of Safety

Difference between actual ROAS and break-even ROAS.
Indicates how close the business is to becoming unprofitable.

### Risk Classification

* HIGH → ROAS below break-even
* MODERATE → Slightly above break-even
* LOW → Comfortable margin above break-even

---

## Scenario Analysis

Three scenarios are simulated:

* **Base Scenario** → Current performance
* **Pessimistic Scenario** → Increased ad spend and higher refund rate
* **Optimistic Scenario** → Reduced ad spend and lower refund rate

This allows evaluation of how sensitive profitability is to changes in performance.

---

## Dashboard Preview

![Dashboard](./dashboard_preview.png).png)

---

## Visualization

### Power BI Dashboard (Main Output)

* Interactive dashboard designed for business decision-making
* Combines KPIs, trends, and performance analysis
* Highlights:

  * Profitability vs break-even threshold
  * Best performing day
  * Efficiency of ad spend
  * Business risk level

### Python Visualization (Analytical Support)

* Scenario comparison chart (Base vs Pessimistic vs Optimistic)
* Used for validation of simulation results

---

## Strategic Insights

* The business is profitable but highly dependent on advertising performance
* Certain periods fall below break-even, indicating inefficiencies
* A strong margin of safety suggests low short-term risk
* Profitability is sensitive to changes in refund rates and ad spend

---

## Business Value

This project simulates how marketing performance directly impacts profitability in an e-commerce business.

It can be used to:

* Evaluate advertising efficiency
* Identify unprofitable periods
* Support short-term decision-making
* Understand financial risk exposure

The focus is on translating data into actionable business insights.

---

## Assumptions & Limitations

* The selected week is assumed to be representative of current business performance
* Data has been slightly adjusted to preserve confidentiality
* Seasonality and long-term trends are not included
* Cost structure is simplified (not full accounting profit)

This model focuses on operational decision-making rather than full financial reporting.

---

## How to Run

1. Install Python 3
2. Install dependencies:

```bash
pip install pandas matplotlib
```

3. Run the script:

```bash
python3 profitability_model.py
```

The script will:

* Print financial metrics
* Generate scenario analysis
* Save a visualization chart

---

## Project Structure

```
ecommerce-profitability-analysis/
│
├── data/
│   ├── raw_data.csv
│   └── ecommerce.db
│
├── src/
│   ├── profitability_model.py
│   └── database_setup.py
│
├── dashboard/
│   ├── ecommerce_dashboard.pbix
│   └── dashboard_preview.png
│
├── outputs/
│   └── profit_scenarios.png
│
├── README.md
├── requirements.txt
└── .gitignore
```

---

## Skills Demonstrated

**Data & Tools**

* SQL
* Python (pandas, matplotlib)
* Power BI

**Analytics**

* Financial modeling
* Break-even analysis
* Scenario simulation
* Risk assessment

**Business**

* Profitability analysis
* Data storytelling
* Decision-oriented insights

---

## Author

Adriana Fernández García
Business & Data Analytics
