"""Figures and numbers for the spatial-imaging part of the paper.

Reads the committed analysis runs (one per dye) and writes, next to this script:
  spatial_profiles.pdf/.png    beam profiles with fits (double column)
  spatial_alpha_vs_c.pdf/.png  fitted alpha versus concentration (single column)
and prints the numbers quoted in spatial_imaging_results_conclusions.md.
Run: python3 make_spatial_imaging.py
"""
import csv
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).resolve().parent
ROOT = OUT.parent
LN10 = np.log(10)

DYES = [
    # name, run folder, prefix, colour, literature eps at 455 nm (M^-1 cm^-1, decadic)
    ("Fluorescein", "fluorescein/runs/run_20261129_115003_881808_UTC", "FL", "#1b8a6b", 1.48e4),
    ("Rhodamine 6G", "rhodamine_6g/runs/run_20261129_120732_462542_UTC", "R6G", "#c2571a", 4.1e3),
    ("Rhodamine B", "rhodamine_b/runs/run_20261129_122407_011597_UTC", "RB", "#6a4fa3", 0.9e3),
]
EPS_TRANSMISSION = 1.49e4  # fluorescein, on-axis transmission (this work)

plt.rcParams.update({
    "font.family": "serif",
    "mathtext.fontset": "cm",
    "font.size": 9,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "grid.color": "#e6e6e6",
    "grid.linewidth": 0.6,
})


def read_csv(path):
    with open(path) as f:
        return list(csv.DictReader(f))


def load(run, prefix):
    rows = read_csv(ROOT / run / "summary.csv")
    out = []
    for r in rows:
        name = r["file"].split(".")[0]
        prof = read_csv(ROOT / run / f"{name}_profile.csv")
        x = np.array([float(p["x_cm"]) for p in prof])
        s = np.array([float(p["signal"]) for p in prof])
        used = np.array([float(p["used_in_fit"]) > 0 for p in prof])
        fit = np.array([float(p["fit"]) for p in prof])
        out.append(dict(
            name=name, c_uM=float(r["concentration_mM"]) * 1e3,
            alpha=float(r["mu_cm_inverse"]), se=float(r["mu_regression_se"]),
            A=float(r["A"]), B=float(r["B"]), r2=float(r["r_squared"]),
            resolved="poorly constrained" not in r["notes"],
            x=x, s=s, used=used, fit=fit,
        ))
    return out


data = {d[0]: load(d[1], d[2]) for d in DYES}

# ---------------------------------------------------------------- numbers
print("Per-photo fits (alpha in cm^-1):")
for name, *_ , eps in DYES:
    for p in data[name]:
        xs, ss = p["x"][p["used"]], p["s"][p["used"]]
        drop = 1 - ss[-3:].mean() / ss[:3].mean()
        pred = LN10 * eps * p["c_uM"] * 1e-6
        exp_drop = 1 - np.exp(-pred * (xs[-1] - xs[0]))
        tag = "ok " if p["resolved"] else "deg"
        print(f"  {p['name']:6s} {p['c_uM']:6.1f} uM {tag} alpha={p['alpha']:.4f}±{p['se']:.4f} "
              f"R2={p['r2']:.4f} fit {xs[0]:.2f}-{xs[-1]:.2f} cm  drop={100*drop:5.1f}%  "
              f"lit alpha={pred:.3f}  lit drop={100*exp_drop:5.1f}%  ratio={p['alpha']/pred:.2f}")

print("\nWeighted slope d(alpha)/dc through 0 (resolved points):")
slopes = {}
for name, *_ , eps in DYES:
    pts = [p for p in data[name] if p["resolved"]]
    c = np.array([p["c_uM"] * 1e-6 for p in pts])
    a = np.array([p["alpha"] for p in pts])
    w = 1 / np.array([p["se"] for p in pts]) ** 2
    k = np.sum(w * c * a) / np.sum(w * c * c)
    k_se = 1 / np.sqrt(np.sum(w * c * c))
    chi2 = np.sum(w * (a - k * c) ** 2) / (len(c) - 1)
    slopes[name] = k
    print(f"  {name:13s} n={len(c)} slope={k:.0f} ± {k_se:.0f} M^-1cm^-1 (chi2/dof={chi2:.0f})  "
          f"-> eps_img={k/LN10:.0f}  lit ln10*eps={LN10*eps:.0f}  ratio={k/(LN10*eps):.2f}")
print(f"  transmission ln10*eps_eff = {LN10*EPS_TRANSMISSION:.0f}; "
      f"imaging/transmission = {slopes['Fluorescein']/(LN10*EPS_TRANSMISSION):.2f}")
a100 = {n: data[n][0]["alpha"] for n in data}
print(f"\nalpha(100 uM) ratios: FL/R6G={a100['Fluorescein']/a100['Rhodamine 6G']:.1f}, "
      f"FL/RB={a100['Fluorescein']/a100['Rhodamine B']:.1f}; literature FL/R6G={1.48e4/4.1e3:.1f}, "
      f"FL/RB={1.48e4/0.9e3:.1f}")

# ---------------------------------------------------------------- figure: profiles
fig, axes = plt.subplots(1, 3, figsize=(7.0, 2.6), sharey=True, constrained_layout=True)
for ax, (name, _, _, col, _) in zip(axes, DYES):
    pts = [p for p in data[name] if p["resolved"]]
    shades = [1.0, 0.62, 0.35][: len(pts)]
    for p, sh in zip(pts, shades):
        norm = p["fit"][p["used"]][0]
        rgb = np.array(plt.matplotlib.colors.to_rgb(col))
        c_ = 1 - sh * (1 - rgb)
        ax.plot(p["x"][p["used"]], p["s"][p["used"]] / norm, "o", ms=2.2, color=c_, mec="none")
        ax.plot(p["x"][p["used"]], p["fit"][p["used"]] / norm, "-", lw=1.4, color=c_,
                label=rf"{p['c_uM']:g} $\mu$M, $\alpha$={p['alpha']:.2f} cm$^{{-1}}$")
    # one unresolved example: 10 uM
    q = next(p for p in data[name] if abs(p["c_uM"] - 10) < 1e-6)
    norm = q["fit"][q["used"]][0]
    ax.plot(q["x"][q["used"]], q["s"][q["used"]] / norm, "o", ms=2.2, color="#8a8a8a", mec="none")
    ax.plot(q["x"][q["used"]], q["fit"][q["used"]] / norm, "--", lw=1.2, color="#5a5a5a",
            label=r"10 $\mu$M, unresolved")
    ax.set_title(name, fontsize=9)
    ax.set_xlabel("Distance along beam $x$ [cm]")
    ax.set_xlim(0.6, 7.1)
    ax.legend(fontsize=6.5, frameon=False, loc="lower left", handlelength=1.6)
axes[0].set_ylabel("Normalised brightness")
axes[0].set_ylim(0, 1.12)
for ext in ("pdf", "png"):
    fig.savefig(OUT / f"spatial_profiles.{ext}", dpi=200)
plt.close(fig)

# ---------------------------------------------------------------- figure: alpha vs c
fig, ax = plt.subplots(figsize=(3.4, 2.9), constrained_layout=True)
cc = np.logspace(np.log10(15), np.log10(130), 50)
markers = {"Fluorescein": "o", "Rhodamine 6G": "s", "Rhodamine B": "D"}
for name, _, _, col, eps in DYES:
    pts = [p for p in data[name] if p["resolved"]]
    ax.errorbar([p["c_uM"] for p in pts], [p["alpha"] for p in pts],
                yerr=[p["se"] for p in pts], fmt=markers[name], ms=4.5, color=col,
                mec="white", mew=0.6, capsize=2, lw=1, label=name, zorder=3)
    ax.plot(cc, LN10 * eps * cc * 1e-6, ":", color=col, lw=1.3)
ax.set_xscale("log")
ax.set_yscale("log")
ax.set_xlim(15, 130)
ax.set_ylim(0.015, 6)
ax.set_xlabel(r"Concentration $c$ [$\mu$M]")
ax.set_ylabel(r"Fitted $\alpha$ [cm$^{-1}$]")
ax.set_xticks([20, 50, 100])
ax.set_xticklabels(["20", "50", "100"])
ax.xaxis.set_minor_formatter(plt.NullFormatter())
h, l = ax.get_legend_handles_labels()
h.append(plt.Line2D([], [], ls=":", color="k", lw=1.3))
l.append(r"$\ln(10)\,\varepsilon_{\rm lit}\,c$")
ax.legend(h, l, fontsize=6.5, frameon=False, loc="lower right")
for ext in ("pdf", "png"):
    fig.savefig(OUT / f"spatial_alpha_vs_c.{ext}", dpi=200)
plt.close(fig)
print("\nFigures written to", OUT)
