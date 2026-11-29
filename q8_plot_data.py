import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("id-vds.csv")
plt.figure(figsize=(8, 6))

for v_gs, group in df.groupby("V_GS (V)"):

    vds = group["V_DS (V)"].to_numpy()
    id_ma = group["I_D (mA)"].to_numpy()

    ga = np.gradient(id_ma, vds)

    plt.plot(vds, ga, marker='o', label=f"V_GS = {v_gs:.1f} V")

plt.xlabel("V_DS (V)")
plt.ylabel("g_a (mA/V)")
plt.title("MOSFET Output Conductance")
plt.grid(True)
plt.legend()
plt.tight_layout()

plt.savefig("E8_output_conductance.png", dpi=300)

plt.show()