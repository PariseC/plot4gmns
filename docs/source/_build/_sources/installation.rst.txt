Installation
============

The examples use Python 3.10 or later and the datasets in the
`Plot4GMNS repository <https://github.com/xyluo25/plot4gmns>`_. Open a terminal
in the repository root before running the commands.

Create an environment
---------------------

**Windows PowerShell**

.. code-block:: powershell

   python -m venv .venv
   .\.venv\Scripts\Activate.ps1

**macOS or Linux**

.. code-block:: bash

   python3 -m venv .venv
   source .venv/bin/activate

Install and check Plot4GMNS
---------------------------

.. code-block:: bash

   python -m pip install .
   python -c "import plot4gmns as p4g; print(p4g.__version__)"

The version check confirms that Python can import the package in your active
environment. Continue with :doc:`the Tempe quickstart <quickstart>` to create
your first exports.
