import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("id_vgs.csv")

vds_max = df["V_DS (V)"].max()
sat = df[df["V_DS (V)"] == vds_max].copy()

vgs = sat["V_GS (V)"].to_numpy()
id_mA = sat["I_D (mA)"].to_numpy()

sqrt_id = np.sqrt(id_mA)

mask = (vgs >= 2.0) & (vgs <= 5.0)

x = vgs[mask]
y = sqrt_id[mask]

m, c = np.polyfit(x, y, 1)

vth = -c / m

print("Highest V_DS =", vds_max, "V")
print("Slope =", m)
print("Intercept =", c)
print("Threshold voltage V_T =", vth, "V")

x_fit = np.linspace(vth, 5.0, 100)
y_fit = m * x_fit + c

plt.figure(figsize=(8, 5))

plt.plot(vgs, sqrt_id, "o-", label="√I_D data")
plt.plot(x_fit, y_fit, "-", label="Linear fit")

plt.plot(vth, 0, "ro", label=f"V_T = {vth:.2f} V")

plt.axhline(0, linewidth=1)
plt.axvline(vth, linestyle="--", linewidth=1)

plt.xlabel("V_GS (V)")
plt.ylabel("√I_D (√mA)")
plt.title("MOSFET Threshold Voltage Extraction")
plt.grid(True)
plt.legend()

plt.tight_layout()

plt.savefig("E10_threshold.png", dpi=300)

plt.show()