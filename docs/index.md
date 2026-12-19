# photracs documentation

photracs is the camera and lens catalogue built on the framework cyrodracs.
This site holds what belongs to the application only: its specifications
and how to run it. The framework, its concepts and the Administrator and
Developer Guides are documented in the framework docs (`cyrodracs_docs`),
which use photracs as their example application throughout.

| Repository | What |
|---|---|
| `photracs` | the application backend (entities, A migration scripts, tools, the full gate, `dev-app.sh`) |
| `photracs_frontend` | the thin web app on the framework's frontend library |
| `photracs_tests_ui` | the UI tests and their snapshot database |
| `photracs_docs` | this documentation |

```{toctree}
:caption: Guide
:maxdepth: 2

running
```

## Specifications

The application's specs, one line per spec, generated from their front
matter. Spec references resolve across both sites with the same text: a
bare `L8.1` or `lenses.md L8` links to wherever that spec lives. The roadmap
(`specifications.md`) and the framework's specs are on the framework site.

```{spec-index}
```

```{toctree}
:caption: Specifications (internal)
:maxdepth: 2

specs/areas/configuration-model
```
