# Results, problems and possible improvements

Analysis of beam attenuation from phone photos of fluorescein, Rhodamine 6G and Rhodamine B
(10 concentrations each, 0.1 → 0.0001 mM). Each photo's beam profile is fitted to
`F(x) = A·exp(−μx) + B`; see [README.md](README.md) for the method.

Numbers below come from these runs (all run folders are committed under `<dye>/runs/`):

| Dye | Run | Channel | Notes |
|---|---|---|---|
| Fluorescein | `fluorescein/runs/run_20261129_115003_881808_UTC` | green | 0.8 cm end margin |
| Rhodamine 6G | `rhodamine_6g/runs/run_20261129_120732_462542_UTC` | green | R6G2–R6G5 rectangles tightened to the beam core |
| Rhodamine B | `rhodamine_b/runs/run_20261129_122407_011597_UTC` | green | red channel abandoned (see Problem 2) |

Earlier runs kept for comparison: `fluorescein/runs/run_20261129_114157_135464_UTC` (0.5 cm
margin, rectangles spanning the whole cell), `rhodamine_6g/runs/run_20261129_120107_141206_UTC`
(before R6G2–R6G5 were tightened) and `rhodamine_b/runs/run_20261129_120134_406321_UTC`
(red channel).

## 1. Results

### Attenuation coefficient μ (cm⁻¹) — fits the script accepts as constrained

| Concentration | Fluorescein | Rhodamine 6G | Rhodamine B |
|---|---|---|---|
| 0.1 mM | **1.007 ± 0.018** | **0.230 ± 0.006** | **0.090 ± 0.013** |
| 0.05 mM | **0.714 ± 0.023** | **0.029 ± 0.002** | **0.092 ± 0.010** |
| 0.025 mM | **0.209 ± 0.021** | unresolved | **0.046 ± 0.010** |
| ≤ 0.01 mM | unresolved | unresolved | unresolved |

Errors are regression standard errors only; they do not include camera, rectangle or
channel systematics (which are larger — see below). "Unresolved" means the fit was flagged
*poorly constrained* (μ ≈ 10⁻⁴ with A ≈ −B huge); it is **not** a measurement of zero.

### μ per concentration

| Dye | μ / c (M⁻¹cm⁻¹, natural log) | Weighted slope of μ vs c through 0 |
|---|---|---|
| Fluorescein | 8,300 – 14,300 | ≈ 10,500 ± 160 |
| Rhodamine 6G | 570 – 2,300 | not meaningful (2 points disagree 4×) |
| Rhodamine B | 900 – 1,850 | ≈ 1,200 ± 100 |

### What can be concluded

- **Fluorescein attenuates the excitation beam about 10× more than either rhodamine.** This is
  the most robust result: three resolved points, all clearly larger than any rhodamine value.
  It is consistent with a blue excitation source (fluorescein absorbs strongly in the blue,
  rhodamines mainly in the green–yellow).
- **Rhodamine 6G and Rhodamine B are of the same order** (μ ≈ 0.1–0.2 cm⁻¹ at 0.1 mM). Their
  relative ordering is not reliable.
- **μ is not proportional to concentration** within any dye (e.g. RB1 ≈ RB2 although RB1 is
  twice as concentrated; R6G1/R6G2 ratio is 8 instead of 2). Beer–Lambert linearity cannot be
  confirmed from these photos.

## 2. Problems, likely reasons, and evidence

### Problem 1 — Most fits are degenerate ("poorly constrained")

**What happens:** 7/10 fluorescein, 8/10 R6G and 7/10 RB photos give μ ≈ 10⁻⁴ cm⁻¹ with a huge
amplitude cancelled by an equally huge negative offset (e.g. FL4: A = 724, B = −723).

**Why:** the measured profile falls **almost linearly** with distance instead of curving like an
exponential. With a free offset B, a straight line is best matched by an exponential with
μ → 0 and A·μ equal to the slope, so μ is no longer determined by the data.

**This is not simply "too little absorption":** the beam visibly dims in these photos. Signal
drop between the first and last fitted bins:

| Photo | Concentration | Measured drop | Drop expected from the dye's slope |
|---|---|---|---|
| FL4 | 0.01 mM | 55 % | 47 % |
| FL6 | 0.0025 mM | 17 % | 15 % |
| R6G4 | 0.01 mM | 23 % | 7 % |
| RB4 | 0.01 mM | 29 % | 7 % |
| RB7 | 0.001 mM | 21 % | 0.7 % |
| FL9 | 0.0005 mM | 8 % | 3 % |

The drop is there, but its *shape* is wrong for an exponential, and at low concentrations it is
much larger than the dye can explain (Problem 3).

### Problem 2 — The phone's HDR tone mapping flattens bright regions

**Evidence:**
- The HEIC files contain an iPhone **HDR gain map**, and all photos were shot on auto
  (ISO 12500, 1/15–1/17 s, f/1.78).
- Plotting linear red against linear green along the beam should give a straight line (both
  channels see the same fluorescence). In RB1/RB3 it is straight in the dim part of the beam,
  but **red levels off at raw ≈ 210–217** near the entrance while green keeps rising. The
  same bend appears weakly in R6G1.
- With the red channel, *every* Rhodamine B fit failed; with the dimmer green channel
  (raw ≤ ~110) RB1–RB3 resolve.

**Why it matters:** the brightest part of the beam (near the entrance) is under-reported, which
flattens the start of the profile and pushes it towards a straight line (Problem 1). This roll-off
starts well below 255, so the script's clipping check (254–255) does not catch it. The
inverse-sRGB conversion cannot undo it, because the tone curve is adaptive and image-specific.

### Problem 3 — A concentration-independent dimming along the beam

Even the most dilute samples, where absorption should be negligible, lose 8–20 % of their
brightness across the cell (FL8–FL10, R6G6, RB5–RB8). Likely contributors:

- **Beam divergence / focus:** if the beam spreads vertically beyond the rectangle (or is
  focused near the entrance), less of it is captured further along, independent of the dye.
- **Beam tilt:** in several photos (e.g. R6G6, R6G7, RB3) the beam is slightly tilted relative to
  the horizontal rectangle.
- **Lens vignetting and viewing angle:** brightness falls off towards the image edges, and the
  far end of the cell is seen at a different angle through the glass.
- **Phone processing:** local tone mapping / noise reduction differs between the bright
  entrance and the dim far end.

This adds an apparent attenuation to every photo, so μ at low concentration is overestimated
or unfittable, and μ vs c does not pass through zero.

### Problem 4 — Bulk glow and scattered light

- At high Rhodamine 6G concentration (R6G2–R6G5) **the whole solution glows**, not just the beam
  (secondary emission and scattering). The rectangle height then matters a lot: tightening
  R6G2's rectangle from 418 px to the beam core (309 px) changed μ from **0.055 to 0.029 cm⁻¹**.
- The **blue channel is dominated by scattered excitation light** (the blue/purple glow on the
  cuvette walls), not fluorescence. Fitting blue gives μ that *increases* as Rhodamine B is diluted
  (0.24 → 1.03 → 1.86 cm⁻¹), which is physically impossible for absorption. Blue (and therefore
  total brightness) must not be used.
- In the weakest photos (e.g. RB10) the wall glow near the far end is comparable to the beam,
  giving a profile that *rises* at the end (−42 % "drop").

### Problem 5 — The absolute values look far too low for fluorescein

For basic fluorescein the literature molar absorptivity at its 490 nm peak is roughly
7×10⁴ M⁻¹cm⁻¹ (decadic), i.e. μ ≈ 17 cm⁻¹ at 0.1 mM — the beam would be absorbed within about
1 mm. The measured μ ≈ 1 cm⁻¹, and the beam visibly crosses the whole cell in FL1. Likely
reasons (not verified):
- The excitation wavelength is not at the absorption peak (unknown LED spectrum / filter).
- The solution pH: the neutral/acidic forms of fluorescein absorb much less than the dianion.
- Concentration differences from the nominal dilution series.
- The camera systematics above (Problems 2–3) compress the measured drop.

So the numbers should be presented as **relative, exploratory estimates**, not as molar
absorptivities.

### Problem 6 — Rhodamine photos were taken at a different scale

The rhodamine photos were taken farther from the cell (7.7 cm ≈ 2,100–2,250 px vs ≈ 2,370 px
for fluorescein). Each photo is calibrated individually, so this does not bias μ, but the camera
position and possibly exposure/processing differ between series.

### Technical note

This machine runs Python 3.14 with NumPy 1.26, a combination where ordinary arithmetic
operators on large arrays can silently return wrong values. The project's `linearize` uses
explicit NumPy functions to avoid this, and the saved results were checked; any new code that
does arithmetic on whole images should do the same (or upgrade NumPy).

## 3. What could be improved

### Taking the photos (biggest gain)

1. **Shoot RAW (ProRAW) or with a manual-exposure app, with HDR off.** This removes the tone
   mapping (Problem 2) and makes pixel values proportional to light.
2. **Fix exposure, ISO and white balance for the whole series**, and use a lower ISO
   (12500 is very noisy). Expose so the brightest beam is well below saturation.
3. **Tripod at a fixed distance**, camera perpendicular to the cell and centred on it, so
   vignetting and viewing angle are the same in every photo.
4. **Align the beam horizontally** and check it is fully inside the cell height along its length.
5. **Take reference frames for every sample:** one with the light source off (dark frame) and
   one with the solvent-only cuvette (scatter/wall glow), to subtract background properly.
6. **Record the excitation wavelength** (LED/filter) and the **pH** of the fluorescein solution.

### Analysis (possible with the existing photos)

1. **Measure the offset instead of fitting it freely.** Add a background band beside the beam
   (the code already supports `bg0`/`bg1` and `subtract_background=True`) and fix B from it. A
   free B is the direct cause of the A ≈ −B degeneracy.
2. **Correct for the concentration-independent dimming.** Use the most dilute photo of each
   series (where absorption is negligible) as a reference profile and divide the other profiles
   by it before fitting.
3. **Exclude tone-compressed bins**, not only clipped ones — e.g. drop bins where the channel
   exceeds ~190 instead of 254 — or keep using the dimmer green channel.
4. **Fit all concentrations of a dye together** with μ = ε·c (+ a shared constant for the
   systematic dimming), instead of ten independent fits. This uses the weak photos instead of
   discarding them.
5. **Report systematic uncertainties:** repeat the fits with different rectangle heights,
   margins and channels and quote the spread alongside the regression error.
6. **Follow the beam if it is tilted**, using a tilted or per-column centred band instead of a
   fixed horizontal rectangle.

## 4. Bottom line

- Usable values: fluorescein FL1–FL3, Rhodamine 6G R6G1–R6G2 (R6G2 rectangle-sensitive),
  Rhodamine B RB1–RB3 (with green).
- Robust conclusion: fluorescein absorbs the excitation light about an order of magnitude more
  than either rhodamine.
- Not supported by these photos: Beer–Lambert proportionality, absolute molar absorptivities,
  any value below 0.025 mM.
- Main causes: phone HDR tone mapping, a dimming along the beam that does not depend on the
  dye, and a free offset in the fit that lets a straight-line profile drive μ to zero.
