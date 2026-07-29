import pandas as pd

# ===== FILE PATHS =====
sv_path = r"C:\Users\jawwa\OneDrive\Desktop\final datasets\final datasets\hotspots-new\fire_archive_SV-C2_711829.csv"
j1_path = r"C:\Users\jawwa\OneDrive\Desktop\final datasets\final datasets\hotspots-new\fire_archive_J1V-C2_711827.csv"

output_path = r"C:\Users\jawwa\OneDrive\Desktop\final datasets\final datasets\hotspots-new\fire_full_clean.csv"

# =====================

print("🔄 Loading files...")

sv = pd.read_csv(sv_path)
j1 = pd.read_csv(j1_path)

print("✅ Files loaded")
print("SV rows:", len(sv))
print("J1 rows:", len(j1))

# ===== STEP 1: COMBINE =====
df = pd.concat([sv, j1], ignore_index=True)
print("📊 Combined rows:", len(df))

# ===== STEP 2: KEEP REAL FIRES =====
# type = 0 → vegetation fires
df = df[df["type"] == 0]

# keep BOTH high + nominal confidence
df = df[df["confidence"].isin(["h", "n"])]

print("🔥 After filtering:", len(df))

# ===== STEP 3: CLEAN DATE =====
df["acq_date"] = pd.to_datetime(df["acq_date"], errors="coerce")

# ===== STEP 4: REMOVE DUPLICATES (SAFE) =====
df = df.drop_duplicates(
    subset=["latitude", "longitude", "acq_date", "acq_time"]
)

print("🧹 After removing duplicates:", len(df))

# ===== STEP 5: SAVE FULL DATA =====
df.to_csv(output_path, index=False)

print("--------------------------------------------------")
print("✅ DONE! Full dataset saved at:")
print(output_path)