import pandas as pd
from typing import List, Dict
import os
from datetime import datetime

class DataProcessor:
    def __init__(self, data_dir: str = "data"):
        self.data_dir = data_dir
        if not os.path.exists(self.data_dir):
            os.makedirs(self.data_dir)

    def save_to_csv(self, data: List[Dict], filename: str = "competitor_data.csv"):
        """
        Saves the processed data to a CSV file for Tableau consumption.
        """
        df = pd.DataFrame(data)
        # Add timestamp if not present
        if 'timestamp' not in df.columns:
            df['timestamp'] = datetime.now()
            
        filepath = os.path.join(self.data_dir, filename)
        
        # If file exists, append; otherwise create
        if os.path.exists(filepath):
            df.to_csv(filepath, mode='a', header=False, index=False)
        else:
            df.to_csv(filepath, index=False)
        
        print(f"Data saved to {filepath}")

    def prepare_tableau_export(self):
        """
        Perform any specific transformations needed for Tableau.
        """
        pass
