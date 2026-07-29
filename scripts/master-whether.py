import pandas as pd
import os
import numpy as np

# 1. Setup the paths to your folders (from your Image 1)
folders = {
    'soil': 'soil_moisture-new',
    'humidity': 'relative_humidity-new',
    'precip': 'precipitation-new',
    'wind_dir': 'wind_dir-new',
    'wind_speed': 'wind_speed-new'
}

def load_nasa_csv(folder_path):
    # NASA POWER files usually have 10-12 rows of headers. 
    # We find the one file in the folder and load it.
    files = [f for f in os.listdir(folder_path) if f.endswith('.csv')]
    if not files: return None
    
    file_path = os.path.join(folder_path, files[0])
    # skiprows=10 skips the '-BEGIN HEADER-' section automatically
    df = pd.read_csv(file_path, skiprows=10)
    return df

print("Starting the Merge...")

# 2. Load and Merge
master_df = None

for key, path in folders.items():
    temp_df = load_nasa_csv(path)
    if master_df is None:
        master_df = temp_df
    else:
        # We merge on the coordinates and the date
        master_df = pd.merge(master_df, temp_df, on=['LAT', 'LON', 'YEAR', 'DOY'])

print("Initial Merge Complete. Normalizing for Fire Risk...")

# 3. THE RISK MATH (Normalization)
# We turn units into a 0.0 to 1.0 scale
# Formula: (Value - Min) / (Max - Min)

# Humidity: LOW humidity = HIGH risk. We invert this.
master_df['risk_humidity'] = 1 - ((master_df['RH2M'] - master_df['RH2M'].min()) / (master_df['RH2M'].max() - master_df['RH2M'].min()))

# Soil Moisture: DRY soil = HIGH risk. We invert this.
master_df['risk_soil'] = 1 - ((master_df['GWETTOP'] - master_df['GWETTOP'].min()) / (master_df['GWETTOP'].max() - master_df['GWETTOP'].min()))

# Wind Speed: HIGH wind = HIGH risk.
master_df['risk_wind'] = (master_df['WS2M'] - master_df['WS2M'].min()) / (master_df['WS2M'].max() - master_df['WS2M'].min())

# 4. Save the Final Product
master_df.to_csv('Weather_Risk_Master.csv', index=False)
print("SUCCESS! Weather_Risk_Master.csv is ready for Person 3.")