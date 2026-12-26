# Bank Loan Analysis


## Dataset
Bank loan dataset with 38,576 loans issued in 2021 (public GitHub repository). Each row has loan amount, total payment received, interest rate, grade, term, purpose, state, income, debt-to-income ratio (DTI), employment length and loan status (Fully Paid, Current, Charged Off).

## Data cleaning
- Checked for duplicate loan ids and invalid amounts (none found).
- Converted the dates (day-month-year) to proper dates.
- Removed columns that are not needed (member id, employer name and three extra dates).
- Added **Region** (Northeast, Midwest, South, West) from the state, and bands for income, DTI and years of employment.

## Good loans vs bad loans
- **Good loans:** Fully Paid and Current (loans still being repaid).
- **Bad loans:** Charged Off (the bank has written the loan off).

## KPIs
| KPI | Value |
|---|---|
| Total applications | 38,576 |
| Funded amount | $435.8 million |
| Amount received | $473.1 million (108.6% of funded) |
| Good loans | 86.2% (33,243 loans, $370.2M funded) |
| Bad loans | 13.8% (5,333 loans, $65.5M funded) |
| Average interest rate | 12.05% |
| Average DTI | 13.33% |

Bad loans returned only $37.3M against $65.5M funded (56.9%), so the bank lost about $28M on them.

## Trends
- **Time:** monthly funded amount more than doubled during the year, from $25.0M in January to $54.0M in December. Money received was higher than money funded in every month.
- **Region:** South is the largest ($143.3M, 12,651 loans), then West ($125.0M), Northeast ($107.4M) and Midwest ($60.1M). The West has the highest bad loan rate (15.1%) and the Northeast the lowest (12.7%).
- **States:** California has the most loans (6,894). Among the large states Florida has the highest bad loan rate (17.3%) and Texas the lowest (11.3%).
- **Customers:** years of employment has very little effect (bad loan rate stays between 12.4% and 14.9%).

## Factors affecting repayment
Bad loan rate (share of loans charged off):
- **Grade:** A 5.7%, B 11.5%, C 16.0%, D 20.7%, E 24.8%, F 30.3%, G 31.3%.
- **Term:** 36 months 10.7% vs 60 months 22.3%.
- **Purpose:** small business is worst (25.6%); wedding (9.3%), major purchase (9.8%) and credit card (10.2%) are best.
- **Income:** lowest income quarter 16.9% vs highest 10.7%.
- **DTI:** under 10% is 12.0%; over 20% is 15.6%.
- **Verification:** verified customers had a higher bad loan rate (15.7%) than not verified (12.2%). This may be because larger or riskier loans are verified more often.

**About approval:** this dataset contains only loans that were funded, with no rejected applications, so approval factors cannot be measured. The analysis above shows what affects repayment.

## Suggestions
1. Lend less, or charge more, for grades E to G and 60-month loans.
2. Be careful with small business loans (25.6% bad).
3. Look at income and DTI together before approving, since low income with high DTI is the riskiest group.
4. Focus growth on low-risk purposes such as credit card, car and major purchase.
5. Check Florida and West region lending more closely.

## Dashboard
The Tableau dashboard has six KPI cards and nine charts: funded and received trend, good vs bad pie, grade bars, income vs DTI heatmap, region bars, purpose bars, employment line and a state bubble chart. Clicking a region bar filters the other charts.

## Files
- `Bank_Loan_Dashboard.twbx`: Tableau dashboard
- `bank_loan_data.csv`: original dataset
- `bank_loan_clean.csv`: cleaned data
- `bank_loan_analysis.py`: cleaning and analysis code (run it in the same folder as `bank_loan_data.csv`)
