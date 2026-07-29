import os
import pandas as pd
from sklearn.preprocessing import MinMaxScaler

# ===== PATH =====
folder_path = r"C:\Users\jawwa\OneDrive\Desktop\final datasets\final datasets\soil_moisture-new"
output_file = os.path.join(folder_path, "soil_moisture_merged_normalized.csv")

# =================

all_data = []

print("🔄 Reading all soil moisture files...")

for file in os.listdir(folder_path):
    if file.endswith(".csv"):

        file_path = os.path.join(folder_path, file)
        print("📂 Processing:", file)

        # ===== FIND HEADER END =====
        with open(file_path, 'r') as f:
            lines = f.readlines()

        start_idx = None
        for i, line in enumerate(lines):
            if "-END HEADER-" in line:
                start_idx = i + 1
                break

        if start_idx is None:
            print("❌ Header not found in:", file)
            continue

        # ===== READ DATA =====
        df = pd.read_csv(file_path, skiprows=start_idx)

        print("Rows loaded:", len(df))

        # ===== CLEAN =====
        df = df.replace(-999, pd.NA)
        df = df.dropna()

        # Ensure column exists
        if "GWETTOP" not in df.columns:
            print("❌ Missing column in:", file)
            continue

        all_data.append(df)

# ===== CHECK =====
if len(all_data) == 0:
    print("❌ No valid data found!")
    exit()

# ===== MERGE =====
final_df = pd.concat(all_data, ignore_index=True)

print("📊 Total merged rows:", len(final_df))

# ===== NORMALIZE =====
scaler = MinMaxScaler()
final_df["GWETTOP"] = scaler.fit_transform(final_df[["GWETTOP"]])

print("✅ Normalization done")

# ===== SAVE =====
final_df.to_csv(output_file, index=False)

print("--------------------------------------------------")
print("✅ DONE! Saved at:")
print(output_file)