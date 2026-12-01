# Build the documentation locally

Run these commands from the repository root in a Python environment. Read the Docs uses Python 3.12.

```sh
python -m pip install -r docs/source/requirements.txt .
python -m sphinx -W -b html docs/source build/readthedocs
python -m http.server 8000 --bind 127.0.0.1 --directory build/readthedocs
```

Open the [local preview](http://127.0.0.1:8000/) to browse the site and use search. The hosted build uses the repository's [Read the Docs configuration](../../.readthedocs.yaml).
