import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load E9 data
data = pd.read_csv("E9.csv")

# Get different VDS values
VDS_values = data["V_DS (V)"].unique()

# Create two plots side by side
fig, ax = plt.subplots(1, 2, figsize=(12, 5))

peak_gm = -np.inf
peak_vgs = None
peak_vds = None

for VDS in VDS_values:

    subset = data[data["V_DS (V)"] == VDS]

    VGS = subset["V_GS (V)"].to_numpy()
    ID = subset["I_D (mA)"].to_numpy()

    # Calculate transconductance
    gm = np.gradient(ID, VGS)

    # Plot ID
    ax[0].plot(
        VGS,
        ID,
        marker="o",
        label=f"VDS = {VDS} V"
    )

    # Plot gm
    ax[1].plot(
        VGS,
        gm,
        marker="o",
        label=f"VDS = {VDS} V"
    )

    # Find peak gm
    index = np.argmax(gm)

    if gm[index] > peak_gm:
        peak_gm = gm[index]
        peak_vgs = VGS[index]
        peak_vds = VDS


# Mark peak gm
ax[1].plot(
    peak_vgs,
    peak_gm,
    "ro",
    markersize=8,
    label=f"Peak gm = {peak_gm:.2f} mS"
)

ax[1].annotate(
    f"Peak gm = {peak_gm:.2f} mS\nVGS = {peak_vgs:.1f} V",
    xy=(peak_vgs, peak_gm),
    xytext=(peak_vgs - 1.5, peak_gm * 0.8),
    arrowprops=dict(arrowstyle="->")
)

# Left plot formatting
ax[0].set_xlabel("VGS (V)")
ax[0].set_ylabel("ID (mA)")
ax[0].set_title("ID - VGS Characteristics")
ax[0].legend()
ax[0].grid(True)

# Right plot formatting
ax[1].set_xlabel("VGS (V)")
ax[1].set_ylabel("gm (mS)")
ax[1].set_title("Transconductance")
ax[1].legend()
ax[1].grid(True)

plt.tight_layout()

# Save the figure
plt.savefig(
    "E9_Transconductance.png",
    dpi=300,
    bbox_inches="tight"
)

# Print peak value
print(f"Peak gm = {peak_gm:.2f} mS")
print(f"VGS at peak gm = {peak_vgs:.1f} V")
print(f"VDS at peak gm = {peak_vds:.1f} V")

plt.show()