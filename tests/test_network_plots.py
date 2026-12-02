import matplotlib
import pandas as pd
import pytest
from matplotlib import pyplot as plt
from matplotlib.colors import to_rgba

import plot4gmns as pg

matplotlib.use("Agg")


@pytest.fixture(autouse=True)
def close_figures():
    yield
    plt.close("all")


@pytest.fixture
def link_network(tmp_path):
    links = pd.DataFrame(
        {
            "from_node_id": [1, 2, 3, 4],
            "to_node_id": [2, 3, 4, 5],
            "geometry": [f"LINESTRING ({x} 0, {x + 1} 0)" for x in range(4)],
            "allowed_uses": ["auto", "auto; bike", None, "bikeway"],
        }
    )
    links.to_csv(tmp_path / "link.csv", index=False)
    return pg.generate_multi_network_from_csv(tmp_path)


@pytest.mark.parametrize(
    ("column", "plot"),
    [
        ("lanes", pg.show_network_by_link_lane_distribution),
        ("capacity", pg.show_network_by_link_capacity_distribution),
        ("free_speed", pg.show_network_by_link_free_speed_distribution),
    ],
)
def test_link_distribution_keeps_values_aligned_with_geometries(
    link_network, column, plot, capsys
):
    link_network.link.value[column] = ["6", None, "invalid", "2"]

    figure = plot(link_network, isSave2png=False)

    assert figure is not None
    collection = figure.axes[0].collections[0]
    assert [segment[0, 0] for segment in collection.get_segments()] == [0, 3]
    assert list(collection.get_linewidths()) == [5, 2]
    assert f"'{column}' distribution omits 2 of 4 links" in capsys.readouterr().out
    figure.canvas.draw()


def test_link_capacity_reports_missing_values_and_accepts_zero(link_network, capsys):
    plot_capacity = pg.show_network_by_link_capacity_distribution

    assert plot_capacity(link_network, isSave2png=False) is None
    assert "link.csv needs a 'capacity' column" in capsys.readouterr().out

    link_network.link.value["capacity"] = [None, float("inf"), -1, "invalid"]
    assert plot_capacity(link_network, isSave2png=False) is None
    assert (
        "link.csv has no finite, non-negative 'capacity' values"
        in capsys.readouterr().out
    )

    link_network.link.value["capacity"] = 0
    figure = plot_capacity(link_network, isSave2png=False)
    assert figure is not None
    assert list(figure.axes[0].collections[0].get_linewidths()) == [0.5] * 4


def test_bike_mode_matches_whole_tokens_and_reports_available_modes(
    link_network, capsys
):
    figure = pg.show_network_by_modes(link_network, modes=["bike"], isSave2png=False)

    assert figure is not None
    assert figure.axes[0].get_title() == "Network Links by Travel Mode (bike)"
    segments = figure.axes[0].collections[0].get_segments()
    assert [segment[0, 0] for segment in segments] == [1]
    assert (
        pg.show_network_by_modes(link_network, modes=["walk"], isSave2png=False) is None
    )
    assert (
        "Available modes in 'allowed_uses' are auto, bike, bikeway"
        in capsys.readouterr().out
    )


def test_existing_figure_without_title_gets_a_default_title(link_network):
    figure, ax = plt.subplots()

    result = pg.show_gmns_links(link_network, fig_obj=figure, isSave2png=False)

    assert result is figure
    assert ax.get_title() == "Network Links"


@pytest.mark.parametrize("location", ["left", "figure"])
def test_existing_figure_keeps_its_title(link_network, location):
    figure, ax = plt.subplots()
    title = "London Traffic Network"
    if location == "figure":
        figure.suptitle(title)
    else:
        ax.set_title(title, loc=location)

    result = pg.show_gmns_links(link_network, fig_obj=figure, isSave2png=False)

    assert result is figure
    if location == "figure":
        assert figure.get_suptitle() == title
    else:
        assert ax.get_title(loc=location) == title
    assert ax.get_title() == ""


def test_network_location_plots_csv_coordinates_with_a_title(tmp_path):
    pd.DataFrame({"x_coord": [0.5], "y_coord": [1.5]}).to_csv(
        tmp_path / "location.csv", index=False
    )
    network = pg.generate_multi_network_from_csv(tmp_path)

    figure = pg.show_gmns_location(network, isSave2png=False)

    assert figure is not None
    ax = figure.axes[0]
    assert ax.get_title() == "Network Locations"
    assert ax.collections[0].get_offsets().tolist() == [[0.5, 1.5]]


def test_network_geometry_uses_its_outline_style_and_title(tmp_path):
    pd.DataFrame({"geometry": ["POLYGON ((0 0, 1 0, 1 1, 0 0))"]}).to_csv(
        tmp_path / "geometry.csv", index=False
    )
    network = pg.generate_multi_network_from_csv(tmp_path)

    figure = pg.show_gmns_geometries(network, isSave2png=False)

    assert figure is not None
    ax = figure.axes[0]
    assert ax.get_title() == "Network Geometry"
    assert len(ax.collections[0].get_paths()) == 1


def test_demand_flows_plot_zone_outlines_and_title_without_labels(tmp_path):
    pd.DataFrame({"geometry": ["POLYGON ((0 0, 1 0, 1 1, 0 0))"]}).to_csv(
        tmp_path / "zone.csv", index=False
    )
    demand = pd.DataFrame(
        {
            "o_zone_id": [1],
            "d_zone_id": [2],
            "volume": [5],
            "geometry": ["LINESTRING (0 0, 1 0)"],
        }
    )
    demand.to_csv(tmp_path / "demand.csv", index=False)
    network = pg.generate_multi_network_from_csv(tmp_path)

    figure = pg.show_network_by_demand_OD(network, isSave2png=False)

    assert figure is not None
    ax = figure.axes[0]
    assert ax.get_title() == "Origin-Destination Demand Flows"
    outline, flows = ax.collections
    assert len(outline.get_paths()) == 1
    assert len(flows.get_segments()) == 1


def test_node_types_style_gmns_signal_and_fall_back_for_other_types(tmp_path, capsys):
    (tmp_path / "node.csv").write_text(
        "node_id,ctrl_type,x_coord,y_coord\n1,signal,0,0\n2,stop,1,1\n",
        encoding="utf-8",
    )
    network = pg.generate_multi_network_from_csv(tmp_path)

    figure = pg.show_network_by_node_types(
        network, ctrl_type=["signal", "stop"], isSave2png=False
    )

    assert figure is not None
    signal_nodes, stop_nodes = figure.axes[0].collections
    assert signal_nodes.get_offsets().tolist() == [[0, 0]]
    assert tuple(signal_nodes.get_facecolor()[0]) == to_rgba("red")
    assert stop_nodes.get_offsets().tolist() == [[1, 1]]
    assert tuple(stop_nodes.get_facecolor()[0]) == to_rgba("black")

    assert (
        pg.show_network_by_node_types(network, ["crossing"], isSave2png=False) is None
    )
    assert "Available 'ctrl_type' values are signal, stop" in capsys.readouterr().out
    assert network.node.x_coords == [[0], [1]]


@pytest.mark.parametrize(
    ("column", "plot"),
    [
        ("attraction", pg.show_network_by_poi_attraction_distribution),
        ("production", pg.show_network_by_poi_production_distribution),
    ],
)
def test_poi_distribution_requires_per_poi_values(tmp_path, column, plot, capsys):
    geometries = [f"POLYGON (({x} 0, {x + 1} 0, {x + 1} 1, {x} 0))" for x in range(3)]
    pd.DataFrame({"geometry": geometries}).to_csv(tmp_path / "poi.csv", index=False)
    network = pg.generate_multi_network_from_csv(tmp_path)

    assert plot(network, isSave2png=False) is None
    assert (
        f"poi.csv needs a '{column}' column with per-POI values"
        in capsys.readouterr().out
    )

    network.POI.value[column] = None
    assert plot(network, isSave2png=False) is None
    assert (
        f"poi.csv has no finite, non-negative '{column}' values"
        in capsys.readouterr().out
    )

    network.POI.value[column] = [1, None, 3]
    figure = plot(network, isSave2png=False)

    assert figure is not None
    collection = figure.axes[0].collections[0]
    assert collection.get_array().tolist() == [3, 1]
    assert [path.vertices[0, 0] for path in collection.get_paths()] == [2, 0]
    assert f"'{column}' distribution omits 1 of 3 POIs" in capsys.readouterr().out
