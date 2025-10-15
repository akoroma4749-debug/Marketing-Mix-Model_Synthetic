"""
=============================================================
Marketing Mix Model (MMM) – Synthetic Demonstration
Author: Abdul Koroma
=============================================================
Purpose:
    Generates synthetic marketing and revenue data,
    fits a log-linear MMM with adstock & saturation,
    and exports data, model summary, ROI table, and visuals.
=============================================================
"""

import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# ---------- 1) Folder setup ----------
BASE = Path(__file__).resolve().parents[1]
DATA_DIR = BASE / "data"
IMG_DIR = BASE / "images"
OUT_DIR = BASE / "outputs"

for d in [DATA_DIR, IMG_DIR, OUT_DIR]:
    d.mkdir(exist_ok=True, parents=True)

# ---------- 2) Synthetic data generation ----------
rng = np.random.default_rng(42)
months = pd.date_range("2022-01-01", periods=36, freq="MS")
channels = ["search", "social", "display", "email", "tv", "direct_mail"]
n = len(months)

def season_curve(freq, amp):
    return amp * np.sin(np.linspace(0, freq * np.pi, n))

base = {
    "search":  250 + season_curve(2, 30),
    "social":  180 + season_curve(2, 25),
    "display": 120 + season_curve(1, 15),
    "email":    60 + season_curve(3,  8),
    "tv":      300 + season_curve(1, 40),
    "direct_mail": 100 + season_curve(1, 10),
}
spend = {ch: np.maximum(1, base[ch] + rng.normal(0, 8, n)) for ch in channels}

seasonality = 0.1 * np.sin(np.linspace(0, 4*np.pi, n))
wac = 1.0 + 0.05 * np.cos(np.linspace(0, 2*np.pi, n)) + rng.normal(0,0.01,n)
econ = 1.0 + 0.03 * np.sin(np.linspace(0, 3*np.pi, n)) + rng.normal(0,0.01,n)

def adstock(x, decay):
    y, carry = np.zeros_like(x, dtype=float), 0.0
    for i, xi in enumerate(x):
        y[i] = xi + decay * carry
        carry = y[i]
    return y

def saturation(x, k=0.003):
    return 1 - np.exp(-k * x)

decays = {"search":0.3, "social":0.5, "display":0.4, "email":0.2, "tv":0.65, "direct_mail":0.35}
adstocked = {ch: adstock(spend[ch], decays[ch]) for ch in channels}
saturated = {ch: saturation(adstocked[ch]) for ch in channels}

true_betas = {"search":0.30, "social":0.22, "display":0.12, "email":0.08, "tv":0.28, "direct_mail":0.10}
intercept, b_wac, b_econ, b_season = 10.2, -0.20, 0.15, 0.10

lin = intercept \
      + sum(true_betas[ch]*saturated[ch] for ch in channels) \
      + b_wac*(wac-1) + b_econ*(econ-1) + b_season*seasonality
log_rev = lin + rng.normal(0,0.08,n)
revenue = np.exp(log_rev)*1000

df = pd.DataFrame({"month":months, "revenue":revenue,
                   "seasonality":seasonality, "wac":wac, "econ":econ})
for ch in channels:
    df[f"spend_{ch}"]=spend[ch]
    df[f"sat_{ch}"]=saturated[ch]

df.to_csv(DATA_DIR / "mmm_synthetic.csv", index=False)

# ---------- 3) Fit baseline OLS ----------
X_cols = [f"sat_{c}" for c in channels] + ["seasonality","wac","econ"]
X = np.column_stack([np.ones(n), df[X_cols]])
y = np.log(df["revenue"].values)
b, *_ = np.linalg.lstsq(X, y, rcond=None)
coefs = pd.Series(b, index=["intercept"] + X_cols)

r2 = 1 - np.sum((y - X@b)**2)/np.sum((y - y.mean())**2)
with open(OUT_DIR/"mmm_model_summary.txt","w") as f:
    f.write(f"R² = {r2:.3f}\n")
    f.write("Coefficients:\n")
    for k,v in coefs.items():
        f.write(f"{k:>15}: {v: .4f}\n")

# ---------- 4) ROI & elasticity proxies ----------
avg_rev = df["revenue"].mean()
roi = []
for ch in channels:
    b_i = coefs[f"sat_{ch}"]
    spend_mean = df[f"spend_{ch}"].mean()
    mroi = (b_i * avg_rev / max(1e-6, spend_mean))
    elast = b_i * df[f"sat_{ch}"].mean()
    roi.append([ch,b_i,spend_mean,mroi,elast])
roi_df = pd.DataFrame(roi, columns=["channel","beta_est","avg_spend","approx_marginal_roi","elasticity_proxy"])
roi_df.to_csv(OUT_DIR/"roi_table.csv", index=False)

# ---------- 5) Plots ----------
plt.figure(figsize=(7,4))
plt.bar(roi_df["channel"], roi_df["approx_marginal_roi"], color="steelblue")
plt.title("Approximate Marginal ROI by Channel")
plt.ylabel("Revenue per $ Spend")
plt.tight_layout()
plt.savefig(IMG_DIR/"roi_bar.png", dpi=180)
plt.close()

plt.figure(figsize=(8,4))
plt.plot(df["month"], sum(coefs[f"sat_{c}"]*df[f"sat_{c}"] for c in channels), color="steelblue")
plt.title("Modeled Channel Contribution Index")
plt.ylabel("Relative Contribution Index")
plt.tight_layout()
plt.savefig(IMG_DIR/"contribution_index.png", dpi=180)
plt.close()

plt.figure(figsize=(8,4))
plt.plot(df["month"], df["spend_tv"], label="TV Spend", color="gray", linestyle="--")
plt.plot(df["month"], df["sat_tv"], label="TV Saturated (Adstocked)", color="steelblue")
plt.legend()
plt.title("TV Channel – Raw vs Saturated Adstock Spend")
plt.tight_layout()
plt.savefig(IMG_DIR/"adstock_demo.png", dpi=180)
plt.close()

print("✅ Synthetic MMM run complete.")
print(f"Saved outputs in {BASE}")
