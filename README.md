# Retail Sales Data Analysis

A Python-based data analysis project exploring 2 years (2024-2025) of retail
sales data across regions, product categories, and sales channels. Built to
practice exploratory data analysis (EDA), KPI reporting, and data
visualization using pandas and matplotlib.

## Overview

This project analyzes 2,000 retail transactions to answer key business
questions:
- What is the overall revenue trend month over month?
- Which regions and product categories drive the most revenue?
- How do discounts affect average order value?
- What's the revenue split between online and in-store channels?

## Tech Stack

- **Python** - pandas, numpy, matplotlib
- **Jupyter Notebook** - for exploratory analysis
- **CSV** - data storage

## Project Structure

```
sales-data-analysis/
├── data/
│   ├── generate_data.py     # generates the synthetic dataset
│   └── retail_sales.csv     # sales transaction data
├── outputs/                 # generated charts (PNG)
├── analysis.py               # main analysis script
├── requirements.txt
└── README.md
```

## Key Insights

- **Total Revenue:** $1,135,268 across 2,000 orders
- **Average Order Value:** $567.63
- **Top Region:** South, contributing the highest total revenue
- **Top Category:** Electronics, generating ~60% more revenue than the next
  closest category
- Higher discount tiers show a measurable increase in average order revenue,
  suggesting discounting drives basket size in this dataset

## How to Run

```bash
pip install -r requirements.txt
python data/generate_data.py   # generates data/retail_sales.csv
python analysis.py             # runs analysis, saves charts to /outputs
```

## Sample Output

Charts generated include:
- Monthly revenue trend
- Revenue by region
- Revenue by product category
- Discount impact on average order value
- Online vs. in-store revenue split

## Author

Thammisetti Mohan
[LinkedIn](https://www.linkedin.com/in/thammisetti-mohan-55a845385) | [GitHub](https://github.com/Mohancena01)
