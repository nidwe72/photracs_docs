#!/usr/bin/env bash
# side: app
# photracs docs — local build helper. The tools are those of the sibling
# repo cyrodracs_docs (one tool set for both sites): its .venv, its PlantUML
# jar, its Sphinx extensions (docs/conf.py). Neither site builds without the
# other.
#   ./build.sh setup   set up the tools in ../cyrodracs_docs (its build.sh setup)
#   ./build.sh build   strict HTML build (warnings are errors) into docs/_build/html
#   ./build.sh serve   live-reload server on http://127.0.0.1:8001
#   ./build.sh check [--strict]   spec references of both sites and the code
#                      repos must resolve (the sibling's tools/check_refs.py: one
#                      index over cyrodracs_docs and photracs_docs), and this
#                      site's guide pages must match the code (the sibling's
#                      tools/check_drift.py --site docs; STALE pages are listed,
#                      with --strict they fail)
#   ./build.sh verified PAGE   after re-checking PAGE against the code: set its
#                      'verified' commits to the repos' current HEAD
#   ./build.sh clean   remove build output
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"

# --- workspace (cyrodracs_docs dev/howtos.md, "Find the workspace from a script or test")
find_workspace() {
  if [ -n "${CYRODRACS_WORKSPACE:-}" ]; then
    (CDPATH= cd -- "$CYRODRACS_WORKSPACE" && pwd) && return
    echo "build.sh: CYRODRACS_WORKSPACE=$CYRODRACS_WORKSPACE is not a folder" >&2; return 1
  fi
  local d="$PWD"
  while [ "$d" != / ]; do
    [ -d "$d/cyrodracs_db" ] && { echo "$d"; return 0; }
    d="$(dirname "$d")"
  done
  echo "build.sh: workspace not found (no cyrodracs_db/ above $PWD; set CYRODRACS_WORKSPACE)" >&2; return 1
}

WS="$(find_workspace)" || exit 2
TOOLS="$WS/cyrodracs_docs"
[ -x "$TOOLS/build.sh" ] || { echo "build.sh: $TOOLS not found; clone cyrodracs_docs next to photracs_docs" >&2; exit 2; }
VENV="$TOOLS/.venv"
JAR="$TOOLS/tools/plantuml.jar"
OUT=docs/_build
export CYRODRACS_WORKSPACE="$WS"   # conf.py finds the same workspace

need_setup() { [[ -x $VENV/bin/sphinx-build && -f $JAR ]] || { echo "Run ./build.sh setup first (sets up ../cyrodracs_docs)." >&2; exit 1; }; }

case "${1:-build}" in
  setup)
    "$TOOLS/build.sh" setup
    ;;
  build)
    need_setup
    # -E: full re-read, so cross-spec links never go stale between builds.
    "$VENV/bin/sphinx-build" -E -W --keep-going -q -b html docs "$OUT/html"
    echo "Built: $OUT/html/index.html"
    ;;
  serve)
    need_setup
    # links to the sibling site cyrodracs_docs go to its serve URL (:8000)
    CYRODRACS_DOCS_SERVE=1 "$VENV/bin/sphinx-autobuild" -q docs "$OUT/html" --host 127.0.0.1 --port 8001
    ;;
  check)
    need_setup
    case "${2:-}" in ""|--strict) ;; *) echo "usage: $0 check [--strict]" >&2; exit 2 ;; esac
    rc=0
    "$VENV/bin/python" "$TOOLS/tools/check_refs.py" || rc=1
    "$VENV/bin/python" "$TOOLS/tools/check_drift.py" --site docs ${2:-} || rc=1
    exit $rc
    ;;
  verified)
    need_setup
    [[ -n "${2:-}" ]] || { echo "usage: $0 verified <page, e.g. running>" >&2; exit 2; }
    "$VENV/bin/python" "$TOOLS/tools/check_drift.py" --site docs --verified "$2"
    ;;
  clean)
    rm -rf "$OUT"
    ;;
  *)
    echo "usage: $0 {setup|build|serve|check [--strict]|verified PAGE|clean}" >&2; exit 2 ;;
esac
