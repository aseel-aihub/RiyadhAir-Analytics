# Verification report — implemented version 2.0

## Analytical verification

**Result: 12/12 Python unittest cases passed.**

Command: `python -m unittest discover -s tests -v`

Checks: artifact existence and public JSON, 60-row join, full KPIs, city rankings, correlation coefficients and insufficient-data behavior, filtered counts and empty subsets, complaint rates, publication suppression, annual tourism totals, annual weighted satisfaction reversal, monthly peaks, and serialization of all 20 Python Plotly figures.

## Browser verification

**Result: Chromium headless in-memory smoke test passed, with zero recorded page errors.** The generated standalone HTML was loaded through Playwright `page.set_content()`. Direct `file://` and localhost navigation attempts were blocked by the execution environment administrator; the actual served GitHub Pages URL has not been tested.

Checked using real Chromium rendering:

- All six sections and all 17 chart panels (16 distinct views; annual satisfaction appears twice for contextual navigation).
- Python/browser KPI and correlation consistency.
- City multi-selection, date filtering, clickable ranking bars, reset, and empty selection.
- Filtered CSV download and Plotly PNG image export.
- Relationship selection and marker opacity.
- Combined, shared, and independent destination scales.
- Historical year selector and seasonal baseline mode.
- Complaint count/rate switching.
- Aggregation relationship selector and annual weighted satisfaction display.
- Dark theme switching.
- 1440×1000 desktop and 390×844 mobile layouts; no page-width overflow in tested overview and tourism views.
- Genuine screenshots saved under `assets/`.

Repeat using optional development-only Playwright: `pip install playwright`, `playwright install chromium`, then `python tests/browser_smoke.py`. Set `CHROMIUM_EXECUTABLE` if using an installed Chromium executable. Playwright is not required for normal use or building the dashboard.

## Verified reference values

32,810 purchases; 46,150 visits; SAR 331.676318 weighted price; 4.36 weekly mean satisfaction; 433 complaints; 9.382449 complaints per 1,000 visits; Pearson r −0.233073 and +0.509933; annual visits 201,200 / 222,000 / 252,000; annual respondent-weighted satisfaction 4.40 → 4.188636. Three complaint categories published and two withheld. The supplied illustrative values were preserved except exact suppressed category counts were omitted from the public source files.

## Not tested / limitations

- Safari and actual Chrome application on the user's MacBook were not tested; the headless Chromium engine was tested.
- Local file navigation, local HTTP navigation and actual public GitHub Pages publication were not verified in this environment. The static assets are relative, and the standalone file embeds all scripts and styles.
- The Colab notebook was generated with one main code cell; its 20 figure definitions were executed and serialized in Python, but the notebook was not run inside Google's Colab service.
- Full keyboard, screen reader and WCAG compliance audit not performed. No formal ISO or IBCS compliance certification.
- Missing Day 3 Lab 1/3/4 source notebooks are not claimed as covered. English interface only; Arabic UI is future work.
- Public references in the implementation brief guided design; no current external source is used for the data or the computed findings.
