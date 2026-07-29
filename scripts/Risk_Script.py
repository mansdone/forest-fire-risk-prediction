import pandas as pd
import numpy as np
import os

# 1. Define the address and filenames
base_path = r"C:\Users\jawwa\OneDrive\Desktop\final datasets\final datasets\Dataset"
input_file = os.path.join(base_path, "Final_Master_Weather_2021_2026.csv")
output_file = os.path.join(base_path, "Intelligent_Weather_Risk.csv")

# 2. Load the merged data
df = pd.read_csv(input_file)

print("Processing 99k rows with Fire Science Logic... 🧠")

# --- 1. RELATIVE HUMIDITY (The Sigmoid Curve) ---
# Fire risk is near-zero at 60% (0.6) and spikes exponentially below 30% (0.3).
# This highlights 'Flash Over' conditions.
df['risk_humidity'] = 1 / (1 + np.exp(12 * (df['RH2M'] - 0.35)))

# --- 2. WIND SPEED (The Power Law) ---
# Wind doesn't just push fire; it creates a 'Blowtorch' effect. 
# We use a quadratic scaling (v^2) based on a critical threshold of 15 m/s.
df['risk_wind'] = np.clip((df['WS2M']**2) / (15**2), 0, 1)

# --- 3. SOIL MOISTURE (The Hinge Point) ---
# Plants hit a 'Permanent Wilting Point' around 0.3-0.4 on the NASA scale.
# We make the risk zero if moisture is high (>0.5) and climb steeply as it drops.
df['risk_soil'] = np.where(df['GWETTOP'] < 0.5, (1 - (df['GWETTOP'] / 0.5))**2, 0)

# --- 4. PRECIPITATION (The Global Reset) ---
# If it rained > 2.5mm, the fuel is too wet to ignite, regardless of wind.
# We create a multiplier that kills the risk score on rainy days.
df['precip_modifier'] = np.where(df['PRECTOTCORR'] > 2.5, 0.05, 1.0)

# --- 5. COMPOSITE WEATHER RISK ---
# We combine the factors and apply the rain extinguisher.
df['weather_risk_total'] = ((df['risk_humidity'] + df['risk_wind'] + df['risk_soil']) / 3) * df['precip_modifier']

# 3. Clean up and Save
# We keep the identifiers (LAT/LON/Date) and the new risk scores
output_cols = ['LAT', 'LON', 'YEAR', 'DOY', 'risk_humidity', 'risk_wind', 'risk_soil', 'weather_risk_total']
df[output_cols].to_csv(output_file, index=False)

print("-" * 30)
print(f"SUCCESS! Intelligent Risk file saved at: {output_file}")
print(f"Max Risk Found: {df['weather_risk_total'].max():.2f}")