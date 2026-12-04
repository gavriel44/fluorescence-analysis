# Spatial imaging: Results and Conclusions

For the report: the Results part replaces the spatial-imaging half of "RESULTS PLACEHOLDER (spectral shift, spatial imaging)", after the emission peak shift. The Conclusions part replaces the spatial-imaging half of "CONCLUSIONS PLACEHOLDER (spectral shift, spatial imaging)". Equation and reference numbers follow the current draft (Eq. (3): α = ln(10)εc; Eq. (12): image brightness; Eq. (13): comparison with transmission). Figures are made by `make_spatial_imaging.py`, which also prints every number used below:

- Fig. Y, `spatial_profiles.pdf` (double column)
- Fig. Z, `spatial_alpha_vs_c.pdf` (single column)

Data: `fluorescein/runs/run_20261129_115003_881808_UTC`, `rhodamine_6g/runs/run_20261129_120732_462542_UTC`, `rhodamine_b/runs/run_20261129_122407_011597_UTC`.

---

## Results: Spatial decay of fluorescence

Each photograph was converted to a brightness profile along the beam. We used the green channel. Phone images store brightness on a nonlinear scale (sRGB), in which a pixel value of 128 corresponds to only about 22% of the light at value 255. We converted the pixel values back to a scale proportional to light intensity by inverting this standard encoding. Inside a rectangle drawn around the beam, we averaged the pixels vertically. Positions were converted to centimetres using the 7.7 cm span of the container in each photograph. The rectangle covered the central 6.1 cm, leaving 0.8 cm at each end, and the profile was averaged into bins of 0.1 cm. Bins containing saturated pixels (values 254–255) were excluded. The profiles of all ten concentrations of each dye were fitted with Eq. (12), with C, α and B all free. The quoted uncertainties are the standard errors of the fit only.

We used the green channel also for rhodamine B, whose emission is mostly red. In the brightest rhodamine B photographs, the red channel stopped increasing near the entrance of the beam at pixel values of 210–217, below saturation, while the green channel kept increasing. With the red channel, none of the rhodamine B fits gave a finite α. The phone chose the exposure automatically for each photograph, and it applied HDR (high dynamic range) processing, which compresses the brightness of the brightest regions of an image.

Figure Y shows the profiles and fits. The fit gave a finite α for fluorescein and rhodamine B at 25, 50 and 100 µM, and for rhodamine 6G at 50 and 100 µM (Table Y), with R² ≥ 0.99. Saturated bins near the entrance removed the first 0.5–0.8 cm of the fluorescein profiles, so those fits start at 1.3–1.6 cm. At lower concentrations, the profile fell almost linearly with distance (Fig. Y, grey). The fit then converged to α ≈ 10⁻⁴ cm⁻¹, with C and B of opposite sign and much larger than the signal, and the standard error of α was larger than α itself. These concentrations give no value of α.

**Table Y.** Attenuation coefficients α from fits of Eq. (12) to the profiles of all ten concentrations. Uncertainties are fit standard errors. "Not resolved": the fit did not determine α. Last row: ln(10)ε_lit c at 100 µM, with the literature absorption coefficients at 455 nm [11, 12].

| c (µM) | Fluorescein α (cm⁻¹) | Rhodamine 6G α (cm⁻¹) | Rhodamine B α (cm⁻¹) |
|---|---|---|---|
| 100 | 1.007 ± 0.018 | 0.230 ± 0.006 | 0.090 ± 0.013 |
| 50 | 0.714 ± 0.023 | 0.029 ± 0.002 | 0.092 ± 0.010 |
| 25 | 0.209 ± 0.021 | not resolved | 0.046 ± 0.010 |
| 0.1–10 | not resolved | not resolved | not resolved |
| Literature, 100 µM | 3.41 | 0.94 | 0.21 |

Figure Z shows α against concentration, together with the literature prediction α = ln(10)ε_lit c of Eq. (3). We fitted a line through the origin to the resolved points of each dye, weighted by the fit errors:

- Fluorescein: dα/dc = (1.05 ± 0.02) × 10⁴ M⁻¹cm⁻¹, with a reduced χ² of 40. This is 0.31 times the value expected from the transmission measurement through Eq. (13), ln(10)ε_eff = 3.43 × 10⁴ M⁻¹cm⁻¹.
- Rhodamine B: dα/dc = (1.2 ± 0.1) × 10³ M⁻¹cm⁻¹, with a reduced χ² of 10. This is 0.60 times the literature value of 2.07 × 10³ M⁻¹cm⁻¹. At 25 and 50 µM, α agrees with the literature within 11%. At 100 µM, it is 0.43 times the literature value and equal to α at 50 µM.
- Rhodamine 6G: the two resolved values differ by a factor of 8 for a factor of 2 in concentration, so we did not fit a slope. At 100 µM, α is 0.24 times the literature value.

**Figure Y** (`spatial_profiles.pdf`, full page width). Caption: Brightness along the beam (green channel) for fluorescein, rhodamine 6G and rhodamine B. Points: measured profile; solid lines: fits of Eq. (12) where α was resolved. Grey: the 10 µM profile, whose fit does not determine α. Profiles are normalised to the fit at the first fitted bin.

**Figure Z** (`spatial_alpha_vs_c.pdf`, single column). Caption: Fitted α versus nominal concentration, with fit standard errors. Dotted lines: α = ln(10)ε_lit c [Eq. (3)] with literature ε at 455 nm [11, 12].

---

## Conclusions: Spatial decay of fluorescence

At 100 µM, the fitted α decreases from fluorescein to rhodamine 6G to rhodamine B, and the ratios between the dyes (4.4 and 11) are close to the literature ratios (3.6 and 16). A phone photograph is therefore enough to tell which dye absorbs the excitation light most strongly.

The absolute values are too small, and they do not follow the Beer–Lambert law. For fluorescein, the slope of α versus c is about one third of the value expected from Eq. (13). The transmission measurement, made with the same LED, agrees with the literature ε within 6%. The discrepancy therefore comes from the imaging measurement, not from the absorption of the solutions. Within each dye, α is not proportional to c: the rhodamine 6G values differ by a factor of 8 for a factor of 2 in concentration, rhodamine B gives the same α at 50 and 100 µM, and the scatter about a line through the origin is much larger than the fit errors. Only rhodamine B at 25 and 50 µM agrees with the literature.

We attribute the low α mainly to the phone's image processing. Equation (12) assumes that pixel values are proportional to light intensity. HDR processing compresses the brightest part of the image, as seen directly in the red channel of rhodamine B, which stopped increasing well below saturation. Compression lowers the bright start of the profile and makes it flatter, which lowers the fitted α. Inverting the sRGB encoding cannot undo it, because the processing differs from image to image. The fluorescein fits also lose their steepest part, because saturated bins near the entrance are removed.

At low concentrations, the beam still dimmed along the container, but the profile was nearly linear. With B free, Eq. (12) matches a straight line with α → 0 and a large negative B, so the fit cannot separate an exponential decay from a sloping background, and α could not be extracted.

The photographs should be taken in RAW format with fixed manual exposure and HDR turned off, so that pixel values are proportional to intensity.

---

References used (numbers from the current draft): [11, 12] PhotochemCAD (Du et al. 1998; Dixon et al. 2005). Literature ε at 455 nm as used in Sec. IV A: fluorescein 1.48 × 10⁴, rhodamine 6G 4.1 × 10³, rhodamine B 0.9 × 10³ M⁻¹cm⁻¹.
