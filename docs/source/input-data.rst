Prepare input data
==================

Keep one network's CSV files in the same directory and pass that directory to
:func:`plot4gmns.generate_multi_network_from_csv`. A basic road network uses
``node.csv`` and ``link.csv``. Add other layers as needed for the plots you want.

Files and fields
----------------

.. list-table::
   :header-rows: 1
   :widths: 25 75

   * - File
     - Fields used by the plots
   * - ``node.csv``
     - ``x_coord``, ``y_coord``, and ``node_id`` for link endpoints. Add
       ``ctrl_type`` to filter by intersection control.
   * - ``link.csv``
     - ``from_node_id``, ``to_node_id``, and a WKT ``LINESTRING`` in
       ``geometry``. Add ``allowed_uses`` for travel modes and
       ``facility_type`` or ``link_type`` for road types. The numeric
       filters and distributions use ``length``, ``lanes``, ``free_speed``,
       and ``capacity`` as applicable.
   * - ``poi.csv``
     - WKT ``POLYGON`` or ``MULTIPOLYGON`` in ``geometry``. Use
       ``building``, ``amenity``, and ``leisure`` for type filters, and
       per-POI ``production`` or ``attraction`` for demand distributions.
   * - ``zone.csv``
     - ``zone_id`` and WKT polygons in ``geometry``. The loader also accepts
       a ``boundary`` column for zone geometry.
   * - ``demand.csv``
     - ``o_zone_id``, ``d_zone_id``, and numeric ``volume`` for the heatmap.
       Add WKT ``LINESTRING`` geometry to draw OD flows on a map.
   * - ``location.csv``
     - ``x_coord`` and ``y_coord`` for location points.
   * - ``lane.csv``, ``movement.csv``, ``geometry.csv``
     - WKT polygons in ``geometry`` for the corresponding layers.

Use a consistent coordinate system across layers. For geographic coordinates,
``x_coord`` is longitude and ``y_coord`` is latitude. Use geographic coordinates
for the Kepler.gl map. Match link endpoints to node IDs and demand origin and
destination IDs to zone IDs. Separate travel modes in ``allowed_uses`` with
semicolons.

Start from OpenStreetMap
------------------------

#. Obtain an OpenStreetMap extract for the study area.
#. Use OSM2GMNS to produce ``node.csv``, ``link.csv``, and ``poi.csv``.
#. Use GRID2DEMAND to prepare ``zone.csv`` and estimate trips for ``demand.csv``.
#. Load the folder in Plot4GMNS and run the plots you need.

The `Tempe data preparation guide <https://github.com/xyluo25/plot4gmns/blob/main/tutorial/how_to_prepare_plot4gmns_accepted_data.md>`_
walks through these steps. The `GMNS specification <https://github.com/zephyr-data-specs/GMNS>`_
describes the data model.
