import pandas as pd

raw = pd.read_csv('bank_loan_data.csv')

# 1. Cleaning
df = raw.drop_duplicates(subset='id').copy()
df['term'] = df['term'].str.strip()
df['emp_title'] = df['emp_title'].fillna('Not provided')
for c in ['issue_date', 'last_credit_pull_date', 'last_payment_date', 'next_payment_date']:
    df[c] = pd.to_datetime(df[c], format='%d-%m-%Y')
df = df.drop(columns=['member_id', 'last_credit_pull_date', 'last_payment_date', 'next_payment_date', 'emp_title'])
df = df[(df['loan_amount'] > 0) & (df['annual_income'] > 0)]

# 2. Good vs bad loans (Current loans are still being repaid, so they count as good)
df['Loan Class'] = df['loan_status'].map({'Fully Paid': 'Good Loan', 'Current': 'Good Loan', 'Charged Off': 'Bad Loan'})

# 3. Region from state (US census regions)
regions = {
 'Northeast': 'CT ME MA NH RI VT NJ NY PA',
 'Midwest': 'IL IN MI OH WI IA KS MN MO NE ND SD',
 'South': 'DE FL GA MD NC SC VA DC WV AL KY MS TN AR LA OK TX',
 'West': 'AZ CO ID MT NV NM UT WY AK CA HI OR WA'}
m = {s: r for r, v in regions.items() for s in v.split()}
df['Region'] = df['address_state'].map(m).fillna('Other')

# 4. Bands
df['Income Band'] = pd.qcut(df['annual_income'], 4, labels=['1) Low', '2) Mid-low', '3) Mid-high', '4) High']).astype(str)
df['DTI Band'] = pd.cut(df['dti'], [-1, 0.10, 0.15, 0.20, 5], labels=['1) Under 10%', '2) 10-15%', '3) 15-20%', '4) Over 20%']).astype(str)
def exp(x):
    if x.startswith('<'): return '01) Under 1 yr'
    n = int(x.split()[0].replace('+', ''))
    return f"{n + 1:02d}) {n}+ yrs" if '+' in x else (f"{n + 1:02d}) 1 yr" if n == 1 else f"{n + 1:02d}) {n} yrs")
df['Experience'] = df['emp_length'].map(exp)
df['Issue Month'] = df['issue_date'].dt.strftime('%m %b')
df = df.rename(columns={'address_state': 'State', 'purpose': 'Purpose', 'grade': 'Grade', 'term': 'Term',
                        'home_ownership': 'Home Ownership', 'verification_status': 'Verification',
                        'application_type': 'Application Type'})
df['Bad Flag'] = (df['Loan Class'] == 'Bad Loan').astype(int)
df['Purpose'] = df['Purpose'].str.replace('_', ' ').str.title()
df.to_csv('bank_loan_clean.csv', index=False)

# 5. Summary
tot = len(df); b = df['Loan Class'] == 'Bad Loan'
print('rows', len(raw), '->', tot, 'funded', df.loan_amount.sum(), 'received', df.total_payment.sum(), 'avg int', round(df.int_rate.mean(), 4), 'avg dti', round(df.dti.mean(), 4))
print('good', round((~b).mean(), 4), 'bad', round(b.mean(), 4), 'good funded', df[~b].loan_amount.sum(), 'bad funded', df[b].loan_amount.sum(), 'good recd', df[~b].total_payment.sum(), 'bad recd', df[b].total_payment.sum())
df['bad'] = df['Bad Flag']
for g in ['Grade', 'Term', 'Income Band', 'DTI Band', 'Verification', 'Home Ownership', 'Region', 'Experience']:
    print(df.groupby(g)['bad'].mean().round(3).to_dict())
print(df.groupby('Purpose')['bad'].agg(['mean', 'count']).round(3).sort_values('mean').to_string())
print(df.groupby('Issue Month')[['loan_amount', 'total_payment']].sum().to_string())
print(df.groupby('State')['bad'].agg(['mean', 'count']).sort_values('count').tail(6).round(3).to_string())
print(df.groupby('Region')[['loan_amount', 'total_payment']].sum().to_string(), df.groupby('Region').size().to_dict())
