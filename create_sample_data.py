import pandas as pd
import os
import random

# Expanded list of Pune localities
areas = [
    'Wakad', 'Akurdi', 'Ambegaon Budruk', 'Aundh', 
    'Baner', 'Hinjewadi', 'Bavdhan', 'Kothrud', 
    'Viman Nagar', 'Kharadi', 'Hadapsar', 'Magarpatta',
    'Pimple Saudagar', 'Pimple Nilakh', 'Ravet'
]

years = [2021, 2022, 2023, 2024]

data = {
    'year': [],
    'area': [],
    'price': [],
    'demand': [],
    'size': []
}

# Base stats for realistic variation
base_prices = {
    'Wakad': 5500, 'Akurdi': 4500, 'Ambegaon Budruk': 4200, 'Aundh': 8000,
    'Baner': 7500, 'Hinjewadi': 5800, 'Bavdhan': 6000, 'Kothrud': 9000,
    'Viman Nagar': 8500, 'Kharadi': 6500, 'Hadapsar': 5000, 'Magarpatta': 7000,
    'Pimple Saudagar': 6200, 'Pimple Nilakh': 6800, 'Ravet': 4800
}

for area in areas:
    base_price = base_prices.get(area, 5000)
    base_demand = random.randint(50, 80)
    
    for i, year in enumerate(years):
        # Simulate growth
        growth_factor = 1 + (0.05 * i) + (random.uniform(-0.02, 0.03)) # ~5% growth/year with noise
        
        price = int(base_price * growth_factor)
        demand = int(base_demand + (i * 5) + random.randint(-5, 5))
        size = random.choice([850, 900, 950, 1000, 1100, 1200])
        
        data['year'].append(year)
        data['area'].append(area)
        data['price'].append(price)
        data['demand'].append(demand)
        data['size'].append(size)

df = pd.DataFrame(data)
output_path = 'backend/real_estate/data/real_estate_data.xlsx'
os.makedirs(os.path.dirname(output_path), exist_ok=True)
df.to_excel(output_path, index=False)
print(f"Created {output_path} with {len(areas)} areas and {len(df)} rows.")
