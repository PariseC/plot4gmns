"""Build the Plot4GMNS documentation with Sphinx."""

from importlib.metadata import version as package_version

project = "Plot4GMNS"
author = "Junhua Chen, Zanyang Cui, and Xiangyong Luo"
copyright = "Plot4GMNS contributors"
release = package_version("plot4gmns")

extensions = ["sphinx.ext.autodoc", "sphinx.ext.napoleon", "sphinx_copybutton"]
autodoc_typehints = "none"

html_title = project
html_theme = "furo"
html_favicon = "_static/network-icon.png"
html_static_path = ["_static"]
html_css_files = ["plot4gmns.css"]
html_theme_options = {
    "light_css_variables": {
        "color-brand-primary": "#08675e",
        "color-brand-content": "#08675e",
    },
    "dark_css_variables": {
        "color-brand-primary": "#6dd8c6",
        "color-brand-content": "#6dd8c6",
    },
}
