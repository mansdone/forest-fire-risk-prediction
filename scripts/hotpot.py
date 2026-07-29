import pandas as pd
import numpy as np
import os

# 1. Setup paths
base_path = r"C:\Users\jawwa\OneDrive\Desktop\final datasets\final datasets\Dataset"
input_file = os.path.join(base_path, "fire_full_clean.csv") 

print("🔥 Transforming Hotspots into Model Labels...")

# 2. Load the data
df = pd.read_csv(input_file)

# 3. FIXED: Handle the Date with 'mixed' format to prevent the ValueError
df['acq_date'] = pd.to_datetime(df['acq_date'], dayfirst=True, format='mixed')
df['YEAR'] = df['acq_date'].dt.year
df['DOY'] = df['acq_date'].dt.dayofyear

# 4. Clean the "Confidence" column
df = df[df['confidence'].isin(['n', 'h'])].copy()

# 5. SPATIAL SNAPPING
df['LAT_SNAP'] = (np.round(df['latitude'] / 0.5) * 0.5)
df['LON_SNAP'] = (np.round(df['longitude'] / 0.625) * 0.625)

# 6. Final Polish
df['FIRE_LABEL'] = 1
output_cols = ['LAT_SNAP', 'LON_SNAP', 'YEAR', 'DOY', 'FIRE_LABEL', 'frp']
final_labels = df[output_cols].drop_duplicates()

# 7. Save
output_path = os.path.join(base_path, "Final_Fire_Labels.csv")
final_labels.to_csv(output_path, index=False)

print("-" * 30)
print(f"SUCCESS: {len(final_labels)} High-Confidence fire labels created.")
print(f"File saved as: {output_path}")