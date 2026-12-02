# Prepare GMNS data for Plot4GMNS

Use `osm2gmns` to create `node.csv`, `link.csv`, and `poi.csv` from an OpenStreetMap extract. Use `grid2demand` to generate `zone.csv` and estimate zone-to-zone travel demand in `demand.csv`. Keep the five CSVs together in one folder per network.

Run the examples from the repository root with `osm2gmns` and `grid2demand` installed in `gmns`. The examples were tested with `osm2gmns` 1.0.1 and `grid2demand` 1.0.6. On Windows, use Python's UTF-8 mode so GRID2DEMAND can read the names in `poi.csv`.

```powershell
conda activate gmns
python -X utf8
```

## 1. Get the OpenStreetMap extract

The example uses `datasets/Tempe/Tempe.osm`. If you already have a local extract, use its path in step 2. OSM2GMNS also reads `.xml` and `.pbf` extracts. [OSM2GMNS download options](https://osm2gmns.readthedocs.io/en/stable/get-osm-data.html)

For a relation-based download, look up the city's administrative boundary in OpenStreetMap and use its relation ID.


| City                 | OpenStreetMap relation                                  |
| ---------------------- | --------------------------------------------------------- |
| Tempe, Arizona       | [110833](https://www.openstreetmap.org/relation/110833) |
| London, UK           | [175342](https://www.openstreetmap.org/relation/175342) |
| Oak Ridge, Tennessee | [196150](https://www.openstreetmap.org/relation/196150) |

```python
from pathlib import Path

import osm2gmns as og

osm_file = Path("datasets/Tempe/Tempe.osm")
osm_file.parent.mkdir(parents=True, exist_ok=True)

if not osm_file.exists():
    og.downloadOSMData(110833, str(osm_file))

if not osm_file.is_file() or osm_file.stat().st_size == 0:
    raise RuntimeError(f"No OpenStreetMap extract was saved to {osm_file}")
```

### If the download fails

The `osm2gmns` 1.0.1 downloader can return without writing a file when Overpass responds with an HTTP error. If the Tempe file is absent, run the following in PowerShell to send the area query directly to the Lambert Overpass server. [Overpass server documentation](https://dev.overpass-api.de/overpass-doc/en/preface/commons.html)

```powershell
$osmFile = 'datasets/Tempe/Tempe.osm'
if (-not (Test-Path -LiteralPath $osmFile)) {
    New-Item -ItemType Directory -Path (Split-Path $osmFile) -Force | Out-Null
    $query = @'
<osm-script timeout="150">
  <union>
    <area-query ref="3600110833"/>
    <recurse type="node-relation" into="rels"/>
    <recurse type="node-way"/>
    <recurse type="way-relation"/>
  </union>
  <union>
    <item/>
    <recurse type="way-node"/>
  </union>
  <print mode="body"/>
</osm-script>
'@
    curl.exe --fail --remove-on-error --get --data-urlencode "data=$query" `
        --user-agent 'plot4gmns-data-preparation/1.0' `
        --output $osmFile 'https://lambert.openstreetmap.de/api/interpreter'
}
```

## 2. Export nodes, links, and points of interest

`POI=True` includes points of interest for plotting and demand estimation. The example consolidates nearby intersection nodes before writing the CSVs. Run the export in the folder where you want the network CSVs generated or replaced. [OSM2GMNS quick start](https://osm2gmns.readthedocs.io/en/stable/quick-start.html)

```python
import osm2gmns as og

dataset_dir = "datasets/Tempe"
network = og.getNetFromFile(f"{dataset_dir}/Tempe.osm", POI=True)
og.consolidateComplexIntersections(network, auto_identify=True)
og.outputNetToCSV(network, output_folder=dataset_dir)
```

Keep `x_coord` and `y_coord` as longitude and latitude, keep `from_node_id` and `to_node_id` tied to `node_id`, and retain the WKT `geometry` column in the link and POI tables. The POI type plots use attributes such as `building`, `amenity`, and `leisure`.

## 3. Generate zones and demand

GRID2DEMAND loads `node.csv` and `poi.csv`, creates a 10×10 grid, assigns nodes and POIs to zones, and estimates origin–destination volumes with a gravity model. This step regenerates `zone.csv` and `demand.csv`. The export options preserve the original OSM2GMNS node and POI columns. [GRID2DEMAND project](https://github.com/xyluo25/grid2demand)

```python
import grid2demand as gd

dataset_dir = "datasets/Tempe"
demand = gd.GRID2DEMAND(input_dir=dataset_dir)
demand.load_network()
demand.net2grid(num_x_blocks=10, num_y_blocks=10)
demand.taz2zone()
demand.map_zone_node_poi()
demand.calc_zone_od_distance()
demand.run_gravity_model()
demand.save_results_to_csv(
    output_dir=dataset_dir,
    demand=True,
    zone=True,
    node=False,
    poi=False,
    overwrite_file=True,
)
```

If `load_network()` reports an `UnboundLocalError` for `total_chunks` on Windows, check that Python is running in UTF-8 mode. If `map_zone_node_poi()` reports the same error for `zone_node_dict` or `zone_poi_dict`, check the mapping error that GRID2DEMAND prints immediately before the traceback.

## 4. Load the CSVs in Plot4GMNS

Use a Python environment with Plot4GMNS and its visualization dependencies installed. Pass the city directory containing the CSVs to the loader. Each `o_zone_id` and `d_zone_id` in `demand.csv` should match a `zone_id` in `zone.csv`. The two IDs and `volume` are sufficient for the demand heatmap. The OD flow map also needs a `geometry` column with a WKT line for each OD pair. [Plot4GMNS installation](../README.md#install)

```python
import matplotlib.pyplot as plt
import plot4gmns as p4g

mnet = p4g.generate_multi_network_from_csv("datasets/Tempe")
p4g.show_network_demand_matrix_heatmap(mnet, isSave2png=False)
plt.show()
```

To save the full set of maps and the demand heatmap from the prepared CSVs, run the plotting script from the repository root. [Tempe plotting tutorial](plot4gmns_tutorial.py)
