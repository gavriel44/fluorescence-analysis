"""Draw the Jablonski diagram used as Fig. 1 of the paper.

Outputs jablonski.pdf (for LaTeX) and jablonski.png (for preview) next to this script.
Run: python3 make_jablonski.py
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).resolve().parent

plt.rcParams.update({
    "font.family": "serif",
    "mathtext.fontset": "cm",
    "font.size": 9,
})

# Colours chosen to stay distinguishable in greyscale (different line styles too).
C_ABS = "#1f4fd1"     # absorption (blue excitation)
C_FL = "#1a9e3a"      # fluorescence (green)
C_PH = "#c0392b"      # phosphorescence (red)
C_NR = "#444444"      # nonradiative

# Level energies (arbitrary units) and horizontal extents.
S0, S1, T1 = 0.0, 6.0, 4.3
VIB = 0.35            # vibrational spacing
N_VIB = 4
S_X = (0.0, 4.2)      # singlet column
T_X = (5.2, 7.4)      # triplet column


def level_stack(ax, e0, x, label, name_side="left"):
    """Draw an electronic level (thick) with its vibrational levels (thin)."""
    ax.plot(x, [e0, e0], color="k", lw=1.8, solid_capstyle="butt")
    for k in range(1, N_VIB):
        ax.plot(x, [e0 + k * VIB] * 2, color="k", lw=0.6)
    if name_side == "left":
        ax.text(x[0] - 0.15, e0, label, ha="right", va="center", fontsize=11)
    else:
        ax.text(x[1] + 0.15, e0, label, ha="left", va="center", fontsize=11)


def straight(ax, x, y0, y1, color, label=None, label_dx=0.12, ls="-"):
    ax.annotate("", xy=(x, y1), xytext=(x, y0),
                arrowprops=dict(arrowstyle="-|>", color=color, lw=1.6,
                                linestyle=ls, shrinkA=0, shrinkB=0,
                                mutation_scale=10))
    if label:
        ax.text(x + label_dx, (y0 + y1) / 2, label, color=color,
                rotation=90, ha="left", va="center", fontsize=8)


def wavy(ax, p0, p1, color=C_NR, amp=0.07, waves=None, lw=1.0):
    """Wavy line from p0 to p1 with an arrowhead at p1 (nonradiative step)."""
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float)
    d = p1 - p0
    length = np.hypot(*d)
    head = 0.18
    body_end = p0 + d * (1 - head / length)
    if waves is None:
        waves = max(1.5, length / 0.35)
    t = np.linspace(0, 1, 300)
    base = p0[None, :] + (body_end - p0)[None, :] * t[:, None]
    normal = np.array([-d[1], d[0]]) / length
    pts = base + normal[None, :] * (amp * np.sin(2 * np.pi * waves * t))[:, None]
    ax.plot(pts[:, 0], pts[:, 1], color=color, lw=lw)
    ax.annotate("", xy=p1, xytext=body_end,
                arrowprops=dict(arrowstyle="-|>", color=color, lw=lw,
                                shrinkA=0, shrinkB=0, mutation_scale=8))


fig, ax = plt.subplots(figsize=(3.4, 3.3))

level_stack(ax, S0, S_X, r"$S_0$")
level_stack(ax, S1, S_X, r"$S_1$")
level_stack(ax, T1, T_X, r"$T_1$", name_side="right")

top_S1 = S1 + (N_VIB - 1) * VIB
top_S0 = S0 + (N_VIB - 1) * VIB

# Absorption: S0(v=0) -> upper vibrational level of S1.
straight(ax, 0.45, S0, top_S1, C_ABS, "absorption (455 nm)")

# Vibrational relaxation in S1.
wavy(ax, (1.05, top_S1), (1.05, S1), amp=0.05, waves=3)
ax.text(1.2, top_S1 + 0.25, "vibrational\nrelaxation", ha="left", va="bottom",
        fontsize=7, color=C_NR)

# Fluorescence: S1(v=0) -> vibrational level of S0 (shorter arrow = Stokes shift).
straight(ax, 1.85, S1, S0 + 2 * VIB, C_FL, "fluorescence")
# Vibrational relaxation in S0 after emission.
wavy(ax, (2.35, S0 + 2 * VIB), (2.35, S0), amp=0.05, waves=2)

# Internal conversion S1 -> S0 (nonradiative).
wavy(ax, (3.3, S1), (3.3, top_S0), amp=0.07)
ax.text(3.45, (S1 + top_S0) / 2, "internal\nconversion", ha="left", va="center",
        fontsize=7, color=C_NR, rotation=90)

# Intersystem crossing S1 -> T1.
wavy(ax, (4.0, S1), (5.5, T1 + VIB), amp=0.06, waves=3.5)
ax.text(4.95, S1 + 0.05, "intersystem\ncrossing", ha="left", va="bottom",
        fontsize=7, color=C_NR)

# Vibrational relaxation in T1 after crossing.
wavy(ax, (5.75, T1 + VIB), (5.75, T1), amp=0.04, waves=1.5)

# Phosphorescence T1 -> S0 (spin-forbidden, slow; dashed).
straight(ax, 6.5, T1, S0 + VIB, C_PH, "phosphorescence", ls="--")
# Extend S0 under T1 column so the phosphorescence arrow has a target.
ax.plot([S_X[1], T_X[1]], [S0, S0], color="k", lw=1.8)
for k in range(1, N_VIB):
    ax.plot([S_X[1], T_X[1]], [S0 + k * VIB] * 2, color="k", lw=0.6)

ax.set_xlim(-0.8, 8.3)
ax.set_ylim(-0.4, top_S1 + 0.9)
ax.set_ylabel("Energy (schematic)")
ax.set_xticks([])
ax.set_yticks([])
for side in ("top", "right", "bottom"):
    ax.spines[side].set_visible(False)
ax.spines["left"].set_position(("data", -0.75))
ax.annotate("", xy=(-0.75, top_S1 + 0.85), xytext=(-0.75, top_S1 + 0.3),
            arrowprops=dict(arrowstyle="-|>", color="k", lw=0.8, mutation_scale=8))

fig.tight_layout()
fig.savefig(OUT / "jablonski.pdf")
fig.savefig(OUT / "jablonski.png", dpi=300)
print("saved", OUT / "jablonski.pdf")
