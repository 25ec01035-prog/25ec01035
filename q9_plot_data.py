import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load the data
df = pd.read_csv("id_vgs.csv")

# Check column names
print(df.columns)

# Get V_GS and I_D
vgs = df["V_GS (V)"].to_numpy()
id_mA = df["I_D (mA)"].to_numpy()

# Calculate transconductanceS
gm = np.gradient(id_mA, vgs)   # mA/V

# Find peak gm
peak_index = np.argmax(gm)
peak_gm = gm[peak_index]
peak_vgs = vgs[peak_index]

print("Peak gm =", peak_gm, "mS")
print("V_GS at peak gm =", peak_vgs, "V")

# Two plots side by side
fig, ax = plt.subplots(1, 2, figsize=(12, 5))

# I_D vs V_GS
ax[0].plot(vgs, id_mA, "o-", label="I_D")
ax[0].set_xlabel("V_GS (V)")
ax[0].set_ylabel("I_D (mA)")
ax[0].set_title("MOSFET Transfer Characteristics")
ax[0].grid(True)
ax[0].legend()

# gm vs V_GS
ax[1].plot(vgs, gm, "o-", label="g_m")
ax[1].plot(peak_vgs, peak_gm, "ro", label="Peak g_m")

ax[1].annotate(
    f"Peak gm = {peak_gm:.2f} mS\nVGS = {peak_vgs:.2f} V",
    xy=(peak_vgs, peak_gm),
    xytext=(peak_vgs + 0.2, peak_gm),
    arrowprops=dict(arrowstyle="->")
)

ax[1].set_xlabel("V_GS (V)")
ax[1].set_ylabel("g_m (mS)")
ax[1].set_title("MOSFET Transconductance")
ax[1].grid(True)
ax[1].legend()

plt.tight_layout()

# Save at 300 dpi
plt.savefig("E9_transconductance.png", dpi=300)

plt.show()