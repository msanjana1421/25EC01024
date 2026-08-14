import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load E9 data
data = pd.read_csv("E9.csv")

# Select the VDS = 1 V sweep
subset = data[data["V_DS (V)"] == 1.0]

VGS = subset["V_GS (V)"].to_numpy()
ID = subset["I_D (mA)"].to_numpy()

# Use the approximately linear region of the ID-VGS curve
# Here we use VGS = 2.0 V to 5.0 V
linear_region = VGS >= 2.0

VGS_linear = VGS[linear_region]
ID_linear = ID[linear_region]

# Linear fit: ID = m*VGS + c
m, c = np.polyfit(VGS_linear, ID_linear, 1)

# Threshold voltage occurs where ID = 0
VT = -c / m

print(f"Slope = {m:.4f} mA/V")
print(f"Intercept = {c:.4f} mA")
print(f"Threshold voltage VT = {VT:.3f} V")

# Plot the data
plt.figure(figsize=(8, 6))

plt.plot(
    VGS,
    ID,
    "o",
    label="Measured data"
)

# Plot fitted straight line
ID_fit = m * VGS_linear + c

plt.plot(
    VGS_linear,
    ID_fit,
    "-",
    label="Linear extrapolation"
)

# Mark threshold voltage
plt.axvline(
    VT,
    linestyle="--",
    label=f"VT = {VT:.3f} V"
)

plt.xlabel("VGS (V)")
plt.ylabel("ID (mA)")
plt.title("Threshold Voltage Extraction")
plt.legend()
plt.grid(True)

plt.savefig(
    "E10_Threshold_Extraction.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()