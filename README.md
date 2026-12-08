# Nassau Candy Distributor – Product Profitability & Margin Analysis

An end-to-end data analytics and business intelligence project that analyzes product profitability, gross margins, division performance, and profit concentration using Python and Streamlit.

## Project Overview

Sales revenue alone does not indicate how profitable a business is. This project analyzes sales, costs, and gross profit to identify high-performing products, detect low-margin products, and uncover opportunities for better business decisions.

The project includes data cleaning, exploratory data analysis (EDA), advanced profitability analysis, and an interactive Streamlit dashboard.

## Business Objectives

- Analyze overall sales and profitability.
- Identify products generating the highest gross profit.
- Detect products with low gross margins.
- Compare profitability across business divisions.
- Understand profit concentration using Pareto analysis.
- Build an interactive dashboard for business stakeholders.
- Provide data-driven business recommendations.

## Dataset Overview

| Attribute | Details |
|---|---|
| Total Records | 10,194 |
| Total Columns | 18 |
| Analysis Period | January 2024 – December 2025 |
| Products | 15 |
| Business Divisions | Chocolate, Other, Sugar |
| Regions | Pacific, Atlantic, Interior, Gulf |

## Key Business Results

| KPI | Result |
|---|---:|
| Total Revenue | $141,783.63 |
| Total Cost | $48,340.83 |
| Gross Profit | $93,442.80 |
| Gross Margin | 65.91% |
| Units Sold | 38,654 |
| Profit per Unit | $2.42 |

## Key Insights

### 1. Division Performance

- Chocolate generated $88,824.62 in gross profit.
- Chocolate contributed approximately 95.06% of total gross profit.
- Other recorded the lowest division gross margin at 44.84%.
- Sugar recorded a gross margin of 66.61%, but its revenue contribution was small.

### 2. Product Profitability

The leading products by gross profit were:

| Product | Gross Profit |
|---|---:|
| Wonka Bar - Scrumdiddlyumptious | $19,357.50 |
| Wonka Bar - Triple Dazzle Caramel | $18,610.20 |
| Wonka Bar - Milk Chocolate | $17,443.37 |
| Wonka Bar - Nutty Crunch Surprise | $16,819.95 |
| Wonka Bar - Fudge Mallows | $16,593.60 |

### 3. Profit Concentration

The five highest-profit products contribute approximately 95.06% of total gross profit, indicating a high concentration of profitability.

### 4. Margin Risk

Kazookles recorded the lowest gross margin at approximately 7.69%, making it a priority for further pricing and cost analysis.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data analysis and processing |
| Pandas | Data manipulation |
| NumPy | Numerical calculations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Plotly | Interactive charts |
| Streamlit | Interactive dashboard |
| Jupyter Notebook | Exploratory analysis |
| Git & GitHub | Version control |

## Project Structure

```text
Nassau-Candy-Profitability-Analysis/
│
├── data/
│   ├── Nassau Candy Distributor.csv
│   └── cleaned_nassau_candy.csv
│
├── notebooks/
│   └── 01_data_understanding.ipynb
│
├── src/
│   ├── data_cleaning.py
│   ├── clean_dataset.py
│   ├── eda_analysis.py
│   └── profitability_analysis.py
│
├── dashboard/
│   └── app.py
│
├── reports/
│   ├── research_paper.md
│   ├── executive_summary.md
│   ├── product_analysis.csv
│   ├── division_analysis.csv
│   ├── region_analysis.csv
│   ├── state_analysis.csv
│   ├── monthly_analysis.csv
│   ├── monthly_product_margin.csv
│   ├── profit_pareto.csv
│   └── profitability_diagnostics.csv
│
├── screenshots/
│
├── requirements.txt
└── README.md
```

## Dashboard Features

The Streamlit dashboard provides four analytical sections:

### Overview
- Total revenue
- Gross profit
- Gross margin
- Units sold
- Total cost
- Profit per unit
- Revenue and profit trends
- Top-performing products

### Product Analysis
- Product-wise sales and profitability
- Gross-profit comparisons
- Gross-margin analysis
- Product search

### Division Performance
- Division-wise sales
- Division-wise gross profit
- Division margin comparisons

### Margin Diagnostics
- Low-margin product identification
- Profitability risk analysis
- Product-level margin diagnostics

### Interactive Filters
- Order date range
- Business division
- Product search
- Minimum gross margin

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/samruddhik10/Nassau-Candy-Profitability-Analysis.git
cd Nassau-Candy-Profitability-Analysis
```

Replace `YOUR_GITHUB_REPOSITORY_URL` with your actual GitHub repository URL.

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

### 3. Activate the environment (macOS/Linux)

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the dashboard

```bash
streamlit run dashboard/app.py
```

The dashboard will open in your default browser.

## Data Quality and Limitations

- The dataset contains 10,194 records and no missing values.
- Financial calculations were validated against Sales minus Cost.
- Duplicate Order IDs represent multiple product line items and were retained.
- Recorded shipping intervals appear unusually long and require clarification. Shipping efficiency conclusions were therefore excluded.
- Gross profit does not include all possible operating expenses and should not be interpreted as net profit.

## Project Deliverables

- Cleaned dataset
- Exploratory data analysis
- Product profitability analysis
- Division performance analysis
- Pareto analysis
- Profitability diagnostics
- Interactive Streamlit dashboard
- Research paper
- Executive summary

## Conclusion

This project demonstrates the practical application of Python-based data analytics and business intelligence to a real-world profitability problem.

By combining financial analysis, visualization, and interactive dashboard development, it transforms raw sales data into actionable insights that support better product, pricing, and profitability decisions.

---

**Project Domain:** Data Analytics | Business Intelligence | Profitability Analysis

**Developed using:** Python, Pandas, NumPy, Plotly, and Streamlit