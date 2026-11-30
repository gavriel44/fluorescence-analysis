# Molecular Fluorescence and the Beer–Lambert Law: Concentration Dependence and Spectral Shifts

## Abstract

We prepared a ten-step dilution series (0.1 → 0.0001 mM) of three fluorescent dyes: fluorescein,
Rhodamine 6G and Rhodamine B. A light beam was passed horizontally through each sample in a 7.7 cm
cuvette, and the glowing beam was photographed with a phone. This repository contains those photos,
the saved beam rectangles for every photo, and the Python code that turns each photo into a
brightness-versus-distance profile. The code fits that profile to `F(x) = A·exp(−μx) + B` to
estimate the attenuation coefficient μ (cm⁻¹). It produces a fit figure and profile table for each
photo, a summary table, and a plot of μ versus concentration for each dye. The interpretation and
known problems are in [RESULTS.md](RESULTS.md).

## File descriptions

Paths are relative to the repository root. To reproduce every figure, run
`src/fluorescence_analysis.py` once per dye (see [Running](#running)).

### `src/fluorescence_analysis.py`: main script, the only entry point
- **Description:** Chooses the dye with `DYE` at the top of the file and holds each dye's settings
  (7.7 cm length, 0.8 cm margins, 80 bins, colour channel) and concentration map. For every photo it
  extracts the beam profile, fits the exponential, and saves plots and tables. It then draws the
  region overview. It takes no command-line arguments.
- **Inputs:** The photos in `Photos/photo-FL/`, `Photos/photo-R6G/` or `Photos/photo-RB/`, and
  `<dye>/selections/beam_regions.json`.
- **Outputs:** A new folder, `<dye>/runs/run_<UTC timestamp>/`, holding the per-photo and summary
  files listed under [Output](#output).

### `src/analysis_core.py`: numerical analysis
- **Description:** Holds the settings and region definitions and the fluorescein concentration
  series. It converts pixel values to linear intensity (inverse sRGB), averages the beam
  rectangle vertically, converts pixels to cm using the calibration span, bins the profile, and
  fits `A·exp(−μx) + B`, flagging fits that are poorly constrained. It reads and writes no files.
- **Inputs:** An image array, a beam region and the analysis settings, passed in by the main
  script.
- **Outputs:** The binned profile, fit prediction, residuals and metrics (A, μ, B, regression
  error, scale uncertainty, R², notes) as Python objects.

### `src/analysis_io.py`: file input and output
- **Description:** Finds and sorts photos, loads images (JPEG/PNG directly; HEIC through macOS
  `sips`, corrected for orientation), reads and writes JSON, maps photo names to concentrations,
  and writes CSV files. It also defines the repository root.
- **Inputs:** Photo files and JSON selection files.
- **Outputs:** `results.json`, `regions.json`, `summary.csv` and `<photo>_profile.csv` in the run
  folder.

### `src/analysis_plots.py`: plotting
- **Description:** Draws each photo's figure: the photo with its beam rectangle, the profile with
  the fitted curve, and the residuals. It also draws the μ-versus-concentration plot. It contains
  an interactive helper, `select_region`, for clicking out a rectangle; the main script does not
  call it.
- **Inputs:** Images, regions and fit results from the main script.
- **Outputs:** `<photo>_fit.png` and `concentration.png` in the run folder.

### `src/review_beam.py`: region overview
- **Description:** After a run, draws every photo of that dye with its beam rectangle on one page,
  to check the rectangles visually. It does no fitting. The main script calls it.
- **Inputs:** `results.json` and `regions.json` from the run folder, plus the original photos.
- **Outputs:** `regions_overview.png` in the run folder.

### `src/tests/test_analysis.py`: unit tests
- **Description:** Tests linearization, calibration, binning, fitting on synthetic data, clipping
  handling, input validation and the output files.
- **Inputs:** Synthetic images generated inside the tests, and the fluorescein selections.
- **Outputs:** A pass/fail report. Run it with `python3 -m unittest discover -s src/tests -v`.

### `<dye>/selections/beam_regions.json` (one each for `fluorescein`, `rhodamine_6g`, `rhodamine_b`)
- **Description:** Gives each photo's calibration edges (the outer cuvette edges, taken as 7.7 cm)
  and its beam rectangle, in pixels of the original photo.
- **Inputs:** None. It was made from the photos and checked visually.
- **Outputs:** Read by the main script.

### `<dye>/selections/README.md`
- **Description:** The same rectangles as a readable table, with notes on how they were chosen.
- **Inputs / Outputs:** None. Documentation only.

### `Photos/`
- **Description:** The original photos. `photo-FL/` holds FL1–FL10 (JPEG). `photo-R6G/` and
  `photo-RB/` hold R6G1–R6G10 and RB1–RB10 (HEIC). Photo number *n* is the *n*-th concentration of
  the dilution series. `EMPTYPHOTO.heic` is a dark background shot with no cuvette; it is not used.
- **Inputs / Outputs:** Raw data. The code reads these photos and never modifies them.

### `<dye>/runs/run_<timestamp>/`: saved analysis runs
- **Description:** The output of past runs of the main script, kept for reference. RESULTS.md
  names the run behind each number.
- **Inputs:** Produced by `src/fluorescence_analysis.py`.
- **Outputs:** The figures and tables listed under [Output](#output).

### `RESULTS.md`
- **Description:** The results for all three dyes, problems with the measurement and their likely
  causes, and suggested improvements.
- **Inputs / Outputs:** None. Documentation only.

### `.gitignore`
- **Description:** Excludes Python caches and macOS `.DS_Store` files from git.

# Analysis details

The main file is `analysis/src/fluorescence_analysis.py`. Settings are at the top;
there are no command-line options. Choose the dye using `DYE` at the top of that file.

## What the script does

1. Loads the chosen dye’s original photos and corrects their orientation.
2. Loads the saved beam rectangles and separate calibration boundaries from
   the dye’s `selections/beam_regions.json` file.
3. Takes the dye's colour channel (see the table below) and applies inverse-sRGB conversion
   (explained below).
4. Averages pixels vertically inside each beam rectangle. No background is subtracted.
5. Converts pixel positions using the full 7.7 cm calibration span. The rectangle
   samples only the central 6.1 cm, inset 0.8 cm from each end (rounded inward to pixels).
   The shorter rectangle is not rescaled to 7.7 cm.
6. Groups the signal on an 80-bin grid spanning the calibrated 7.7 cm; only bins
   containing sampled pixels are saved. Excludes clipped bins (channel values
   of 254 or 255) and limits fitting to distances 0.8–6.9 cm.
7. Fits each photo once to `F(x) = A × exp(-mu × x) + B`. Here, `mu` is the
   attenuation coefficient in cm⁻¹, `A` is the amplitude, and `B` is a constant offset.
8. Saves the results and plots.

## What vertical averaging means

For each horizontal position, the script averages the channel intensities from top
to bottom inside the rectangle. For example, a column with converted intensities
`0.10, 0.20, 0.30, 0.20, 0.10` has an average of `0.18`.

Repeating this for every column turns the rectangle into a curve of **average beam
brightness versus horizontal distance**. The averaging happens after inverse-sRGB conversion.

## What inverse-sRGB conversion means

Photo (JPEG/HEIC) brightness values are not proportional to light intensity. A value of 200 does
not represent twice the light of 100. Inverse-sRGB approximately reverses the standard
brightness encoding so the exponential fit uses values closer to relative light intensity.

| Photo channel value | Converted relative intensity |
|---|---:|
| 0 | 0 |
| 128 | 0.216 |
| 255 | 1 |

So halfway up the JPEG scale represents about 22% of the intensity corresponding to
its maximum value, assuming standard sRGB encoding. These are relative values, not watts.
The conversion cannot undo HDR or other phone processing; it is not a camera calibration.

## Output

The original photos are included in the repository under `Photos/` (`EMPTYPHOTO.heic` is a dark
background shot with no cuvette in the holder; the script does not use it). Each dye has its own selections and results:

| `DYE` setting | Original photos | Channel | Results |
|---|---|---|---|
| `fluorescein` | `Photos/photo-FL/` | green | `analysis/fluorescein/runs/` |
| `rhodamine_6g` | `Photos/photo-R6G/` | green (emission ~550–560 nm) | `analysis/rhodamine_6g/runs/` |
| `rhodamine_b` | `Photos/photo-RB/` | green (see note below) | `analysis/rhodamine_b/runs/` |

Each run creates a new timestamped folder. Original photos and saved selections are
unchanged. Each dye has its own settings, rectangles and concentration map. All three
dyes use the same dilution series (photos 1–10: 0.1, 0.05, 0.025, 0.01, 0.005, 0.0025,
0.001, 0.0008, 0.0005, 0.0001 mM) and the same settings apart from the channel.
The rhodamine photos were taken from slightly farther away, so the 7.7 cm cell spans
about 2,100–2,250 px instead of about 2,370 px; each photo's own calibration handles this.
Rhodamine HEIC photos are decoded temporarily using macOS `sips`;
the originals are not converted or modified.

| File | Contents |
|---|---|
| `<photo>_fit.png` (e.g. `FL1_fit.png`, `R6G1_fit.png`) | Beam rectangle, fitted curve, and residuals for each photo |
| `<photo>_profile.csv` | Binned signal, fit inclusion flags, fitted values, and residuals |
| `summary.csv` / `results.json` | Fitted coefficients, uncertainties, diagnostic flags, and settings |
| `regions.json` | Copy of the rectangles used |
| `regions_overview.png` | All photos with their beam rectangles |
| `concentration.png` | Attenuation versus concentration for constrained fits only |

Residuals are measured minus fitted values. Reported regression errors do not include
all experimental uncertainties. A poorly constrained fit is unresolved, not zero attenuation.

Known limitation: at some concentrations (fluorescein FL4–FL10, Rhodamine 6G R6G3–R6G10,
Rhodamine B RB4–RB10) the beam profile is flat near the entrance and then falls almost
linearly instead of exponentially, likely from the phone compressing bright areas (HDR /
tone mapping). The free-offset fit then degenerates to a straight line (huge A ≈ −B,
μ ≈ 10⁻⁴) and is flagged "poorly constrained". In Rhodamine 6G, R6G2's μ also depends
noticeably on the rectangle height (0.055 → 0.029 cm⁻¹ when tightened to the beam core).

Why Rhodamine B uses green although it glows red: the photos carry an iPhone HDR gain map,
and the bright red near the beam entrance is flattened by tone mapping (plotting linear red
against linear green along the beam gives a straight line in the dim part, but red levels off
at raw ~210–217 in RB1/RB3 while green keeps rising). This is not caught by the 254–255
clipping check. With red, every RB fit degenerated; with green (raw ≤ ~110) RB1–RB3 resolve.
Retaking photos in RAW or with manual, lower exposure and HDR off would avoid this.

## Running

Set `DYE` at the top of `fluorescence_analysis.py`, then run the main file from your editor or use:

```bash
python3 /Users/gavrielfrant/Documents/university/lab/fluorescence-43/analysis/src/fluorescence_analysis.py
```

It works from any directory. Supporting code and tests are under `analysis/src/`;
photos and analysis data remain in their existing locations.
