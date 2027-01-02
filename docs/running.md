---
covers:
  photracs:
    - pom.xml
    - dev-app.sh
    - tools/gate.sh
    - tools/backup.sh
    - tools/apply-migrations.sh
    - tools/config-diff.sh
    - tools/ensure-framework.sh
    - tools/importer/lens_import.py
  photracs_frontend:
    - pubspec.yaml
    - tools/prepare-build.sh
    - tools/update-lock.sh
    - start-frontend.sh
  photracs_tests_ui:
    - run.sh
    - pom.xml
verified:
  photracs: 469fe5d
  photracs_frontend: 0e4227b
  photracs_tests_ui: 96455d9
---

# Running photracs

photracs runs from four repositories of its own next to the three of the
framework, all in one workspace folder with the databases in
`cyrodracs_db/`. This page lists the commands for daily work on the
application. The framework docs (`cyrodracs_docs`) explain each of them in
detail with photracs as the example: the Administrator Guide, "Setup and
operation", and the Developer Guide, "Testing" and "How-to guides".

| Repository | What you run there |
|---|---|
| `photracs` | `dev-app.sh`, the full gate and the tools in `tools/` |
| `photracs_frontend` | `start-frontend.sh` (hot reload); its `tools/prepare-build.sh` is called by the scripts |
| `photracs_tests_ui` | `run.sh`, the UI tests |
| `photracs_docs` | `build.sh`, this site |

Every script finds the workspace the same way: `$CYRODRACS_WORKSPACE` when
it is set, else the first folder above the script that holds
`cyrodracs_db/`. So they run from any working directory.

## The application for daily use

```bash
photracs/dev-app.sh start     # backend on port 8090, web app on http://localhost:8383
photracs/dev-app.sh status    # what listens on 8090 and 8383; does the backend answer?
photracs/dev-app.sh stop      # stop both
```

`start` stops what runs on the two ports, backs up the development
databases, builds what changed and starts both. The backend jar is built
again when the framework repo `cyrodracs` or the application repo
`photracs` or the installed framework jar changed (the jar holds both;
the framework jar is installed first by `tools/ensure-framework.sh`; an
old `target/` jar holding another framework jar is deleted before the
build, `cyrodracs/tools/app-jar.sh`). It runs from its own copy
`photracs/.cache/dev-backend.jar`, so tests and builds never disturb it;
its log is `photracs/backend.log`. The web app is built from
`photracs_frontend` when the web app, the framework library
`cyrodracs_frontend` or the override file (below) changed.

There is no hot reload: after a code change, run `start` again. For
frontend work with hot reload, `photracs_frontend/start-frontend.sh` runs
the web app in Chrome; it talks to a backend on port 8080.


**Release mode.** While the ignored file `photracs/.cache/t0-run` exists,
its first line names a released framework tag (for example `v0.4.0`) and
`start` builds from releases only: the backend from the committed
`photracs` on that framework release from JitPack (`pom.xml` must name the
tag; the jar must hold exactly the released framework jar), the web app
from the committed `photracs_frontend` on the same library tag, with its
committed `pubspec.lock` enforced. Unfinished framework work in the
working copies then never reaches the daily application. `start` and
`status` print "mode: release mode, v0.4.0"; delete the file to go back,
the next `start` rebuilds both. Details: the framework docs'
Administrator Guide, setup page.

## The framework version rule

photracs uses **one framework version** everywhere: the backend
`photracs/pom.xml`, the web app `photracs_frontend/pubspec.yaml` and the UI
tests `photracs_tests_ui/pom.xml` name the same release `vX.Y.Z` of the
framework (today `v0.10.0`); the gate checks that they agree. What is committed always names that release, so each
repository builds from GitHub alone; for local work two git-ignored
**private switches** make both use the framework folders next to them
instead. A new framework version: the framework's Developer Guide, how-to
"Release a framework version".

### The backend

`photracs/pom.xml` names the framework jar (and, for the tests, the
framework's test support `cyrodracs-test-support`) as JitPack serves them,
built from the tag of the `cyrodracs` repository:

```xml
<cyrodracs.groupId>com.github.nidwe72.cyrodracs</cyrodracs.groupId>
<cyrodracs.version>v0.10.0</cyrodracs.version>
```

with the repository `https://jitpack.io`. For local work the file
`photracs/.mvn/maven.config` switches the build to the jar installed from
`../cyrodracs` (group `sciens`, the version in its `pom.xml`):

```text
-Dcyrodracs.groupId=sciens
-Dcyrodracs.version=0.10.0
```

Maven reads it on every build in `photracs` (`./mvnw`, the IDE).
`tools/ensure-framework.sh` writes it and installs the framework jar when
the framework code changed; `dev-app.sh`, `run.sh` and the gate call it. It
is git-ignored, so a clone of `photracs` alone builds on the release
(`./mvnw package -DskipTests`; the tests need the workspace). Delete it to
try the release locally; the next `ensure-framework.sh` writes it again.
The gate's backend release check builds a copy of `photracs` without the
switch against the framework tag, installed under the release coordinates
into a scratch Maven repository (offline).

The UI tests work the same way: `photracs_tests_ui/pom.xml` names the
framework's UI testkit `cyrodracs-testkit` of the same release, and their
own git-ignored switch `photracs_tests_ui/.mvn/maven.config` (same content,
also written by `photracs/tools/ensure-framework.sh`, which their `run.sh`
calls) makes them use the testkit installed from `../cyrodracs`. The
release check also compiles a copy of the UI tests without that switch on
the released testkit.

### The web app

The web app does not take the framework library from its folder but a
**released version**: `photracs_frontend/pubspec.yaml` names a tag of
`cyrodracs_frontend`:

```yaml
  cyrodracs_frontend:
    git:
      url: https://github.com/nidwe72/cyrodracs_frontend.git
      ref: v0.10.0
```

For local work the file `photracs_frontend/pubspec_overrides.yaml` points
the dependency to the library's working copy `../cyrodracs_frontend`, so
your latest library code is used without a release and without network:

```yaml
dependency_overrides:
  cyrodracs_frontend:
    path: ../cyrodracs_frontend
```

The file is git-ignored and never committed. `tools/prepare-build.sh`
(called by `dev-app.sh`, `run.sh`, `start-frontend.sh` and the gate) writes
it when it is missing and the library folder exists, and says so; an
existing file is never changed. Before `flutter pub get` it copies the
library's committed `pubspec.lock` into the web app, so both resolve the
same package versions.

The web app's own `pubspec.lock` is committed, resolved against the
library tag: a fresh clone builds with a plain `flutter pub get` and gets
exactly the tested package versions, with or without the library folder
next to it. After every build `dev-app.sh`, `run.sh`, `start-frontend.sh`
and the gate call `tools/prepare-build.sh --restore`, which puts the
committed lock back, so `git status` stays clean. After a `flutter pub get`
by hand with the override, run that command yourself before committing.

A library change the web app needs is finished only with a new release:
raise the library's version, tag it, set the new `ref` here, regenerate
the lock with `tools/update-lock.sh`, commit both, and run the gate, whose release check builds the web app against the tag without the
override. The steps are in the framework's Developer Guide, how-to
"Release a framework frontend version".

## Checks

```bash
photracs/tools/gate.sh fast            # during the work, a few minutes
photracs/tools/gate.sh full --strict   # before a commit, about 16 min
photracs_tests_ui/run.sh               # only the UI tests
```

The **full gate** checks the whole workspace. It first runs the
framework's own gate `cyrodracs/tools/gate.sh` in the same mode (the
framework's unit tests, the GraphQL schema snapshot, the Flutter tests of
the library, the framework's demo app and the framework docs) and takes its
results over, then checks the photo app's part: the Spring tests in
`photracs`, the Flutter test of the web app, the release check of both
sides (the framework's shared `cyrodracs/tools/app-release-check.sh`:
photracs and its web app on the framework release, without the switch and
the override), the importer tests, the database scripts and the
configuration drift, the UI tests and the photo app's docs site. Nothing
may pass silently: a missing repository, a suite that ran no test or a
pending database script is red. A suite whose repositories did not change
since its last green run is skipped and named as such (`skipped: unchanged
since <commit>`); `--strict` and `--no-skip` run everything, and `--plan`
shows what would run. After the builds, which run one after another, the
steps run side by side (the UI tests beside the backend tests, the web
app's test and release check, the importer tests and the cheap checks;
the framework gate, with the demo's browser tests, after the UI tests); the summary keeps their fixed order and ends with the time and
start of each step. `--serial` runs them one after another. Only one gate
runs at a time; `dev-app.sh start` refuses while a gate runs and holds the gate lock itself while it builds, so a gate started meanwhile refuses. Its logs are in `photracs/.cache/gate/`, those of
the framework gate in `cyrodracs/.cache/gate/`.

`photracs_tests_ui/run.sh` builds what changed, starts its own backend
(port 8181) and web app (port 8282) on a fresh copy of the snapshot
database `photracs_tests_ui/snapshot/photracs.db`, runs the tests and
prints a short summary; on a failure it names the artifacts folder with a
screenshot and a trace (the folders of the last 3 runs are kept).
`run.sh --help` lists its options, among them `--build-only`, `--no-build`,
`--ports` and `--shard k/n`: the full gate builds once and then runs the UI
tests as two shards at the same time on their own ports and database
copies (about 12 instead of 23 minutes).

## Databases, scripts and backups

The development database is `cyrodracs_db/appConfig.db`; the UI tests and
the backend tests use copies of the snapshot. A change of the database is
a new numbered script (application scripts `A…` in
`photracs/src/main/resources/db/migrations-app/`, framework scripts `V…` in
`cyrodracs`), applied to both databases:

```bash
photracs/tools/apply-migrations.sh cyrodracs_db/appConfig.db --check   # applied and pending scripts
photracs/tools/apply-migrations.sh cyrodracs_db/appConfig.db           # apply the pending ones
photracs/tools/apply-migrations.sh photracs_tests_ui/snapshot/photracs.db
photracs/tools/config-diff.sh          # configuration of the dev DB vs the snapshot
```

The script runs the framework's migration runner with photracs' own
scripts and backs the database up before it changes anything. A script
that was applied is never edited.

A framework script that is newer than the framework release
`photracs/pom.xml` names (the release gap) reaches both databases only in
the release phase. Until then the copies the tests run on get it: the
backend tests apply exactly those scripts to their copy of the snapshot,
and `run.sh` to its copy, since the backend built from the working copies
may need them; the snapshot itself stays as it is. A step of the work
may also apply such scripts to the snapshot ahead of the release (the
development database keeps waiting for the release): the gate then notes
the snapshot's longer ledger and compares the configuration of a copy of
the development database with those scripts applied, never the database
itself.

```bash
photracs/tools/backup.sh              # back up appConfig.db and appConfigBootstrap.db
photracs/tools/backup.sh --prune 5    # and keep only the 5 newest per file
```

Backups go to `cyrodracs_db/backups/`; `--prune` deletes only the
script's own time-stamped backups, never the `…_pre_<script>.db` copies of
the migration runner. `dev-app.sh start` makes a backup each time.

## Lens data

`photracs/tools/importer/lens_import.py <db> [<export folder>]` reads a
delivery of lens data (export files) into a database, phase by phase;
`--dry-run` rolls everything back and `--review <file>` writes the counts
and the review list. Run it on a copy of the database first.
Every delivery is kept in git under `tools/importer/exports/`; those files
and the lens sources in `tools/migrations/` are data and never change. The
importer's tests: `cd photracs/tools/importer/tests && python3 -m unittest`.

## This documentation

```bash
photracs_docs/build.sh build     # strict build into docs/_build/html
photracs_docs/build.sh serve     # live reload on http://127.0.0.1:8001
photracs_docs/build.sh check     # spec references and this site's guide pages
```

The site has no tools of its own: it uses those of `cyrodracs_docs` (run
`cyrodracs_docs/build.sh setup` once). The two sites link to each other's
specifications, so build both.
