Choose a plot
=============

The examples reuse ``network``, ``output_dir``, and ``p4g`` from the
:doc:`Tempe quickstart <quickstart>`. Plot4GMNS titles new figures and saves
PNGs in a ``p4g_fig_results`` subdirectory by default.

Network layers
--------------

The layer functions draw the geometry from an individual CSV.

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Layer
     - Function
   * - Nodes and road links
     - :func:`plot4gmns.show_gmns_nodes` and :func:`plot4gmns.show_gmns_links`
   * - Points of interest and zones
     - :func:`plot4gmns.show_gmns_poi` and :func:`plot4gmns.show_gmns_zones`
   * - Locations and other geometries
     - :func:`plot4gmns.show_gmns_location` and :func:`plot4gmns.show_gmns_geometries`
   * - Lanes and intersection movements
     - :func:`plot4gmns.show_gmns_lanes` and :func:`plot4gmns.show_gmns_movements`

Filters
-------

.. code-block:: python

   p4g.show_network_by_modes(network, modes=["auto"], output_dir=output_dir)
   p4g.show_network_by_node_types(
       network, ctrl_type=["signal"], output_dir=output_dir
   )
   p4g.show_network_by_link_length(
       network, min_length=10, max_length=50, output_dir=output_dir
   )

Use the values in the CSV for mode, control-type, and road-type filters.
:func:`plot4gmns.show_network_by_link_types` uses ``facility_type``
when present and falls back to ``link_type``. Use
:func:`plot4gmns.show_network_by_link_lanes` and
:func:`plot4gmns.show_network_by_link_free_speed` for numeric ranges.
:func:`plot4gmns.show_network_by_poi_types` filters
``building``, ``amenity``, and ``leisure``.

Distributions and demand
------------------------

- **Link widths** encode the value in the
  :func:`lane-count <plot4gmns.show_network_by_link_lane_distribution>`,
  :func:`free-speed <plot4gmns.show_network_by_link_free_speed_distribution>`,
  and :func:`capacity <plot4gmns.show_network_by_link_capacity_distribution>`
  distributions. These plots use finite, non-negative values.
- **POI colors** encode per-POI
  :func:`production <plot4gmns.show_network_by_poi_production_distribution>`
  or :func:`attraction <plot4gmns.show_network_by_poi_attraction_distribution>`.
- **Demand cells** encode trip volumes by zone in the
  :func:`plot4gmns.show_network_demand_matrix_heatmap`. The
  :func:`plot4gmns.show_network_by_demand_OD` flow map uses demand geometry.

Combine and export layers
-------------------------

Set ``isSave2png=False`` to choose your own filename. Pass an existing figure
as ``fig_obj`` to add a layer while keeping its title.

.. code-block:: python

   network.style.link_style.linecolor = "#526D82"
   network.style.node_style.size = 4
   fig = p4g.show_gmns_links(network, isSave2png=False)

   if fig is not None:
       fig.axes[0].set_title("Tempe intersections and road links")
       p4g.show_gmns_nodes(network, fig_obj=fig, isSave2png=False)
       fig.savefig(output_dir / "tempe_nodes_and_links.png", dpi=200)

The demand matrix function returns ``matplotlib.pyplot``. Call
``gcf()`` on that result to get its figure for a custom export.
