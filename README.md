# photracs_docs

Documentation of photracs, the camera and lens catalogue on the framework
cyrodracs: the application's development specifications and how to run it.
Sphinx + MyST (Markdown) + Furo, built locally only.

The framework's documentation, its guides and the shared docs tools are in
the sibling repo [cyrodracs_docs](https://github.com/nidwe72/cyrodracs_docs).
This site has no tools of its own: `docs/conf.py` loads the Sphinx extensions
from `../cyrodracs_docs/docs/_ext`, `build.sh` uses that repo's `.venv` and
PlantUML jar, and diagrams include its `style.iuml`. Neither site builds
without the other.

## Usage

```bash
./build.sh setup   # once: sets up the tools in ../cyrodracs_docs
./build.sh build   # strict HTML build -> docs/_build/html/index.html
./build.sh serve   # live reload on http://127.0.0.1:8001 (the framework site uses 8000)
./build.sh check   # spec references of both sites and the code repos resolve,
                   # and the guide page matches the code (drift check, --strict: STALE fails)
./build.sh verified running   # after re-reading the page against the code
./build.sh clean
```

The workspace (the folder holding all repos and `cyrodracs_db/`) is found as
in every script of the project: `$CYRODRACS_WORKSPACE`, else the first folder
above this one that holds `cyrodracs_db/`.

## Spec references across the sites

Both sites share one spec index: spec file names and ID prefixes are unique
over both, so `lenses.md L8` or a bare `G7.8` resolves wherever the spec
lives and links to the other site's built HTML (or, under `serve`, to its
serve URL). Build both sites for the links to work in the browser. The spec
index on the start page ends with a pointer line to the framework's specs.

## Layout

| Path | Content |
|---|---|
| `docs/index.md` | Start page |
| `docs/specs/` | The application's specs: `lenses.md` (L), `domainEntities.md` (D) |
| `docs/specs/areas/` | Area pages of the application's specs (same areas as the framework site) |
| `docs/diagrams/` | `domain-entities.puml`, the class diagram of `photracs.model` (shown on `domainEntities.md`; `style.iuml` comes from the sibling) |
| `docs/conf.py` | Sphinx configuration on the sibling's extensions |

## Related repositories

`photracs` (application backend), `photracs_frontend` (web app),
`photracs_tests_ui` (UI tests), and the framework: `cyrodracs`,
`cyrodracs_frontend`, `cyrodracs_docs`.

## History

New repository of the repo split (phase F1, 2026-12-19); no imported
history. The application's specs `lenses.md` and `domainEntities.md` and the
diagram `domain-entities.puml` were copied here from `cyrodracs_docs` in
phase F3 (from its commit 04d2a34; their earlier history is there:
`git -C ../cyrodracs_docs log -- docs/specs/lenses.md`) and deleted there in
the next commit of `cyrodracs_docs`.
