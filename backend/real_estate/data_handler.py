import pandas as pd
import os
from django.conf import settings

class DataHandler:
    _instance = None
    _df = None

    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance

    def __init__(self):
        self.load_data()

    def load_data(self):
        file_path = os.path.join(settings.BASE_DIR, 'real_estate', 'data', 'real_estate_data.xlsx')
        try:
            self._df = pd.read_excel(file_path)
            # Normalize column names to lowercase
            self._df.columns = [c.lower() for c in self._df.columns]
            print(f"Loaded data from {file_path}: {len(self._df)} rows")
        except Exception as e:
            print(f"Error loading Excel file: {e}")
            self._df = pd.DataFrame()

    def get_all_areas(self):
        if self._df.empty:
            return []
        return sorted(self._df['area'].unique().tolist())

    def filter_by_area(self, area_name):
        if self._df.empty:
            return pd.DataFrame()
        return self._df[self._df['area'].str.lower() == area_name.lower()]

    def get_data_for_areas(self, area_names):
        if self._df.empty:
            return pd.DataFrame()
        # Filter where area is in the list (case insensitive)
        area_names_lower = [a.lower() for a in area_names]
        return self._df[self._df['area'].str.lower().isin(area_names_lower)]

    def get_price_trend(self, area_name):
        df_area = self.filter_by_area(area_name)
        if df_area.empty:
            return []
        return df_area[['year', 'price']].sort_values('year').to_dict('records')

    def get_demand_trend(self, area_name):
        df_area = self.filter_by_area(area_name)
        if df_area.empty:
            return []
        return df_area[['year', 'demand']].sort_values('year').to_dict('records')
    
    def get_growth(self, area_name, years=3):
        df_area = self.filter_by_area(area_name)
        if df_area.empty:
            return None
        
        df_sorted = df_area.sort_values('year', ascending=False)
        if len(df_sorted) < 2:
            return None
            
        latest = df_sorted.iloc[0]
        # Try to find data from N years ago
        target_year = latest['year'] - years + 1 # e.g. 2023 - 3 + 1 = 2021 (inclusive range)
        
        # If exact N years not found, take the oldest available
        oldest = df_sorted.iloc[-1]
        
        growth_pct = ((latest['price'] - oldest['price']) / oldest['price']) * 100
        return {
            'growth_percent': round(growth_pct, 2),
            'start_year': int(oldest['year']),
            'end_year': int(latest['year']),
            'start_price': float(oldest['price']),
            'end_price': float(latest['price'])
        }
