# E-commerce Profitability & Risk Simulator

## Project Overview

This project is a short-term financial simulation model built to evaluate the profitability and operational risk of an e-commerce business.

Using one representative week of operational data, the model estimates monthly performance, stress-tests advertising sensitivity, and evaluates sustainability through break-even and margin-of-safety analysis.

The goal is not only to calculate profit, but to understand how financially stable the business is under different scenarios.

---

## Business Problem

E-commerce businesses are often highly dependent on paid advertising performance. Small changes in:

- Advertising efficiency (ROAS)
- Refund rate
- Cost structure

can significantly affect profitability.

This model was created to answer a practical question:

Is the business financially sustainable under current performance conditions?

---

## Methodology

The model works as follows:

1. Load structured weekly data from a CSV file.
2. Estimate monthly revenue and costs using daily averages.
3. Calculate:
   - Monthly Profit
   - Gross Margin
   - Net Margin
   - ROAS (Return on Ad Spend)
4. Estimate the break-even ROAS.
5. Simulate pessimistic and optimistic scenarios.
6. Classify business risk based on margin of safety.

Data (CSV) and logic (Python) are separated, so the model can easily be reused with different datasets.

---

## Key Financial Metrics

### ROAS (Return on Ad Spend)
Revenue divided by advertising spend.  
Shows how dependent the business is on paid traffic efficiency.

### Break-even ROAS
Minimum ROAS required to reach zero profit given the current cost structure.

### Margin of Safety
Percentage difference between current ROAS and break-even ROAS.  
It indicates how much room the business has before becoming unprofitable.

### Risk Classification
- HIGH → ROAS below break-even
- MODERATE → Less than 10% above break-even
- LOW → Comfortable margin above break-even

---

## Scenario Analysis

Three scenarios are simulated:

- Base Scenario → Current performance
- Pessimistic Scenario → Higher refund rate and increased ad spend
- Optimistic Scenario → Lower refund rate and reduced ad spend

This helps evaluate how sensitive profitability is to changes in advertising performance and cost volatility.

---

## Strategic Insight

The model highlights the level of financial dependency on paid media performance.

It is designed as a simplified decision-support tool for short-term operational analysis, not as a complete financial forecasting system.

---

## Assumptions & Limitations

- The selected week is assumed to be representative of current business performance.
- The dataset has been slightly adjusted to preserve confidentiality while maintaining realistic financial proportions.
- Seasonality and long-term trends are not included.
- The cost structure is simplified and does not include all possible operating expenses (e.g., rent, software subscriptions, logistics overhead, payment gateway fees, taxes, or other indirect costs).

This model focuses on operational profitability rather than full accounting profit.

---

## How to Run

1. Install Python 3.
2. Install the required dependency:

```bash
pip install matplotlib
```

3. Run the script:

```bash
python3 project1.py
```

The script will:
- Print financial results in the terminal
- Display a scenario comparison chart
- Save the visualization as `profit_scenarios.png`

---

## Project Structure

```
ecommerce_analysis/
│
├── project1.py
├── data.csv
├── profit_scenarios.png
└── README.md
```

---

## Skills Demonstrated

- Financial modeling
- Break-even analysis
- Scenario simulation
- Risk classification
- CSV data handling
- Python scripting
- Business-oriented interpretation

---

## Author

Adriana Fernández García  
Business & Data Analytics