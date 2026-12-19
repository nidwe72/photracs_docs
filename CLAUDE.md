# photracs_docs

Documentation of the photo app photracs (application backend `../photracs`,
web app `../photracs_frontend`, UI tests `../photracs_tests_ui`, DBs
`../cyrodracs_db`). The framework docs are `../cyrodracs_docs`.

- **One tool set:** this repo has no docs tools of its own. `docs/conf.py`
  loads the Sphinx extensions from `../cyrodracs_docs/docs/_ext`; `build.sh`
  (`setup|build|serve|check [--strict]|verified PAGE|clean`) uses `../cyrodracs_docs/.venv` and its PlantUML
  jar; `!include style.iuml` finds `../cyrodracs_docs/docs/diagrams/style.iuml`.
  Change tools there, never copy them here.
- **All rules of `../cyrodracs_docs/CLAUDE.md` apply here too:** spec file
  names and IDs never change, front matter of specs and guide pages, the
  Done rule, notation, "check, don't sync". Spec areas are the framework's
  (`AREAS` in `specstatus.py`); an area page here lists only this site's specs.
- Specs of the application (`lenses.md`, prefix L; `domainEntities.md`,
  prefix D) live in `docs/specs/` here since repo split F3 (history before:
  `git -C ../cyrodracs_docs log -- docs/specs/<file>`); the roadmap
  `specifications.md` and the framework specs stay in `../cyrodracs_docs`.
  The class diagram of `photracs.model` is `docs/diagrams/domain-entities.puml`
  (shown on `domainEntities.md`); update it with the model.
- **One spec index over both sites** (repo split F2): references resolve and
  link across with unchanged text; `./build.sh check` runs the sibling's
  `tools/check_refs.py` (both spec folders and all code repos). A spec file
  name or prefix used on both sites fails build and check.
- **Guide page** `docs/running.md` ("Running photracs", repo split F4):
  the application's commands for daily work; the framework guides in
  `../cyrodracs_docs` keep photracs as their example. Its `covers:` /
  `verified:` front matter is checked by the sibling's drift check per site
  (`./build.sh check` runs `check_drift.py --site docs`; Done rule:
  re-read, then `./build.sh verified running`).
- `./build.sh build` and `./build.sh check --strict` must pass; the full gate
  (`../photracs/tools/gate.sh`) builds and checks both sites.
- Commit and push only when the user says so.

Workspace overview: `../CLAUDE.md`.
