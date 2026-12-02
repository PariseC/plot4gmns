Quickstart with Tempe
=====================

Use the prepared Tempe dataset to export a road map, a demand heatmap, and an
interactive Kepler.gl map. Run this example from the repository root after
:doc:`installing Plot4GMNS <installation>`.

Run the example
---------------

.. code-block:: python

   from pathlib import Path

   import plot4gmns as p4g

   output_dir = Path("build/plot4gmns-quickstart").resolve()
   output_dir.mkdir(parents=True, exist_ok=True)

   network = p4g.generate_multi_network_from_csv(
       "datasets/Tempe", output_dir=output_dir, kepler_map=True
   )
   p4g.show_gmns_links(network, output_dir=output_dir)
   p4g.show_network_demand_matrix_heatmap(network, output_dir=output_dir)

Open the results
----------------

The example writes these files to ``build/plot4gmns-quickstart/p4g_fig_results``.

.. list-table::
   :header-rows: 1
   :widths: 48 52

   * - File
     - What you can see
   * - ``plot4gmns_vis_map.html``
     - Open it in a browser to explore the network and toggle layers.
   * - ``network_links.png``
     - The road links in the Tempe network.
   * - ``network_by_demand_matrix_heatmap.png``
     - Trip volumes between origin zones in rows and destination zones in columns.

.. container:: docs-examples

   .. figure:: ../media/tempe/network_links.png
      :alt: A map of road links in central Tempe.

      Detail of the central Tempe link network.

   .. figure:: ../media/tempe/network_by_demand_matrix_heatmap.png
      :alt: A heatmap showing trip volumes between Tempe zones.

      Demand across the full Tempe dataset.

Run the full tutorial
---------------------

The bundled script also plots intersections, POIs, zones, and filtered road
attributes. Its outputs go to ``build/plot4gmns-tutorial/p4g_fig_results``.

.. code-block:: bash

   python tutorial/plot4gmns_tutorial.py

For your own network, follow :doc:`the input data guide <input-data>`. For a
different view of Tempe, see :doc:`the plot picker <plotting>`.
