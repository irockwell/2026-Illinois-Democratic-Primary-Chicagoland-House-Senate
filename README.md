# 2026 Illinois Democratic Primary - Chicagoland Interactive Map

Interactive precinct-level results map for the 2026 Democratic primary across Chicagoland (Cook County and the collar counties), built with Leaflet.js.

## Features

- Precinct-level election results with hover tooltips and click details (click to pin results, click again to unpin and reenable hover)
- Race selector for U.S. Senate and 7 Congressional districts (CD-2, 5, 6, 7, 8, 9, 10)
- County toggles to show/hide regions
- Municipality, Chicago ward, and community area boundary overlays
- Split precinct handling for precincts straddling congressional district boundaries

## Data Sources

- [Chicago Board of Elections](https://chicagoelections.gov)
- [Cook County Clerk](https://results326.cookcountyclerkil.gov)
- DuPage, Kane, Lake, McHenry, and Will county clerk offices
- Precinct boundaries from county ArcGIS services and the City of Chicago data portal

## Building the Data

Requires Python 3 with `shapely`, `xlrd`, `requests`, and `openpyxl`.

Each county has its own build script:

| Script | Description |
|--------|-------------|
| `build_chicago.py` | Chicago precinct results from XLS files and city boundary API |
| `build_map.py` | Suburban Cook County results from Excel files |
| `build_dupage.py` | DuPage County results via ArcGIS and Excel |
| `build_lake.py` | Lake County results via ArcGIS and XML spreadsheets |
| `build_kane.py` | Kane County results via election website scraping |
| `build_mchenry.py` | McHenry County results via ArcGIS and Excel |
| `build_will.py` | Will County results via ArcGIS and text detail files |
| `clip_precincts.py` | Clips split precincts to congressional district boundaries using Census blocks |

## Deployment

Hosted on GitHub Pages from the root of the `main` branch. The `index.html` and JSON data files are served directly.

## AI Disclosure

Claude Code helped build the map. [OpenAI Codex](https://github.com/codex) contributed code and tests for population-weighted municipal estimates.

## Municipal results

The municipality panel uses the selected race and active counties. It shows the number of contributing precincts and labels estimates when only part of a precinct contributes. Registration, ballots and votes use the same shares. Turnout is computed from the weighted counts. These estimates assume equal turnout and candidate support across each reporting unit. The election authority does not report these partial-precinct totals.

Chicago uses directly reported precinct returns. Elsewhere each municipality receives the fraction of the reporting unit's 2020 population whose block internal points fall inside the municipality. Unincorporated population stays in the denominator. A reporting unit without populated block points contributes no estimated votes. Senate results use whole precincts once, while congressional results use district pieces where available. Counts are rounded after summing by candidate. The precinct and district totals are unchanged.

To regenerate municipal_weights.json from the project directory, use Python with Shapely 2 and pyshp and the Illinois 2020 tabulation block shapefile (POP20, INTPTLAT20, INTPTLON20).

    python3 build_municipal_weights.py /path/to/tl_2020_17_tabblock20.shp

## Municipal boundaries

The primary and [November maps](https://github.com/irockwell/Illinois-2026-General-Election) share [Illinois DOT town geometry](https://gis1.dot.illinois.gov/arcgis/rest/services/MapBase/ILBoundaries/MapServer/9). municipal_lines.json stores each shared edge once and uses the primary map’s town names. municipal_polygons.json provides the matching shapes for 2020 block weighting. This changes some estimated municipal results. Reported precinct results are unchanged.
