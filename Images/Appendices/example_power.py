"""Calculates the power of a turbine at different flow rates and makes a figure.

Example numbers, not measurements. Copy this file when you start a new one.
"""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

THESIS = Path.home() / "GitHub/master-thesis-private"

# %% Input
RHO = 1000  # Density of water [kg/m³]
G = 9.81    # Gravitational acceleration [m/s²]
HEAD = 300  # Head [m]

df = pd.DataFrame({
    "flow": [4, 6, 8, 10],                    # [m³/s]
    "efficiency": [0.82, 0.88, 0.92, 0.90],   # [-]
})

# To read a file instead:
# df = pd.read_csv(THESIS / "Data/raw/measurements.csv")


# %% Calculation
def power(flow, head, efficiency):
    """Return the power in MW. Flow in m³/s, head in m."""
    return RHO * G * flow * head * efficiency / 1e6


df["power"] = power(df["flow"], HEAD, df["efficiency"])
print(df.round(2))

# %% Figure
plt.rcParams.update({"font.size": 10, "font.family": "serif"})

fig, ax = plt.subplots(figsize=(5.9, 3.4), layout="constrained")
ax.plot(df["flow"], df["power"], marker="o")
ax.set_xlabel("Flow rate [m³/s]")
ax.set_ylabel("Power [MW]")
ax.grid(alpha=0.3)

# %% Save
# Overleaf: \includegraphics[width=\textwidth]{example_power_curve.pdf}
file = THESIS / "Images/4_Results/example_power_curve.pdf"
fig.savefig(file)
print("Saved", file)
plt.show()
