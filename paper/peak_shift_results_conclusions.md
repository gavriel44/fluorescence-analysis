# Emission peak shift: Results and Conclusions

For the report: the Results part replaces the spectral-shift results placeholder (after Table I, before "On-axis transmission"). The Conclusions part replaces the spectral-shift conclusions placeholder. Reference numbers follow the current draft. The figure file is `peak_shift_fixed_path.pdf` (PNG version: `peak_shift_fixed_path.png`).

---

## Results: Emission peak shift

We located the emission maximum of each dye at 10, 25, 50 and 100 µM by fitting a Gaussian to the background-corrected spectrum within ±5 nm of its maximum. The shift Δλ is measured relative to 10 µM (Table X).

To test whether reabsorption alone can produce the shift, we used Eq. (7). Its only factor that depends on both λ and c is 10^(−ε(λ)·c·d), so the spectrum at concentration c can be predicted from the measured 10 µM spectrum:

    F(λ, c) = K(c) · F(λ, c₀) · 10^(−ε(λ)·(c − c₀)·d),   c₀ = 10 µM

LaTeX: `F(\lambda,c) = K(c)\, F(\lambda,c_0)\, 10^{-\varepsilon(\lambda)\,(c-c_0)\,d}, \qquad c_0 = 10~\mu\mathrm{M}`

Here K(c) does not depend on λ and so does not move the maximum. We used the literature ε(λ) of fluorescein in basic ethanol and of the rhodamines in ethanol [11, 12]. The exit path d was not fitted. It was set to three values from the 12 mm cuvette geometry: 3 mm (the edge of a beam about 6 mm wide, nearest the collection fibre), 6 mm (beam centre) and 12 mm (full cuvette width). The predicted spectra were analysed with the same Gaussian fit as the measurements.

All three maxima moved to longer wavelengths with concentration (Table X, Fig. X). For rhodamine 6G, the d = 3 mm prediction agreed with the measurement within 0.4 nm at all three concentrations. For fluorescein, the prediction exceeded the measurement at every d; even at d = 1 mm it gave 9.3 nm against a measured 7.8 nm at 100 µM. For rhodamine B, the prediction was below the measurement at every d, reaching at most 6.1 nm against a measured 12.5 nm.

**Table X.** Emission maxima and shifts from 10 µM. Predicted shifts use the literature ε(λ) and the exit path d.

|                       | Fluorescein | Rh 6G  | Rh B   |
|-----------------------|-------------|--------|--------|
| λmax, 10 µM (nm)      | 515.58      | 555.51 | 580.27 |
| λmax, 25 µM (nm)      | 517.85      | 558.80 | 586.28 |
| λmax, 50 µM (nm)      | 520.56      | 562.05 | 588.79 |
| λmax, 100 µM (nm)     | 523.34      | 565.00 | 592.80 |
| Δλ measured (nm)      | 7.8         | 9.5    | 12.5   |
| Δλ, d = 3 mm (nm)     | 14.7        | 9.7    | 5.2    |
| Δλ, d = 6 mm (nm)     | 18.1        | 12.4   | 5.4    |
| Δλ, d = 12 mm (nm)    | 21.4        | 15.7   | 6.1    |

**Figure X** (`peak_shift_fixed_path.pdf`, full page width). Caption: Top: normalized spectra at 10 µM (grey), 100 µM measured (black) and 100 µM predicted for d = 6 mm (dashed); grey area, literature absorption. Bottom: measured peak shift (points) and predictions for d = 3, 6 and 12 mm (lines).

---

## Conclusions: Emission peak shift

All three dyes showed a red shift of the emission maximum with concentration: 7.8, 9.5 and 12.5 nm between 10 and 100 µM.

Reabsorption of the emitted light (the secondary inner-filter effect [3, 8]) predicts a shift in this direction. Because all dyes were measured in the same setup, d should be the same for all of them, yet no single d fits all three dyes.

For rhodamine 6G, whose literature spectrum matches our solvent, reabsorption explains the shift with d = 3 mm. A path from the near edge of the beam, rather than its centre, is expected, because light emitted closer to the detector loses less and dominates the signal.

For fluorescein, the literature spectrum overestimates the shift. The literature refers to the dianion in basic ethanol. Our transmission measurement showed that our solutions absorb further to the blue, consistent with neutral and monoanionic forms [14]. That reduces the overlap with the emission and therefore the shift. A quantitative test needs our own absorption spectrum between 490 and 540 nm.

For rhodamine B, reabsorption cannot explain the shift. Its 100 µM maximum lies where the dye no longer absorbs, and reabsorption only removes light, so it cannot move the maximum there. Together with the extra signal loss found in the integrated intensity, this points to an additional concentration-dependent effect, such as dimer formation [13]. These measurements do not identify the mechanism.

---

References used (numbers from the current draft): [3] Lakowicz, Principles of Fluorescence Spectroscopy; [8] Kubista et al., Analyst 119, 417 (1994); [11, 12] PhotochemCAD (Du et al. 1998; Dixon et al. 2005); [13] Selwyn and Steinfeld, J. Phys. Chem. 76, 762 (1972); [14] Sjöback et al., Spectrochim. Acta A 51, L7 (1995).
