📊 Retail Profitability Analysis – Task 2

📌 Project Overview

This project focuses on analyzing retail sales data to understand sales performance, costs, gross profit, profit margins, and product returns.

The objective is to transform retail transaction data into meaningful business insights using data analysis and visualization.

🎯 Project Objectives

- Calculate net sales, total cost, and gross profit.
- Analyze monthly sales and profitability.
- Compare category-wise performance.
- Evaluate product return rates.
- Identify important business insights.
- Validate input data quality.

🛠️ Tools & Technologies

- Python
- Pandas
- Microsoft Excel / WPS Office
- Power BI
- GitHub
- CSV

📈 Key Performance Indicators

KPI| Result
Net Sales| ₹6,99,180.00
Total Cost| ₹4,54,517.12
Gross Profit| ₹2,44,662.88
Gross Margin| 34.99%

KPI Formulas

- Net Sales = Quantity × Unit Price
- Cost = Quantity × Unit Cost
- Gross Profit = Net Sales − Cost
- Gross Margin (%) = (Gross Profit / Net Sales) × 100
- Return Rate (%) = (Returned Transactions / Valid Transactions) × 100

📅 Monthly Analysis

- Highest Net Sales: March – ₹1,50,400.00
- Highest Gross Profit: May – ₹51,560.21
- Highest Gross Margin: February – 37.13%
- Lowest Return Rate: May – 3.96%

🏷️ Category Analysis

- Highest Net Sales: Home – ₹1,90,450.00
- Highest Gross Profit: Home – ₹68,606.18
- Highest Gross Margin: Home – 36.02%
- Lowest Return Rate: Office – 6.03%
- Highest Return Rate: Electronics – 10.08%

🔄 Project Workflow

1. Understand the raw retail dataset.
2. Clean and prepare transaction data.
3. Calculate sales, cost, and profitability KPIs.
4. Perform monthly and category-wise analysis.
5. Analyze regional profitability.
6. Create an analytical workbook and Power BI dashboard.
7. Perform input validation tests.
8. Document findings and results.

🧪 Input Validation

Three validation scenarios were considered:

Test Case| Observed Result| Status
Normal Input| Workbook KPI values available; formula-level verification pending| Pending
Empty Input| Validation script identified a completely empty CSV file| Pass
Invalid Input| Script detected negative quantity, non-numeric unit price, invalid date, and invalid returned value| Pass

Note: Empty and invalid input results represent tests of the Python validation script. They do not establish that the complete workbook workflow handles these cases automatically.

💡 Key Business Insights

- March recorded the highest monthly net sales.
- May generated the highest monthly gross profit.
- February achieved the highest gross margin.
- Home category performed strongly in sales and profitability.
- Office category recorded the lowest return rate.

📁 Project Files

- "Task2_Retail_Sales_Margin_Analysis.xlsx" – Analysis workbook
- "Retail_Profitability_Dashboard.pbix" – Power BI dashboard
- "README_Task2_Findings.md" – Project documentation
- "retail-sales-raw.csv" – Raw dataset
- "retail-sales-cleaned.csv" – Cleaned dataset
- "clean_data.py" – Data cleaning script
- ---

# 📊 Task 4 – Quantified Recommendations

## Objective
The objective of Task 4 is to identify and rank profitability improvement opportunities and estimate their potential financial impact.

## Key Findings
- West region sales: ₹1,95,320
- Home category sales: ₹1,90,450
- March monthly sales: ₹1,50,400

## Ranked Recommendations

1. **West Region:** Review regional product mix, pricing, and costs to identify margin improvement opportunities.
2. **Home Category:** Investigate product-level margins and identify opportunities to improve profitability.
3. **March Performance:** Review March sales mix and margins to understand opportunities for improvement.

## Illustrative Impact Scenarios

Assumption: A 1 percentage-point improvement in gross margin on the relevant sales baseline.

| Opportunity | Baseline Sales | Estimated Impact |
|---|---:|---:|
| West Region | ₹1,95,320 | ₹1,953.20 |
| Home Category | ₹1,90,450 | ₹1,904.50 |
| March | ₹1,50,400 | ₹1,504.00 |

**Note:** These are illustrative estimates, not guaranteed results. The opportunities overlap, so their impacts should not be added together.

## Validation Evidence
Previously documented validation scenarios:
- Normal input: Reconciled to previously documented Task 2 KPI totals.
- Empty input: Empty CSV was identified by the validation script.
- Invalid input: Invalid values, including negative quantity and non-numeric unit price, were detected.

The empty and invalid cases have not all been re-tested as part of Task 4.

## Limitations
- The dataset is fictional and intended for practice.
- Impact estimates depend on an assumed 1 percentage-point margin improvement.
- Further product-level analysis is required before implementing recommendations.

## Task 4 Deliverables
- Task4_Impact_Calculations.xlsx
- Task4_Decision_Memo.docx
- Task4_Presentation_Content.docx
- README_Task4.md
- retail-sales-task4-working.csv

📝 Conclusion

This project demonstrates practical data analytics skills, including data cleaning, KPI calculations, profitability analysis, data validation, and business reporting.

It helped develop hands-on experience in Python, Pandas, Excel, Power BI, and GitHub.
