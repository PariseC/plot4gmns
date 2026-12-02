# Changelog

## 2026-12-01

- Added `tempe.osm` from OpenStreetMap relation `110833` using the Lambert Overpass endpoint after the endpoint built into `osm2gmns` failed its TLS handshake. [OpenStreetMap contributors](https://www.openstreetmap.org/copyright)
- Validated the OSM XML and ran the GMNS conversion with `osm2gmns` 1.0.1 in `gmns`. The temporary CSV export contained 7,289 nodes and 15,623 links after intersection consolidation.
- The conversion line in `te.py` opens `asu.osm`. To convert the Tempe extract, pass `tempe.osm` to `og.getNetFromFile`.
- Added `knoxville.osm` using Knoxville's OpenStreetMap relation `197353`. Relation `196150` identifies Oak Ridge. The `osm2gmns` request to Lambert returned HTTP 406, and an encoded Overpass GET retrieved the extract. [Knoxville on OpenStreetMap](https://www.openstreetmap.org/relation/197353)
- Validated the Knoxville OSM XML and exported 11,903 GMNS nodes and 27,541 links to temporary CSV files using `osm2gmns` 1.0.1 in `gmns`.
- Expanded `tutorial/how_to_prepare_plot4gmns_accepted_data.md` with the Tempe workflow from OSM download to Plot4GMNS, including verified relation IDs, download troubleshooting, and the Windows UTF-8 launch option for GRID2DEMAND.
- Tested the guide's Python examples against a temporary Tempe dataset. Generated the five CSVs in `gmns` with one GRID2DEMAND worker, checked the link and OD references and the node and POI hashes, and rendered the demand heatmap in `lanetop`. Both PowerShell snippets passed a syntax check.
- Linked the data preparation tutorial from the Usage section of `README.md`.
- Declared NumPy in `requirements.txt` because Plot4GMNS imports it directly. Documented the `uv` install command in `README.md` and updated the Quickstart to load the London dataset and export its interactive map.
- Verified clean `uv pip install -r requirements.txt` installs on Windows with Python 3.12 and 3.13. Both environments passed `uv pip check` and generated a link plot, a demand heatmap, and the London HTML map.
- Updated `tutorial/plot4gmns_toturial_notebook.ipynb` with the README's `uv` setup and London map and the data preparation guide's opt-in Tempe workflow. Cleared the older saved plot outputs so the notebook shows the current examples when run.
- Validated the notebook format and Ruff checks in `gmns`. Ran the bundled London example from `tutorial/` and the Tempe preparation from the repository root in temporary copies. Verified the London HTML map, 15 default plots, and all five Tempe CSVs. The notebook cells also passed in a standalone Python run.

### London plotting fixes

- Updated `plot4gmns/network.py`, `plot4gmns/func_lib.py`, `plot4gmns/plot4gmns.py`, and `plot4gmns/utility_lib.py` to plot `signal` nodes, use available numeric distribution values, and explain unavailable modes and metrics.
- Updated `te.py` and `README.md` to handle unavailable plots. London has 962 signal nodes, 3,067 links with lane counts, and 17,098 links with free speeds. Its link data has only `auto` and no capacity values, and `poi.csv` lacks both per-POI demand columns.
- Fixed `pyproject.toml` so the wheel includes the Python package. Verified that a temporary install exports all seven plotting functions and renders the London signal figure. The demo reports the package version and import path if an older install lacks the node-type function.
- Added eight regression cases in `tests/test_network_plots.py`. All passed with pandas 2 and 3, and the London demo generated 14 PNGs headlessly. Ruff passed for the demo and tests. The package modules had the same 14 Ruff findings as the baseline.

### Figure titles

- Added descriptive titles to all 22 plotting functions in `plot4gmns/plot4gmns.py`. Filtered plots identify the selected mode, type, or range. Overlays preserve existing titles.
- Fixed rendering of CSV location points, geometry outlines, and demand flows over zones without labels so these plots can export with titles.
- Documented title behavior in `README.md` and extended `tests/test_network_plots.py`. All 14 tests passed on pandas 2 and 3. Checked titles in exports from all 22 plot types and in the 14 London demo PNGs. Ruff and `git diff --check` passed for this change.

### README navigation

- Replaced the expanded table of contents in `README.md` with centered section links and added a BibTeX citation for Plot4GMNS. Verified all eight navigation links and the tutorial's existing installation link.

### Tutorial script

- Updated `tutorial/plot4gmns_tutorial.py` to run the bundled London example and export the HTML map and PNGs under `build/plot4gmns-tutorial`. Added `--prepare-tempe` to opt into the notebook's OSM2GMNS and GRID2DEMAND workflow.
- Verified both script commands in temporary checkouts using `gmns`. The bundled London run generated the HTML map and 14 PNGs. The opt-in run used the local Tempe extract and produced all five CSVs plus zone and demand plots. Ruff checks, formatting checks, and all 14 plotting tests passed.

### Beginner Python tutorial

- Made `tutorial/plot4gmns_tutorial.py` a step-by-step London example with setup instructions, direct plotting calls, and the location of the saved files. The optional Tempe example now runs when `PREPARE_TEMPE` is set to `True` in the script. Updated the instructions in `docs/User Guide/plot4gmns_user_guide.tex`.
- Verified both examples using Matplotlib's headless backend in `gmns`. London generated 16 PNGs and an HTML map. Tempe generated five CSVs and two PNGs from the bundled extract. All 14 plotting tests passed with third-party pytest plugin autoload disabled. Ruff lint and formatting checks and the LaTeX guide build passed.

### Tempe documentation images

- Updated `README.md` to use 22 local images in `docs/media/tempe/`. Matched the original gallery's dark Kepler.gl preview, pale-purple links, yellow POIs, and blue-to-red demand heatmap. Framed the detailed maps around central Tempe.
- Documented the separate bike export, OSM2GMNS default capacities, and centroid-based OD flows. The per-POI attraction and production examples explain the additional fields they require.
- Inspected the rendered gallery, verified all 22 image references and PNG files, parsed the README Python examples, and ran `git diff --check`.

### Plot4GMNS user guide

- Created `docs/User Guide/plot4gmns_user_guide.tex`, its compiled PDF, and two London figures. Updated the 2021 guide for Plot4GMNS 0.1.4 with the current API, GMNS input fields, London and Tempe workflows, and a migration reference. Linked the new guide from `README.md`.
- Compiled and visually reviewed all nine pages without LaTeX layout warnings. Ran all six Python listings and verified the current tutorial with Tempe enabled in a temporary checkout. The tutorial generated 16 London PNGs, the interactive map, and five Tempe CSVs with two plots.

### Tempe plotting tutorial

- Simplified `tutorial/plot4gmns_tutorial.py` to six direct plotting steps using the prepared Tempe CSVs. The separate `tutorial/how_to_prepare_plot4gmns_accepted_data.md` guide covers CSV generation and links to the plotting script.
- Updated `docs/User Guide/plot4gmns_user_guide.tex` and regenerated the PDF to show the Tempe tutorial command and the separate preparation instructions.
- Ran the tutorial headlessly from the repository root and from `tutorial/` in temporary checkouts. Both runs generated 13 PNGs and an interactive HTML map, and SHA-256 checks confirmed that the five input CSVs were unchanged. All 14 plotting tests passed with third-party pytest plugin autoload disabled. Ruff lint and formatting checks passed, and the updated PDF pages were rendered and visually reviewed.

### Tempe notebook and expanded user manual

- Updated `tutorial/plot4gmns_toturial_notebook.ipynb` to follow the prepared Tempe tutorial with a setup cell, a map-loading cell, and 13 cells that each produce one plot. Each plot also saves a PNG under `build/plot4gmns-notebook/p4g_fig_results`. The notebook links to the separate data preparation guide.
- Expanded `docs/User Guide/plot4gmns_user_guide.tex` and its PDF to 25 pages with 21 Tempe figures. Added setup and export instructions, CSV field references, illustrated walkthroughs, styling examples, and troubleshooting. Linked the notebook from `README.md`.
- Validated the notebook and ran all 15 code cells in a Python kernel. The run produced 13 inline figures, 13 PNGs, and the interactive HTML map. All 20 manual Python listings ran in a temporary checkout, and all 14 plotting tests passed with third-party pytest plugin autoload disabled. Ruff checked the notebook, and all 25 manual pages were rendered and visually reviewed.

### README Tempe quick start

- Added a beginner quick start to `README.md` with the tutorial command, output location, and links to the script, notebook, and user manual. Data preparation is covered in the separate guide. The README and `tutorial/plot4gmns_toturial_notebook.ipynb` link to the dated manual PDF.
- Verified six local README file links and 22 gallery figure paths, and parsed all 20 Python examples. The quick-start command generated 13 PNGs and the interactive HTML map in the documented folder.

### Read the Docs site

- Added a Sphinx site under `docs/source` and a root `.readthedocs.yaml` for hosted builds. It uses Furo with a responsive landing page, copyable Tempe examples, a CSV guide, a plot picker, an API reference, and the downloadable user manual. Documented local builds in `docs/source/README.md` and corrected three exported API docstrings.
- Built all seven pages with Sphinx warnings treated as errors. Checked 23 API entries and 433 local links and assets, ran all three Python examples against Tempe, and verified the landing page and quickstart navigation in Chrome at desktop and mobile widths and in dark mode.

### Project policies

- Updated `CODE_OF_CONDUCT.md`, `SECURITY.md`, and `CONTRIBUTING.md` for Plot4GMNS. Retained the Contributor Covenant attribution, used the published maintainer address for reports, and documented editable installation, pytest, and GMNS-specific bug reports. Linked the contribution section of `README.md` to the revised guide.
- Verified the policy links and maintainer address, confirmed that a Kepler.gl HTML export embeds source CSV attributes, and ran all 14 tests successfully.
