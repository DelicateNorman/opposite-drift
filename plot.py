from stress import fast, response
import numpy as np
import matplotlib as mpl

mpl.use("Agg")
import matplotlib.pyplot as plt

t = np.linspace(-120, 120, 24001)
f, d, s, left = fast(t)
u = (f / 2 + d) / np.sqrt(s - f * f)
z = response(f, u, 0.01)
x = t[::2]
c = f[::2]
a, b, o = "#046c60", "#142f4b", "#bf542e"
fig, axs = plt.subplots(1, 2, figsize=(10, 3.8), layout="constrained")
for ax in axs:
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["bottom", "left"]].set_color("#aac2c3")
    ax.tick_params(colors=b)
    ax.grid(axis="y", color="#dde7e6")
    ax.set_xlim(-22, 22)
    ax.set_xlabel("Time from midpoint", color=b)
ax = axs[0]
ax.set_title("Critical matching pulse", loc="left", weight="bold", color=b)
ax.plot(t, u, color=a, label="Emitter")
ax.plot(t, u[::-1], color=o, linestyle="--", label="Receiver")
ax.fill_between(t, 0, f * f, color=b, alpha=0.17, label="Photon density")
ax.set_ylim(0, 0.42)
ax.legend(loc="upper left", ncols=2, frameon=False, fontsize=9)
ax = axs[1]
ax.set_title("Opposite drift: first variation", loc="left", weight="bold", color=b)
ax.plot(x, x * c, linestyle="--", color=o, label="Time term")
ax.plot(x, x * c - (z - z[::-1]) / 2, color=a, lw=2, label="Including cavity response")
ax.set_ylim(-1.5, 2.03)
ax.legend(frameon=False, fontsize=9, loc="upper left")
fig.savefig("pulse.png", dpi=180)
