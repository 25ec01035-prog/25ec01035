import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("id-vds .csv")

plt.figure(figsize=(8, 6))

for vgs, group in df.groupby("V_GS (V)"):
    plt.plot(
        group["V_DS (V)"],
        group["I_D (mA)"],
        marker="o",
        label=f"V_GS = {vgs} V"
    )

plt.xlabel("V_DS (V)")
plt.ylabel("I_D (mA)")
plt.title("MOSFET Output Characteristics")
plt.legend()
plt.grid(True)

plt.savefig("E7_output_characteristics.png", dpi=300, bbox_inches="tight")

plt.show()