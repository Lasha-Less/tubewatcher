# TubeWatcher Repository and GitHub Setup

Start with a public GitHub repository named tubewatcher and use main as the default branch. Develop TubeWatcher in its own PyCharm project and Python virtual environment. Configure its connection to the installed AudioScribe CLI so the two projects can be developed and released independently.

The repository URL is <https://github.com/Lasha-Less/tubewatcher.git>. TubeWatcher's own source code uses the MIT license, as recorded in [LICENSE](../LICENSE).

## Initial Repository Layout

- **src/tubewatcher/**  Python application code.

- **tests/**  Automated tests.

- **pyproject.toml**  Python package metadata and project configuration.

- **README.md**  Local setup, usage, and how to configure the AudioScribe CLI.

- **AGENTS.md**  Short instructions for Codex on slice scope, checks to run, and where to find the engineering guidelines.

- **.gitignore**  Exclusions for local settings, credentials, the virtual environment, state, and generated files.

## Branches and Checks

Keep main runnable. Use a short-lived branch per slice, such as feature/sl1-channel-monitoring. Use pull requests when a written review record is useful. Run Ruff and unittest locally before merging. Add a Windows GitHub Actions job for those checks once there is application code to verify.

## Local Settings and Output

Commit example settings with placeholders. Keep YouTube API keys, notification credentials, state.json, downloaded videos, and their metadata files outside version control.
