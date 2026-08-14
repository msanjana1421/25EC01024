import numpy as np
import matplotlib.pyplot as plt

# ------------------------------------------------
# E12: MOSFET ID-VDS characteristics
# ------------------------------------------------

# Given parameters
tox = 10e-9                 # oxide thickness (m)
NA_cm = 1e16               # acceptor concentration (cm^-3)
QF_cm2 = 1e12              # fixed charge density (cm^-2)

W = 4e-6                   # width (m)
L = 0.18e-6                # length (m)

mu_n_cm2 = 400             # mobility (cm^2/Vs)
mu_n = mu_n_cm2 * 1e-4     # mobility (m^2/Vs)

epsilon0 = 8.854e-12       # F/m
epsilon_si = 11.7 * epsilon0
epsilon_ox = 3.9 * epsilon0

q = 1.602e-19              # electron charge (C)
k = 1.381e-23              # Boltzmann constant
T = 300                    # temperature (K)
Vt_thermal = k*T/q

# Convert NA from cm^-3 to m^-3
NA = NA_cm * 1e6

# Oxide capacitance per unit area
Cox = epsilon_ox / tox

# Silicon intrinsic carrier concentration
ni_cm = 1e10
ni = ni_cm * 1e6

# Fermi potential
phi_F = Vt_thermal * np.log(NA / ni)

# Aluminum gate work function
phi_M = 4.1

# Silicon work function
chi_si = 4.05
Eg = 1.12

phi_S = chi_si + Eg/2 + phi_F

# Flat-band voltage
QF = q * QF_cm2 * 1e4

Vfb = phi_M - phi_S - QF/Cox

# Threshold voltage
Vth = Vfb + 2*phi_F + np.sqrt(
    4*q*epsilon_si*NA*phi_F
) / Cox

# Process transconductance parameter
k_n = mu_n * Cox * W / L

print("Cox =", Cox, "F/m^2")
print("phi_F =", phi_F, "V")
print("Vfb =", Vfb, "V")
print("Vth =", Vth, "V")
print("k_n =", k_n, "A/V^2")


# ------------------------------------------------
# SPICE LEVEL 1
# ------------------------------------------------

VDS = np.linspace(0, 4, 401)

VGS_values = [1, 2, 3]

plt.figure(figsize=(8, 6))

for VGS in VGS_values:

    ID = np.zeros_like(VDS)

    # Cutoff / linear / saturation
    for i, vd in enumerate(VDS):

        Vov = VGS - Vth

        if Vov <= 0:
            ID[i] = 0

        elif vd < Vov:
            ID[i] = k_n * (
                Vov * vd - vd**2 / 2
            )

        else:
            ID[i] = 0.5 * k_n * Vov**2

    plt.plot(
        VDS,
        ID * 1000,
        label=f"VGS = {VGS} V"
    )

plt.xlabel("VDS (V)")
plt.ylabel("ID (mA)")
plt.title("MOSFET ID-VDS Characteristics - SPICE Level 1")
plt.legend()
plt.grid(True)

plt.savefig(
    "E12_Level1.png",
    dpi=350,
    bbox_inches="tight"
)

plt.show()


# ------------------------------------------------
# SPICE LEVEL 3
# ------------------------------------------------
#
# Level 3 includes additional non-ideal effects.
# For this assignment we use a simple channel-length
# modulation correction.
# ------------------------------------------------

lambda_L3 = 0.02

plt.figure(figsize=(8, 6))

for VGS in VGS_values:

    ID = np.zeros_like(VDS)

    Vov = VGS - Vth

    if Vov > 0:

        for i, vd in enumerate(VDS):

            if vd < Vov:
                ID[i] = k_n * (
                    Vov * vd - vd**2 / 2
                )

            else:
                ID[i] = (
                    0.5 * k_n * Vov**2
                    * (1 + lambda_L3 * (vd - Vov))
                )

    plt.plot(
        VDS,
        ID * 1000,
        label=f"VGS = {VGS} V"
    )

plt.xlabel("VDS (V)")
plt.ylabel("ID (mA)")
plt.title("MOSFET ID-VDS Characteristics - SPICE Level 3")
plt.legend()
plt.grid(True)

plt.savefig(
    "E12_Level3.png",
    dpi=350,
    bbox_inches="tight"
)

plt.show()