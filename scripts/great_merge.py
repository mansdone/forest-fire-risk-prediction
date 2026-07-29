import pandas as pd
import os

# 1. Define the directory path
base_path = r"C:\Users\jawwa\OneDrive\Desktop\final datasets\final datasets\Dataset"

# 2. List the exact filenames from your folder
files = [
    "humidity_clean.csv",
    "precipitation_merged_normalized.csv",
    "soil_moisture_merged_normalized.csv",
    "wind_direction_merged_normalized.csv",
    "wind_speed_merged_normalized.csv"
]

print("Initiating the Great Merge... 🚀")

# 3. Load the first file as our base dataframe
master_path = os.path.join(base_path, files[0])
master_df = pd.read_csv(master_path)
print(f"Base loaded: {files[0]} ({master_df.shape[0]} rows)")

# 4. Loop through the rest and merge them
# We merge on LAT, LON, YEAR, and DOY to ensure perfect spatial-temporal alignment
for file in files[1:]:
    file_path = os.path.join(base_path, file)
    temp_df = pd.read_csv(file_path)
    
    # Performing an inner merge to keep only rows that exist in all files
    master_df = pd.merge(master_df, temp_df, on=['LAT', 'LON', 'YEAR', 'DOY'])
    print(f"Merged: {file} | Current columns: {len(master_df.columns)}")

# 5. Final check for duplicates or missing values
master_df = master_df.drop_duplicates()

# 6. Save the final masterpiece
output_name = "Final_Master_Weather_2021_2026.csv"
master_df.to_csv(os.path.join(base_path, output_name), index=False)

print("-" * 30)
print(f"SUCCESS! Master file saved as: {output_name}")
print(f"Final Row Count: {master_df.shape[0]}")
print(f"Final Column List: {master_df.columns.tolist()}")