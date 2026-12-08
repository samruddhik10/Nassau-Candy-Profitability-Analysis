# Product Profitability and Margin Analysis – Nassau Candy Distributor

## 1. Abstract

This project analyzes the sales and profitability performance of Nassau Candy Distributor using data analytics and business intelligence techniques. The primary objective is to identify profitable products, evaluate division-wise performance, understand profit concentration, and detect products with low gross margins.

The analysis uses 10,194 sales records covering January 2024 to December 2025. Python, Pandas, NumPy, Matplotlib, Seaborn, and Streamlit were used for data processing, exploratory data analysis, profitability calculations, and dashboard development.

The dataset records total revenue of **$141,783.63**, gross profit of **$93,442.80**, and an overall gross margin of **65.91%**. The analysis reveals that the Chocolate division contributes approximately 95.06% of total gross profit. Furthermore, the five leading products account for approximately 95.06% of total gross profit, indicating a high concentration of profitability.

The project concludes with business recommendations supported by a dedicated interactive profitability intelligence dashboard.

## 2. Introduction

In a competitive distribution business, generating high sales revenue does not necessarily guarantee strong profitability. Businesses need to understand how much profit each product generates and how efficiently costs are managed.

Nassau Candy Distributor offers multiple products across different business divisions and regions. Analyzing product-level sales, costs, and gross profit can help management identify profitable products, detect margin risks, and make better pricing and product-management decisions.

This project applies data analytics techniques to transform raw sales data into meaningful business insights.

## 3. Problem Statement

Businesses often evaluate performance using sales revenue alone. However, revenue does not provide a complete picture of financial performance.

Products with high sales may have relatively low profit margins, while products with lower sales may contribute better margins.

The project addresses the following business questions:

- Which products generate the highest gross profit?
- Which products have comparatively low gross margins?
- Which business divisions contribute most to overall profitability?
- How concentrated is gross profit among the leading products?
- What cost and pricing patterns can be identified?
- How can business stakeholders monitor profitability more effectively?

## 4. Project Objectives

The main objectives are:

1. Understand and validate the sales dataset.
2. Perform data cleaning and exploratory data analysis.
3. Calculate revenue, cost, gross profit, and gross margin.
4. Analyze product-wise and division-wise profitability.
5. Identify high-performing and low-margin products.
6. Perform Pareto analysis to understand profit concentration.
7. Develop an interactive Streamlit dashboard.
8. Provide actionable business recommendations.

## 5. Dataset Description

The project uses the Nassau Candy Distributor sales dataset.

### Dataset overview

| Attribute | Details |
|---|---|
| Total records | 10,194 |
| Total columns | 18 |
| Analysis period | January 2024 – December 2025 |
| Number of products | 15 |
| Business divisions | Chocolate, Other, Sugar |
| Regions | Pacific, Atlantic, Interior, Gulf |

### Important dataset columns

| Column | Description |
|---|---|
| Order ID | Unique order reference |
| Order Date | Date when the order was placed |
| Ship Date | Recorded shipping date |
| Division | Business division |
| Region | Sales region |
| Product ID | Product identifier |
| Product Name | Product name |
| Sales | Revenue generated |
| Units | Number of units sold |
| Gross Profit | Profit generated before other operating expenses |
| Cost | Product cost |

The dataset contains order-level and product-level sales information that supports financial and profitability analysis.

## 6. Tools and Technologies

The following technologies were used:

- **Python:** Main programming language.
- **Pandas:** Data manipulation and analysis.
- **NumPy:** Numerical calculations.
- **Matplotlib:** Data visualization.
- **Seaborn:** Statistical visualization.
- **Plotly:** Interactive dashboard charts.
- **Streamlit:** Dashboard development.
- **Jupyter Notebook:** Exploratory data analysis.
- **VS Code:** Development environment.
- **Git and GitHub:** Version control and project management.

## 7. Data Cleaning and Validation

Data cleaning was performed before conducting the profitability analysis.

### 7.1 Data quality checks

The dataset was examined for:

- Missing values.
- Duplicate records.
- Duplicate row identifiers.
- Invalid numeric values.
- Negative or zero sales, cost, profit, and units.
- Incorrect date formats.
- Financial calculation inconsistencies.

### 7.2 Data validation results

| Validation check | Result |
|---|---|
| Original records | 10,194 |
| Missing values | 0 |
| Exact duplicate records | 0 |
| Duplicate Row IDs | 0 |
| Invalid financial values | 0 |
| Invalid units | 0 |
| Financial reconciliation | Passed |
| Records retained | 10,194 |

Duplicate Order IDs were identified, but these represent multiple product line items belonging to the same order. Therefore, they were not treated as duplicate records.

### 7.3 Financial validation

Gross profit was verified against the relationship:

**Gross Profit = Sales − Cost**

All records matched this relationship within a tolerance of $0.01.

### 7.4 Date quality observation

The recorded shipping dates produced unusually long intervals between order and shipping dates. The calculated intervals ranged from 904 to 1,642 days.

This indicates a potential date-quality or data-definition issue. Therefore, shipping duration was not used to draw conclusions about delivery performance or shipping efficiency.

## 8. Exploratory Data Analysis

Exploratory Data Analysis (EDA) was performed to understand the structure, distribution, and financial characteristics of the dataset.

### 8.1 Overall financial performance

| Financial metric | Value |
|---|---:|
| Total Sales | $141,783.63 |
| Total Cost | $48,340.83 |
| Total Gross Profit | $93,442.80 |
| Total Units Sold | 38,654 |
| Overall Gross Margin | 65.91% |
| Average Profit per Unit | $2.42 |

The business achieved a gross margin of 65.91%, meaning that approximately 65.91% of recorded sales revenue remained after accounting for the product costs included in the dataset.

### 8.2 Division-wise analysis

| Division | Sales | Gross Profit | Gross Margin |
|---|---:|---:|---:|
| Chocolate | $131,692.90 | $88,824.62 | 67.45% |
| Other | $9,663.25 | $4,333.45 | 44.84% |
| Sugar | $427.48 | $284.73 | 66.61% |

**Key observations:**

- Chocolate is the largest division by both revenue and gross profit.
- Chocolate contributes approximately 95.06% of total gross profit.
- Other has the lowest gross margin at approximately 44.84%.
- Sugar has a relatively strong gross margin of 66.61%, but its contribution to overall revenue is very small.

The Other division requires further investigation because its margin is considerably lower than the overall business margin.

### 8.3 Product-wise profitability

The product analysis identifies products that generate the highest gross profit.

| Product | Sales | Gross Profit | Gross Margin |
|---|---:|---:|---:|
| Wonka Bar - Scrumdiddlyumptious | $27,874.80 | $19,357.50 | 69.44% |
| Wonka Bar - Triple Dazzle Caramel | $28,485.00 | $18,610.20 | 65.33% |
| Wonka Bar - Milk Chocolate | $26,867.75 | $17,443.37 | 64.92% |
| Wonka Bar - Nutty Crunch Surprise | $23,574.95 | $16,819.95 | 71.35% |
| Wonka Bar - Fudge Mallows | $24,890.40 | $16,593.60 | 66.67% |

**Key observations:**

- Scrumdiddlyumptious generates the highest gross profit.
- Triple Dazzle Caramel generates the highest sales among the listed products.
- Nutty Crunch Surprise records the highest gross margin among the five leading products.
- The main Wonka chocolate products are important contributors to overall profitability.

### 8.4 Low-margin product analysis

The analysis also identifies products with comparatively low gross margins.

| Product | Gross Profit | Gross Margin |
|---|---:|---:|
| Kazookles | $92.75 | 7.69% |
| Fun Dip | $4.80 | 40.00% |
| Nerds | $7.00 | 46.67% |
| SweeTARTS | $28.70 | 46.67% |
| Lickable Wallpaper | $3,930.00 | 50.00% |

**Key observations:**

- Kazookles has the lowest gross margin at approximately 7.69%.
- Fun Dip, Nerds, and SweeTARTS also have relatively low margins.
- Lickable Wallpaper generates meaningful gross profit despite its lower margin.

A low total gross profit does not necessarily mean that a product is unprofitable. Sales volume and product demand should also be considered before making product-management decisions.

## 9. Advanced Profitability Analysis

### 9.1 Pareto analysis

Pareto analysis was performed to understand how much of the total gross profit is generated by the leading products.

The five highest-profit products contribute approximately 95.06% of total gross profit.

| Product | Profit Contribution | Cumulative Contribution |
|---|---:|---:|
| Scrumdiddlyumptious | 20.72% | 20.72% |
| Triple Dazzle Caramel | 19.92% | 40.63% |
| Milk Chocolate | 18.67% | 59.30% |
| Nutty Crunch Surprise | 18.00% | 77.30% |
| Fudge Mallows | 17.76% | 95.06% |

**Business interpretation:**

Profitability is highly concentrated among a small number of products. These products should receive close attention in inventory planning, pricing decisions, and sales management.

The business should also evaluate opportunities to improve the contribution of other products to reduce dependence on a small product group.

### 9.2 Margin risk analysis

Margin risk analysis was performed to identify products with low gross margins and low profit per unit.

Some notable observations include:

- Kazookles generates approximately $0.25 gross profit per unit.
- Fun Dip generates approximately $0.60 gross profit per unit.
- Nerds generates approximately $0.70 gross profit per unit.
- Wonka Gum generates approximately $0.65 gross profit per unit.
- The main Wonka chocolate products generate approximately $2.11–$2.50 gross profit per unit.

Kazookles deserves particular attention because of its low margin and low profit per unit.

### 9.3 Margin stability analysis

Monthly product-level margins were examined across the analysis period.

The analysis identified 219 monthly-product observations across 24 months. All 15 products showed effectively zero measured monthly gross-margin volatility in the available data.

This may indicate that product-level costs and selling prices remain fixed or follow consistent assumptions in the dataset.

However, this observation should not be interpreted as proof that actual business margins never fluctuate. Some products also have relatively few active months, which limits the strength of conclusions about long-term stability.

## 10. Interactive Profitability Intelligence Dashboard

A Streamlit dashboard was developed to make profitability analysis accessible through an interactive interface.

### 10.1 Dashboard features

The dashboard includes four major sections:

**1. Overview**

- Total revenue.
- Gross profit.
- Gross margin.
- Units sold.
- Total cost.
- Profit per unit.
- Revenue and profit trends.
- Top-performing products.

**2. Product Analysis**

- Product-wise financial performance.
- Product revenue and gross profit.
- Gross-margin comparisons.
- Product search and filtering.

**3. Division Performance**

- Division-wise sales.
- Division-wise gross profit.
- Gross-margin comparisons.
- Business division filtering.

**4. Margin Diagnostics**

- Low-margin product identification.
- Profitability risk analysis.
- Product-level margin diagnostics.

### 10.2 Interactive filters

The dashboard provides:

- Order date range selection.
- Business division selection.
- Product search.
- Minimum gross margin threshold.

These filters allow users to examine different subsets of the dataset and understand how product and division performance changes.

### 10.3 Dashboard validation

The dashboard was tested to verify its filters, charts, product tables, and financial calculations.

The full-dataset KPI values matched the independently verified analysis results:

- Revenue: $141,783.63
- Gross Profit: $93,442.80
- Gross Margin: 65.91%
- Units Sold: 38,654
- Total Cost: $48,340.83
- Profit per Unit: $2.42

This confirmed that the dashboard calculations were consistent with the profitability analysis.

## 11. Business Recommendations

Based on the findings, the following recommendations are proposed.

### 11.1 Focus on high-performing products

The five leading products contribute approximately 95.06% of total gross profit.

The business should monitor their inventory availability, sales performance, and pricing to protect their contribution to profitability.

### 11.2 Investigate low-margin products

Kazookles has a gross margin of approximately 7.69%.

Management should review its selling price, procurement cost, discounts, and associated product costs to identify possible margin improvements.

### 11.3 Improve Other division profitability

The Other division has a gross margin of approximately 44.84%, which is lower than the overall business margin.

A product-level review of this division may reveal opportunities for better pricing and cost control.

### 11.4 Monitor profitability rather than revenue alone

Sales revenue should not be the only performance indicator.

Management should regularly evaluate gross profit, gross margin, and profit per unit when making product and pricing decisions.

### 11.5 Diversify profit contribution

The high concentration of gross profit among five products creates potential dependence on those products.

The business should investigate opportunities to improve the profitability and sales contribution of other products.

### 11.6 Improve data quality

The unusual shipping-date intervals should be investigated with the data owner.

Accurate date information is important for future delivery-performance analysis and operational decision-making.

## 12. Limitations

The project has the following limitations:

1. The analysis is based only on the fields available in the supplied dataset.
2. Gross profit is calculated from recorded sales and product costs; it does not necessarily represent net profit after operating expenses, taxes, and other overheads.
3. Unusually long recorded shipping intervals prevent reliable conclusions about delivery efficiency.
4. The dataset does not provide sufficient information to establish the reasons behind low product margins.
5. Observed margin stability may reflect consistent data assumptions rather than actual real-world business conditions.
6. Recommendations are based on historical dataset patterns and should be validated using additional business information before implementation.

## 13. Conclusion

The Nassau Candy Distributor Product Profitability and Margin Analysis project demonstrates how data analytics can support business decision-making.

The analysis identified an overall gross margin of 65.91% and total gross profit of $93,442.80. Chocolate emerged as the strongest business division, contributing approximately 95.06% of total gross profit. The Pareto analysis also showed that the five leading products contribute approximately 95.06% of total gross profit.

The project identified low-margin products, highlighted opportunities for cost and pricing reviews, and developed an interactive Streamlit dashboard for monitoring profitability.

Overall, the project demonstrates the practical application of Python-based data analysis, financial metrics, exploratory data analysis, visualization, and business intelligence to solve a real-world profitability analysis problem.

## 14. Future Scope

The project can be extended through:

- Integration of real-time sales data.
- Sales and demand forecasting.
- Product-level pricing optimization.
- Inventory optimization.
- Automated profitability alerts.
- More detailed customer profitability analysis.
- Improved shipping-date validation and delivery-performance analysis.
- Automated report generation for management.

These enhancements can help transform the current dashboard into a more comprehensive business intelligence solution.

---

**Project:** Nassau Candy Distributor – Product Profitability and Margin Analysis

**Technologies:** Python, Pandas, NumPy, Matplotlib, Seaborn, Plotly, Streamlit, Jupyter Notebook, Git and GitHub.
