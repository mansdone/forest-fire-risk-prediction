from paths import RAW_DIR, INTERIM_DIR, PROCESSED_DIR
import os
import pandas as pd
from sklearn.preprocessing import MinMaxScaler

folder_path = RAW_DIR / "precipitation"
output_file = INTERIM_DIR / "precipitation_merged_normalized.csv"

all_data = []

print("🔄 Reading all precipitation files...")

for file in os.listdir(folder_path):
    if file.endswith(".csv"):

        file_path = os.path.join(folder_path, file)
        print("📂 Processing:", file)

        df = pd.read_csv(file_path)

        print("Rows loaded:", len(df))

        # ===== CLEAN =====
        df = df.replace(-999, pd.NA)
        df = df.dropna()

        # ensure column exists
        if "PRECTOTCORR" not in df.columns:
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
final_df["PRECTOTCORR"] = scaler.fit_transform(final_df[["PRECTOTCORR"]])

print("✅ Normalization done")

# ===== SAVE =====
final_df.to_csv(output_file, index=False)

print("--------------------------------------------------")
print("✅ DONE! Saved at:")
print(output_file)