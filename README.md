# TubeWatcher

TubeWatcher is a local Windows companion to AudioScribe, intended to monitor one
YouTube channel and arrange downloads and matching title/description JSON for new
uploads and completed livestreams.

## Current status

Implemented: a minimal Python package, a startup confirmation, unittest smoke
tests, and shared Ruff configuration. There are no runtime dependencies.

Planned: monitoring, AudioScribe CLI integration, settings loading, saved progress,
metadata writes, a Tkinter/ttk desktop interface, and independently configurable
alerts. Email and phone push remain subject to feasibility and release-scope
review. These features are not implemented.

## Local development

Use Windows and Python **3.14.x**. The initial environment was verified with
CPython 3.14.5 and pip 26.0.1; Python 3.15 and other minor series are excluded by
the package metadata.

From the repository root in PowerShell, create a virtual environment if one does
not already exist:

```powershell
py -3.14 -m venv .venv
```

Use the existing `.venv` when it is already present. Install the package in
editable mode with its development extra:

```powershell
.\.venv\Scripts\python.exe -m pip install --editable ".[dev]"
```

All commands below use the project interpreter explicitly; activation is optional.
With `.venv` activated, the equivalent startup command is `python -m tubewatcher`.

```powershell
.\.venv\Scripts\python.exe -m tubewatcher
.\.venv\Scripts\python.exe -m ruff check .
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Startup prints `TubeWatcher started successfully.` and exits normally.
Tests do not require network access, credentials, or AudioScribe.

`pyproject.toml` pins Ruff 0.17.7 for development checks and setuptools 84.2.1
for isolated builds. These maintained tools support the Python 3.14 baseline;
exact pins keep their versions reproducible. Ruff targets Python 3.14 and enables
only E4, E7, E9, and F. unittest is part of Python's standard library. Review
tooling updates deliberately. No formatter or additional checker is configured.

## Continuous integration

[Windows CI](.github/workflows/ci.yml) runs on a GitHub-hosted Windows runner for
pushes to `main` and pull requests targeting `main`. It sets up Python 3.14,
installs the editable project with its pinned development extra, then runs
`python -m ruff check .`, `python -m unittest discover -s tests -v`, and
`python -m pip check`. The official checkout and setup-python actions are pinned
to immutable commits. The workflow has read-only repository contents permission
and needs no configured credentials or external applications.

The repository setup has been merged into `main`. Windows CI passed on both the
pull request and `main`, including installation on a GitHub-hosted Windows runner,
Ruff, unittest, and dependency consistency checks. A fresh installation on the
user's Windows machine remains unverified.

## Illustrative settings and future integration

[settings.example.json](settings.example.json) illustrates the agreed channel,
check interval, output directory, and alert options. Its field names and sample
values are illustrative, not a finalized settings contract or approved defaults.
No settings file is read or validated yet. It contains no API keys, cookies,
provider credentials, or provider-specific configuration.

Future AudioScribe integration will call the separately installed CLI with a
video URL and output directory. TubeWatcher and AudioScribe retain independent
projects, virtual environments, development, and releases. Launcher configuration
will be documented when that integration is implemented; AudioScribe is not
needed for the current startup or tests.

Keep local settings, state, credentials, cookies, downloaded media, and generated
metadata outside version control. Root `settings.json` and `state.json` are
ignored, as are designated output directories such as `downloads/` and `output/`.
Commit only non-sensitive defaults and placeholder examples.

## Project framework

- [Project brief](docs/PROJECT_BRIEF.md)
- [Repository setup](docs/REPOSITORY_SETUP.md)
- [Development workflow](docs/DEVELOPMENT_WORKFLOW.md)
- [Engineering guidelines](docs/ENGINEERING_GUIDELINES.md)
- [Architecture and diagrams](docs/ARCHITECTURE.md)
- [Daily working instructions](AGENTS.md)

## License

TubeWatcher's own source code is licensed under the [MIT License](LICENSE).
