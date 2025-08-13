import json
import hashlib
import numpy as np
import pandas as pd

# Generate investment portfolio data based on email hash
email = '23f3002416@ds.study.iitm.ac.in'
hash_obj = hashlib.md5(email.encode())
seed = int(hash_obj.hexdigest()[:8], 16) % 10000
np.random.seed(seed)

# Define sectors and assets
sectors_assets = {
    'Finance': ['Wells Fargo', 'JPMorgan Chase', 'Bank of America', 'Goldman Sachs'],
    'Healthcare': ['Johnson & Johnson', 'Pfizer', 'UnitedHealth', 'Merck'],
    'Technology': ['Apple', 'Microsoft', 'Google', 'Amazon'],
    'Energy': ['Chevron', 'ExxonMobil', 'ConocoPhillips', 'BP'],
    'Consumer': ['Procter & Gamble', 'Coca-Cola', 'Nike', 'Home Depot']
}

# Generate realistic investment data
data = []
for sector, assets in sectors_assets.items():
    for asset in assets:
        # Generate investment amount (5M to 15M range)
        investment = np.random.uniform(5000000, 15000000)
        data.append({
            'sector': sector,
            'asset': asset,
            'investment': int(investment)
        })

# Save as CSV for RAWGraphs
df = pd.DataFrame(data)
df.to_csv('portfolio_data.csv', index=False)

print('Portfolio data generated successfully for RAWGraphs Circle Packing')
print(f'Total records: {len(data)}')
print(f'Total investment: ${df.investment.sum():,.0f}')
print('\nSample data:')
print(df.head(3).to_string(index=False))