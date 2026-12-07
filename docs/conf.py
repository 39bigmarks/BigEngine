import os
import sys

sys.path.insert(0, os.path.abspath("_ext"))

project = "BigEngine"
copyright = '2026, 39bigmarks'
author = "bigmark"

version = '0.1.0'

extensions = [
    "myst_parser",
    "bigslexer",
]
myst_heading_anchors = 3
html_theme = 'sphinx_rtd_theme'