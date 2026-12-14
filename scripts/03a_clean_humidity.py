from paths import RAW_DIR, INTERIM_DIR, PROCESSED_DIR
import os
import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler

# ===== CONFIG =====
folder_path = RAW_DIR / "relative_humidity"
output_file = INTERIM_DIR / "humidity_clean.csv"
# ==================

all_data = []

for file in os.listdir(folder_path):
    if file.endswith(".csv"):
        file_path = os.path.join(folder_path, file)

        # Step 1: Read raw file
        with open(file_path, 'r') as f:
            lines = f.readlines()

        # Step 2: Find actual data start
        start_idx = None
        for i, line in enumerate(lines):
            if "-END HEADER-" in line:
                start_idx = i + 1
                break

        if start_idx is None:
            print(f"❌ Skipping {file} (no header)")
            continue

        # Step 3: Read clean portion
        df = pd.read_csv(file_path, skiprows=start_idx)

        # Step 4: Replace missing values
        df.replace(-999, np.nan, inplace=True)

        # Step 5: Drop missing rows
        df.dropna(inplace=True)

        all_data.append(df)

# Step 6: Combine all files
final_df = pd.concat(all_data, ignore_index=True)

# Step 7: Normalize ONLY feature column (not LAT/LON/YEAR/DOY)
exclude_cols = ["LAT", "LON", "YEAR", "DOY"]
feature_cols = [col for col in final_df.columns if col not in exclude_cols]

scaler = MinMaxScaler()
final_df[feature_cols] = scaler.fit_transform(final_df[feature_cols])

# Step 8: Save
final_df.to_csv(output_file, index=False)

print("✅ Done! Saved:", output_file)