import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.ensemble import IsolationForest
import os

# -----------------------------
# 1. Generate Dummy Trade Data
# -----------------------------
np.random.seed(42)
n_normal, n_fraud = 200, 20

# Normal trades
normal_volume = np.random.normal(1000, 200, n_normal)
normal_price = np.random.normal(500, 50, n_normal)

# Fraudulent trades (outliers)
fraud_volume = np.random.normal(5000, 500, n_fraud)
fraud_price = np.random.normal(50, 10, n_fraud)

# Combine into dataset
volumes = np.concatenate([normal_volume, fraud_volume])
prices = np.concatenate([normal_price, fraud_price])
labels = np.concatenate([np.zeros(n_normal), np.ones(n_fraud)])  # 0 = normal, 1 = fraud

df = pd.DataFrame({"trade_volume": volumes, "trade_price": prices, "true_label": labels})

# -----------------------------
# 2. Train Isolation Forest Model
# -----------------------------
model = IsolationForest(contamination=0.1, random_state=42)
df["predicted"] = model.fit_predict(df[["trade_volume", "trade_price"]])

# Convert predictions: -1 = fraud, 1 = normal
df["predicted"] = df["predicted"].map({1: 0, -1: 1})

# -----------------------------
# 3. Assign Risk Score (confidence proxy)
# -----------------------------
scores = model.decision_function(df[["trade_volume", "trade_price"]])
df["fraud_risk_score"] = (1 - scores) * 50  # scale to a 0-100 risk score

# -----------------------------
# 4. Save Fraud Report
# -----------------------------
fraud_cases = df[df["predicted"] == 1]
fraud_cases.to_csv("fraudulent_trades.csv", index=False)
print(f"Fraud report saved: {os.path.abspath('fraudulent_trades.csv')}")

# -----------------------------
# 5. Plot & Save Image
# -----------------------------
plt.figure(figsize=(8,6))
plt.scatter(df["trade_volume"], df["trade_price"], c=df["predicted"], cmap="coolwarm", marker="o")
plt.xlabel("Trade Volume")
plt.ylabel("Trade Price")
plt.title("FinGuard Fraud Detection")
plt.savefig("fraud_plot.png", dpi=300)
plt.close()
print(f"Fraud detection plot saved: {os.path.abspath('fraud_plot.png')}")
