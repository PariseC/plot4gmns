Troubleshooting
===============

A plotting function is missing
------------------------------

Check the imported version and path. For the current examples, install the
:doc:`checkout <installation>` in the Python environment you are using.

.. code-block:: bash

   python -c "import plot4gmns as p4g; print(p4g.__version__); print(p4g.__file__)"

The requested plot has no usable data
-------------------------------------

- **Bike mode.** The prepared Tempe input uses ``auto``. Use a dataset
  that includes ``bike`` in ``link.csv`` for a bike map.
- **Link capacity.** The bundled Tempe ``capacity`` column is blank.
  Supply numeric capacity values in ``link.csv`` for this distribution.
- **POI production or attraction.** Add the corresponding per-POI column
  to ``poi.csv``.
- **OD flow map.** Supply WKT ``LINESTRING`` geometry for the positive
  volumes in ``demand.csv``. The demand heatmap can use the bundled
  origin, destination, and volume columns.
- **A mode, control type, or layer.** Check the file and field names, the
  layer's load flag, and the values in the loaded table.

See :doc:`the input reference <input-data>` for the fields each view uses.

The export folder is unexpected
-------------------------------

Create the output directory before calling Plot4GMNS and pass its absolute
path as ``output_dir``. Default PNGs and the Kepler.gl HTML map appear in
its ``p4g_fig_results`` subdirectory.
