"""Sphinx configuration for the photracs documentation (the photo app).

One tool set for both docs sites (plan-ef section 6): the extensions, the
static files, the PlantUML jar and the diagram style come from the sibling
repo cyrodracs_docs; this site has none of its own. The workspace is found
as everywhere else ($CYRODRACS_WORKSPACE, else the first folder above this
one holding cyrodracs_db/; cyrodracs_docs dev/howtos.md, "Find the workspace
from a script or test").
"""
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _workspace() -> Path:
    env = os.environ.get("CYRODRACS_WORKSPACE")
    if env:
        if not Path(env).is_dir():
            sys.exit(f"conf.py: CYRODRACS_WORKSPACE={env} is not a folder")
        return Path(env).resolve()
    for d in HERE.parents:
        if (d / "cyrodracs_db").is_dir():
            return d
    sys.exit("conf.py: workspace not found (no cyrodracs_db/ above this folder; set CYRODRACS_WORKSPACE)")


TOOLS = _workspace() / "cyrodracs_docs"  # the framework docs repo: tools of both sites
if not (TOOLS / "docs" / "_ext" / "specids.py").is_file():
    sys.exit(f"conf.py: the docs tools are missing: {TOOLS}/docs/_ext (clone cyrodracs_docs next to photracs_docs)")
sys.path.insert(0, str(TOOLS / "docs" / "_ext"))

project = "photracs"
author = "photracs"
language = "en"

extensions = [
    "myst_parser",
    "sphinxcontrib.plantuml",
    # from cyrodracs_docs/docs/_ext (see there)
    "specstatus",  # spec front matter, generated index
    "specrefs",  # spec ID anchors + auto-links
    "guidemeta",  # covers/verified front matter of guide pages
    "reference",  # reference tables generated from the code
    "configmap",  # diagram of the real configuration (reads appConfig.db)
    "notation", "knownissue",  # typed names {cls} {cfg} {rec} {ui}
]

source_suffix = {".md": "markdown"}
root_doc = "index"
exclude_patterns = ["_build", "diagrams/*.iuml"]

# --- MyST (as in cyrodracs_docs) ----------------------------------------------
myst_enable_extensions = [
    "colon_fence",
    "deflist",
    "attrs_inline",
]
myst_heading_anchors = 4
highlight_language = "text"
suppress_warnings = ["misc.highlighting_failure"]

# --- PlantUML: the sibling's jar; !include style.iuml finds the sibling's style
plantuml = (f"java -Djava.awt.headless=true "
            f"-Dplantuml.include.path={TOOLS / 'docs' / 'diagrams'} "
            f"-jar {TOOLS / 'tools' / 'plantuml.jar'}")
plantuml_output_format = "svg_img"

# --- HTML / Furo: static files (diagram zoom, notation) from the sibling ------
html_theme = "furo"
html_title = "photracs docs"
html_static_path = [str(TOOLS / "docs" / "_static")]
html_js_files = ["diagram-zoom.js"]
html_css_files = ["diagram-zoom.css"]


def setup(app):
    from pygments.lexers.templates import HandlebarsLexer
    app.add_lexer("mustache", HandlebarsLexer)


import codefacts  # noqa: E402  (cyrodracs_docs/docs/_ext, on the path above)

cyrodracs_workspace = str(codefacts.find_workspace(HERE))
cyrodracs_config_db = str(Path(cyrodracs_workspace) / "cyrodracs_db" / "appConfig.db")  # read-only
cyrodracs_leftover_config = ["DataForm:testForm", "DataForm:testForm2"]

# The other docs site (repo split F2): the framework's specs and the roadmap
# live in cyrodracs_docs. References to them resolve with the same text and
# link to its built HTML (or to its serve URL under ./build.sh serve); the
# spec index ends with a pointer line to its specs.
specrefs_sibling = {
    "name": "cyrodracs_docs",
    "title": "cyrodracs docs",
    "label": "Framework specs",
    "root": str(TOOLS),
    "serve_url": "http://127.0.0.1:8000",  # cyrodracs_docs/build.sh serve
    "index": "specs/specifications.html",
}
