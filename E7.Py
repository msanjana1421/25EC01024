import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("E7.csv")

VGS_values = data["V_GS (V)"].unique()

plt.figure(figsize=(8, 6))

for VGS in VGS_values:
    subset = data[data["V_GS (V)"] == VGS]

    plt.plot(
        subset["V_DS (V)"],
        subset["I_D (mA)"],
        marker="o",
        label=f"VGS = {VGS} V"
    )

plt.xlabel("VDS (V)")
plt.ylabel("ID (mA)")
plt.title("MOSFET Output Characteristics")
plt.legend()
plt.grid(True)

plt.savefig(
    "E7_Output_Characteristics.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()