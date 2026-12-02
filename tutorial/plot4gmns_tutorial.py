"""Plot the prepared Tempe network and trip demand, step by step.

From the repository root, install the dependencies and run the tutorial.

    python -m pip install -r requirements.txt
    python tutorial/plot4gmns_tutorial.py

The script reads the CSVs in datasets/Tempe. To create those files, follow
tutorial/how_to_prepare_plot4gmns_accepted_data.md.

Open plot4gmns_vis_map.html in the output folder to explore the network.
Try changing max_length from 50 to 100 in Step 3 and run the script again.
"""

import sys
from pathlib import Path

if __name__ == "__main__":
    repo_root = Path(__file__).resolve().parent.parent
    sys.path.insert(0, str(repo_root))  # Use Plot4GMNS from this checkout.

    import matplotlib.pyplot as plt

    import plot4gmns as p4g

    dataset_dir = repo_root / "datasets" / "Tempe"
    output_dir = repo_root / "build" / "plot4gmns-tutorial"
    output_dir.mkdir(parents=True, exist_ok=True)

    # 1. Load the CSVs and save an interactive Kepler.gl map.
    network = p4g.generate_multi_network_from_csv(
        dataset_dir, output_dir=output_dir, kepler_map=True
    )

    # 2. Draw intersections, road links, points of interest, and zones.
    p4g.show_gmns_nodes(network, output_dir=output_dir)
    p4g.show_gmns_links(network, output_dir=output_dir)
    p4g.show_gmns_poi(network, output_dir=output_dir)
    p4g.show_gmns_zones(network, output_dir=output_dir)

    # 3. Filter by travel mode, traffic signals, and road attributes.
    p4g.show_network_by_modes(network, modes=["auto"], output_dir=output_dir)
    p4g.show_network_by_node_types(network, ctrl_type=["signal"], output_dir=output_dir)
    p4g.show_network_by_link_length(
        network, min_length=10, max_length=50, output_dir=output_dir
    )
    p4g.show_network_by_link_lanes(
        network, min_lanes=1, max_lanes=3, output_dir=output_dir
    )
    p4g.show_network_by_link_free_speed(
        network, min_free_speed=10, max_free_speed=40, output_dir=output_dir
    )

    # 4. Compare lane counts and free-flow speeds across the network.
    p4g.show_network_by_link_lane_distribution(network, output_dir=output_dir)
    p4g.show_network_by_link_free_speed_distribution(network, output_dir=output_dir)

    # 5. Highlight apartments and parks.
    p4g.show_network_by_poi_types(
        network, poi_type=["apartments", "park"], output_dir=output_dir
    )

    # 6. Use a heatmap to show trips from each origin zone to each destination.
    p4g.show_network_demand_matrix_heatmap(network, output_dir=output_dir)

    print(f"Plots and the interactive map are in {output_dir / 'p4g_fig_results'}")
    plt.show()
