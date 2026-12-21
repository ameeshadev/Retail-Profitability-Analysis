# Retail Profitability Analysis – Task 2

## Project Overview
This project analyzes retail transaction data to understand sales, costs, gross profit, profit margins, and product returns.

## Objectives
- Calculate net sales and gross profit.
- Analyze monthly and category-wise performance.
- Review return rates.
- Identify important business findings.

## KPI Definitions
- **Net Sales:** Sum of quantity × unit price for valid, non-returned transactions.
- **Cost:** Sum of quantity × unit cost for the same valid, non-returned transactions.
- **Gross Profit:** Net Sales − Cost.
- **Gross Margin (%):** Gross Profit ÷ Net Sales × 100.
- **Return Rate (%):** Returned valid transactions ÷ all valid transactions × 100.

## Monthly Findings
- Highest net sales: March – ₹150,400.00.
- Highest gross profit: May – ₹51,560.21.
- Highest gross margin: February – 37.13%.
- Lowest return rate: May – 3.96%.
- Lowest net sales: January – ₹122,380.00.

## Category Findings
- Home had the highest net sales: ₹190,450.00.
- Home had the highest gross profit: ₹68,606.18.
- Home had the highest gross margin: 36.02%.
- Office had the lowest return rate: 6.03%.
- Electronics had the highest return rate: 10.08%.

## Methodology
1. Use the cleaned retail transaction data from Task 1.
2. Exclude returned transactions from net sales and cost calculations.
3. Calculate net sales, cost, gross profit, and gross margin.
4. Group results by month and category.
5. Calculate return rates using valid transaction counts.
6. Review the workbook summaries and document findings.

## Validation
The analysis should be checked with at least these cases:
1. **Normal input:** Confirm that valid sales and profit calculations match the KPI formulas.
2. **Empty or missing input:** Confirm that the workflow handles an empty or missing input file without producing misleading totals.
3. **Invalid input:** Confirm that invalid values or constraint violations are flagged or handled according to the cleaning rules.

Record the expected result, observed result, and evidence for each validation case in the supplied validation evidence file.

## Assumptions and Limitations
- Returned transactions are excluded from net sales and cost calculations.
- The analysis is based on the supplied retail dataset.
- Findings describe the available dataset and should not be treated as forecasts.
- Any missing or invalid values should be handled using the documented cleaning rules from Task 1.

## Files
- Analysis workbook: `Task2_Retail_Sales_Margin_Analysis.xlsx`
- Validation evidence: `Task2_Validation_Evidence.csv`
- This README: `README_Task2_Findings.md`
