import pandas as pd
import matplotlib.pyplot as plt

# Load E11 data
data = pd.read_csv("E11.csv")

# Get all temperatures
temperatures = data["T (C)"].unique()

# Create the figure
plt.figure(figsize=(8, 6))

# Plot I-V curve for each temperature
for T in temperatures:
    subset = data[data["T (C)"] == T]

    plt.plot(
        subset["V (V)"],
        subset["I (mA)"],
        marker="o",
        markersize=3,
        label=f"T = {T} °C"
    )

# Labels and formatting
plt.xlabel("Voltage V (V)")
plt.ylabel("Current I (mA)")
plt.title("Diode I-V Characteristics at Different Temperatures")

plt.legend()
plt.grid(True)

# Save as PNG at 350 dpi
plt.savefig(
    "E11_Diode_Characteristics.png",
    dpi=350,
    bbox_inches="tight"
)

plt.show()