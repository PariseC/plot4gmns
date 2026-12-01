div# Plot4GMNS: An open-source academic research tool for visualizing multimodal networks for transportation system modeling and optimization

[![Codacy Badge](https://app.codacy.com/project/badge/Grade/fa4f13889fb546afb83b1a174210e9cc)](https://app.codacy.com/gh/xyluo25/plot4gmns/dashboard?utm_source=gh&utm_medium=referral&utm_content=&utm_campaign=Badge_grade) [![Downloads](https://static.pepy.tech/badge/plot4gmns)](https://pepy.tech/project/plot4gmns) [![PyPI version](https://badge.fury.io/py/plot4gmns.svg)](https://badge.fury.io/py/plot4gmns) [![License](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](https://opensource.org/licenses/Apache-2.0)[![Maintenance](https://img.shields.io/badge/Maintained%3F-yes-green.svg)](https://GitHub.com/Naereen/StrapDown.js/graphs/commit-activity)[![Ask Me Anything !](https://img.shields.io/badge/Ask%20me-anything-1abc9c.svg)](https://GitHub.com/Naereen/ama)

**Authors:** Dr. Junhua Chen, Zanyang Cui, Xiangyong Luo

**Email:** cjh@bjtu.edu.cn, zanyangcui@outlook.com, luoxiangyong01@gmail.com

<div align="center">

[**Introduction**](#introduction)
[**Beginner Quick Start**](#beginner-quick-start)
[**Installation**](#installation)
[**Features**](#features)
[**Usage**](#usage)
[**Call for Contributions**](#call-for-contributions)
[**Contributors**](#contributors)

</div>

## Introduction

Plot4GMNS visualizes transportation networks and travel demand from General Modeling Network Specification (GMNS) CSV files. It creates Matplotlib plots, PNG exports, and an interactive Kepler.gl map. [GMNS specification](https://github.com/zephyr-data-specs/GMNS)

<a name="quickstart"></a>

## Beginner Quick Start

The tutorial uses the prepared `node.csv`, `link.csv`, `poi.csv`, `zone.csv`, and `demand.csv` in `datasets/Tempe`. If you need to create these files or prepare a different network, follow the separate guide. [Tempe data preparation guide](tutorial/how_to_prepare_plot4gmns_accepted_data.md)

From the repository root, install the dependencies in a Python 3.10 or later environment and run the tutorial. [Environment setup](#install)

```sh
python -m pip install -r requirements.txt
python tutorial/plot4gmns_tutorial.py
```

Open `plot4gmns_vis_map.html` in `build/plot4gmns-tutorial/p4g_fig_results` to explore the network. The same folder contains 13 PNGs, including the road map, zone map, and trip demand heatmap.

Use the notebook to run one plot per cell. The manual explains how to read and customize the figures and troubleshoot common issues. [Python script](tutorial/plot4gmns_tutorial.py) · [Tempe notebook](tutorial/plot4gmns_toturial_notebook.ipynb) · [User manual (PDF)](docs/User%20Guide/plot4gmns_user_guide20261201.pdf) · [LaTeX source](docs/User%20Guide/plot4gmns_user_guide.tex)

<img src="docs/media/tempe/interactive_map.png" width="800" alt="Tempe roads and points of interest in the Kepler.gl interface on a dark basemap"><br/>

Tempe in Kepler.gl with the CARTO Dark Matter basemap. Map data © OpenStreetMap contributors. [CARTO basemaps](https://docs.carto.com/faqs/carto-basemaps) · [OpenStreetMap attribution](https://www.openstreetmap.org/copyright)

<a name="requirements"></a>
<a name="install"></a>

## Installation

To use `uv`, create a virtual environment with `uv venv --python 3.12`, activate it, and install the dependencies from the repository root. [Runtime dependencies](requirements.txt)

```sh
uv pip install -r requirements.txt
```

To install this checkout as a package, run `python -m pip install .` from the repository root. To install the published package from PyPI, use `python -m pip install plot4gmns`.

## Features

* [X]  **show GMNS data elements (coordinates or geometry included)**
* [X]  **web-based network visualization**
* [X]  **show networks in different modes**
* [X]  **show network with given node types**
* [X]  **show network by given link types**
* [X]  **show network by given link attributes range**
* [X]  **show network by link attributes distribution**
* [X]  **show network with given POI types**
* [X]  **show network by poi attributes distribution**
* [X]  **show network demand matrix heatmap**
* [X]  **show network demand OD**
* [X]  ***Show only network elements of interest***
* [X]  ***Show different networks on one diagram***
* [X]  ***Set the drawing style***

## Usage

The plotting examples use the same prepared Tempe data. From the repository root, start an interactive Python session and load the CSVs before trying individual plotting calls. The calls save titled PNGs in `p4g_fig_results` by default.

```python
import plot4gmns as p4g

mnet = p4g.generate_multi_network_from_csv("datasets/Tempe")
```

The detailed network figures focus on central Tempe. The zone and demand views cover the full extract.

### Network layers

Plot4GMNS supports nodes, links, lanes, zones, locations, geometries, points of interest (POIs), movements, and demand. [GMNS data elements](https://github.com/zephyr-data-specs/GMNS/tree/main/spec)

```python
cf_node = p4g.show_gmns_nodes(mnet)
cf_node.show()

cf_link = p4g.show_gmns_links(mnet)
cf_link.show()

# you can also show the combined network
cf_node_link = p4g.show_gmns_links(mnet, fig_obj=cf_node)
cf_node_link.show()

p4g.show_gmns_poi(mnet).show()
if mnet.zone_loaded:
    p4g.show_gmns_zones(mnet).show()
```

<img src="docs/media/tempe/network_nodes.png" width="800" alt="GMNS nodes in central Tempe"><br/>

<img src="docs/media/tempe/network_links.png" width="800" alt="GMNS road links in central Tempe"><br/>

<img src="docs/media/tempe/network_links_combine.png" width="800" alt="Tempe GMNS nodes overlaid with road links"><br/>

<img src="docs/media/tempe/network_pois.png" width="800" alt="Points of interest in central Tempe"><br/>

<img src="docs/media/tempe/network_zones.png" width="800" alt="GRID2DEMAND analysis zones for the Tempe network"><br/>

### Travel modes

Mode filters use the semicolon-separated `allowed_uses` values in `link.csv`. The prepared Tempe road network records `auto`.

```python
# draw 'all' modes network and save to png file
cf = p4g.show_network_by_modes(mnet=mnet)
# show the figure on the current window
cf.show()
```

<img src="docs/media/tempe/network_by_mode.png" width="800" alt="Central Tempe road links and points of interest for the prepared travel modes"><br/>

The bicycle figure uses a separate Tempe export with `bike` in `allowed_uses`. Load a bicycle-enabled GMNS network before running this filter.

```python
# show 'bike' mode network
cf = p4g.show_network_by_modes(mnet=mnet, modes=['bike'])
if cf is not None:
    cf.show()
```

<img src="docs/media/tempe/network_by_bike_mode.png" width="800" alt="Central Tempe bicycle links from a bike-only OSM2GMNS export"><br/>

### Signalized intersections

Use the `ctrl_type` values in `node.csv`. Tempe uses `signal` for traffic signals.

```python
cf = p4g.show_network_by_node_types(mnet=mnet, ctrl_type=['signal'])
if cf is not None:
    cf.show()
```

<img src="docs/media/tempe/network_by_node_type.png" width="800" alt="Signalized intersections in central Tempe marked with red diamonds"><br/>

### Link types

```python
# show network by given link types
mnet.link.link_coords.clear()
cf = p4g.show_network_by_link_types(mnet=mnet, link_types=["secondary", "tertiary"])
cf.show()
```

<img src="docs/media/tempe/network_by_link_type.png" width="800" alt="Secondary and tertiary road links in central Tempe"><br/>

### Link ranges

```python
# show network by given link length range
cf = p4g.show_network_by_link_length(mnet=mnet,min_length=10,max_length=50)
cf.show()
```

<img src="docs/media/tempe/network_by_link_length.png" width="800" alt="Central Tempe links between 10 and 50 metres long"><br/>

```python
# show network by given link lane range
cf = p4g.show_network_by_link_lanes(mnet=mnet,min_lanes=1,max_lanes=3)
cf.show()
```

<img src="docs/media/tempe/network_by_link_lane.png" width="800" alt="Central Tempe links with one to three lanes"><br/>

```python
# show network by given link free speed range
cf = p4g.show_network_by_link_free_speed(mnet=mnet,min_free_speed=10,max_free_speed=40)
cf.show()
```

<img src="docs/media/tempe/network_by_link_free_speed.png" width="800" alt="Central Tempe links with free-flow speeds from 10 to 40 kilometres per hour"><br/>

### Link distributions

Link distributions use finite, non-negative values and report how many links they omit. A plot with no usable values prints a reason and returns `None`.

```python
# show network by link lane distribution
cf = p4g.show_network_by_link_lane_distribution(mnet=mnet)
if cf is not None:
    cf.show()
```

<img src="docs/media/tempe/network_by_link_lane_distribution.png" width="800" alt="Central Tempe road links drawn with widths proportional to their lane counts"><br/>

The capacity figure uses a separate Tempe export with numeric `capacity` values from OSM2GMNS defaults.

```python
# show network by link capacity distribution
cf = p4g.show_network_by_link_capacity_distribution(mnet=mnet)
if cf is not None:
    cf.show()
```

<img src="docs/media/tempe/network_by_link_capacity_distribution.png" width="800" alt="Central Tempe road-link capacity using OSM2GMNS defaults"><br/>

```python
# show network by link free speed distribution
cf = p4g.show_network_by_link_free_speed_distribution(mnet=mnet)
if cf is not None:
    cf.show()
```

<img src="docs/media/tempe/network_by_link_free_speed_distribution.png" width="800" alt="Central Tempe road links drawn with widths proportional to free-flow speeds"><br/>

### POI types

```python
cf = p4g.show_network_by_poi_types(mnet=mnet, poi_type=["apartments", "park"])
cf.show()
```

<img src="docs/media/tempe/network_by_poi_type.png" width="800" alt="Apartments and parks highlighted in central Tempe"><br/>

### POI trip distributions

These plots use numeric per-POI `attraction` or `production` values in `poi.csv`.

```python
# show network by poi attraction distribution
cf = p4g.show_network_by_poi_attraction_distribution(mnet=mnet)
if cf is not None:
    cf.show()
```

```python
# show network by poi production distribution
cf = p4g.show_network_by_poi_production_distribution(mnet=mnet)
if cf is not None:
    cf.show()
```

### Demand heatmap

```python
cf = p4g.show_network_demand_matrix_heatmap(mnet)
cf.show()
```

<img src="docs/media/tempe/network_by_demand_matrix_heatmap.png" width="800" alt="Blue-to-red heatmap of estimated Tempe origin-destination trip volumes"><br/>

### Demand flow map

The OD flow map uses a WKT `LINESTRING` in `demand.csv` for each pair. The Tempe figure shows the 150 highest-volume interzone flows as straight lines between zone centroids.

```python
cf = p4g.show_network_by_demand_OD(mnet=mnet)
if cf is not None:
    cf.show()
```

<img src="docs/media/tempe/network_by_demand_od.png" width="800" alt="Tempe’s 150 highest-volume interzone flows drawn between zone centroids"><br/>

<a name="advance-usage"></a>

### Advanced Usage

**Step 1: Show only network elements of interest**

The tool displays all elements by default, such as nodes, links, and POIs. If you want to display only the elements of interest, you can refer to the following example to modify the state of other elements before invoking the drawing command.

```python
show_nodes = mnet.node_loaded
try:
    mnet.node_loaded = False
    cf = p4g.show_network_by_link_lane_distribution(mnet=mnet)
    if cf is not None:
        cf.show()
finally:
    mnet.node_loaded = show_nodes
```

<img src="docs/media/tempe/network_by_link_lane_distribution2.png" width="800" alt="Tempe road lane counts and points of interest shown together"><br/>

**Step 2. Overlay network layers**

Pass an existing figure as `fig_obj` to add a layer and keep the figure's title.

```python
tempe_layers = p4g.generate_multi_network_from_csv("datasets/Tempe")
cf = p4g.show_gmns_links(tempe_layers)
p4g.show_gmns_poi(tempe_layers, fig_obj=cf)
cf.show()
```

<img src="docs/media/tempe/network_links_and_pois.png" width="800" alt="Central Tempe road links with a points-of-interest overlay"><br/>

**Step 3: Set the drawing style**

Users can refer to the following examples to adjust the color, size and other attributes of the image before drawing.


| parameter                             | Value                   | Description                      |
| --------------------------------------- | ------------------------- | ---------------------------------- |
| mnet.style.figure_size                | tuple,(width,height)    | Image size                       |
| mnet.style.dpi                        | int                     | the resolution in dots per inch. |
| mnet.style.node_style.size            | int                     | node marker size                 |
| mnet.style.node_style.colors          | dict,{node_type:color}  | node color in different types    |
| mnet.style.node_style.markers         | dict,{node_type:marker} | node marker in different types   |
| mnet.style.link_style.linecolor       | str                     | link color                       |
| mnet.style.link_style.linewidth       | float                   | link width                       |
| mnet.style.poi_style.facecolor        | str                     | POI facecolor                    |
| mnet.style.poi_style.edgecolor        | str                     | POI edgecolor                    |
| mnet.style.demand_style.linecolor     | str                     | demand flow line color           |
| mnet.style.demand_style.linelinewidth | float                   | demand flow line width           |
| mnet.style.zone_style.linewidth       | float                   | zone grid line width             |
| mnet.style.zone_style.edgecolors      | str                     | zone grid edgecolors             |
| mnet.style.zone_style.fontsize        | int                     | zone label font size             |
| mnet.style.zone_style.fontcolor       | str                     | zone label font color            |

```python
mnet.style.node_style.size = 3
mnet.style.link_style.linecolor = 'green'
mnet.style.poi_style.facecolor = 'gray'
cf = p4g.show_network_by_modes(mnet=mnet)
cf.show()
```

<img src="docs/media/tempe/network_by_mode2.png" width="800" alt="Central Tempe with green road links and gray points of interest"><br/>

<a name="contributing"></a>

## Call for Contributions

See the [contributing guide](CONTRIBUTING.md) for reporting bugs, suggesting improvements, and submitting changes to Plot4GMNS.

## Contributors

[@PraiseC](https://github.com/PariseC)

[@xyluo25](https://github.com/xyluo25)

## How to Cite

Cite Plot4GMNS as software and include the version you used.

```bibtex
@misc{plot4gmns,
  author = {Chen, Junhua and Cui, Zanyang and Luo, Xiangyong},
  title = {{Plot4GMNS}},
  howpublished = {Computer software, version 0.1.4},
  url = {https://github.com/xyluo25/plot4gmns}
}
```
