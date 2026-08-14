import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load E7 data
data = pd.read_csv("E7.csv")

# Get all VGS values
VGS_values = data["V_GS (V)"].unique()

# Create second figure for output conductance
plt.figure(figsize=(8, 6))

for VGS in VGS_values:

    # Select data for this VGS
    subset = data[data["V_GS (V)"] == VGS]

    VDS = subset["V_DS (V)"].to_numpy()
    ID = subset["I_D (mA)"].to_numpy()

    # Calculate output conductance gd = dID/dVDS
    gd = np.gradient(ID, VDS)

    # Plot gd
    plt.plot(
        VDS,
        gd,
        marker="o",
        label=f"VGS = {VGS} V"
    )

# Labels
plt.xlabel("VDS (V)")
plt.ylabel("gd (mS)")
plt.title("MOSFET Output Conductance")
plt.legend()
plt.grid(True)

# Save graph
plt.savefig(
    "E8_Output_Conductance.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()