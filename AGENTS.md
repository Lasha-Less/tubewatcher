# TubeWatcher Working Rules

TubeWatcher is a local Windows companion to AudioScribe. It monitors one YouTube channel, downloads eligible uploads and completed livestreams through the installed AudioScribe CLI, and saves matching title/description JSON. The CLI and Tkinter/ttk desktop app share one workflow. Alert channels remain subject to the framework's feasibility and release-scope checks.

## Project Framework

- [Project brief](docs/PROJECT_BRIEF.md): scope and acceptance criteria.
- [Repository setup](docs/REPOSITORY_SETUP.md): layout, public GitHub repository, MIT license for TubeWatcher's own source, and branch/check conventions.
- [Development workflow](docs/DEVELOPMENT_WORKFLOW.md): Solo Agile Cycle, conversations, and handoffs.
- [Engineering guidelines](docs/ENGINEERING_GUIDELINES.md): full coding, security, reliability, and review standard.
- [Architecture](docs/ARCHITECTURE.md): components, integrations, saved progress, retries, and diagrams.

Read the relevant framework sections before changing behavior. Raise substantive contradictions or new architectural decisions for approval; do not silently resolve them.

The reference to `Coding_guidelines_1.docx` in the engineering guidelines is historical attribution only. That external document is not required by Codex or the development workflow; use the repository's framework documents.

## Slice Workflow and Git

- Follow the approved slice scope and acceptance criteria.
- Use the Solo Agile Cycle: IDE → DES → IMP → TES → INT → REV. Give each slice one verifiable outcome; scale design and review to the change.
- Name slice conversations `C<cycle>.SL<slice>.<stage>: <short title>`. Omit the slice for cycle-wide work. Keep brief stage follow-ups in the current conversation. For a new conversation, provide the exact title and a handoff with decisions, current state, next task, and acceptance criteria.
- Keep `main` runnable and use a short-lived feature branch per slice. Use pull requests when a written review record is useful.
- Do not commit, push, merge, or perform destructive operations without explicit approval.
- Keep TubeWatcher and AudioScribe independently developed and released, with separate projects and environments. Integrate through the installed CLI; do not change AudioScribe as part of a TubeWatcher slice.

## Engineering and Verification

- Keep changes small, focused, readable, secure, and maintainable.
- Apply KISS, YAGNI, DRY, least surprise, and the SOLID design questions. Use descriptive names, focused functions, visible side effects, and type hints on shared interfaces and integration boundaries. Share common workflow rules without forcing unrelated rules into one abstraction.
- Provide brief, human-readable docstrings for every module, package, class, function, and method, including private helpers.
- Avoid unnecessary abstractions and dependencies. Review new dependencies for license, known vulnerabilities, and maintenance; record reproducible versions and update deliberately.
- Keep I/O details behind small, purposeful boundaries. Use one state writer, atomic state replacement, persisted retry counts/timing, verified output reuse, and independent download, JSON, and alert failures as specified in the architecture. Preserve valid saved data or provide a deliberate migration; surface unreadable state before overwriting it.
- Add or update independent behavioral tests for changed behavior and regressions. Use representative responses, simulated CLI results, temporary folders, and a controllable clock. Verify changed Windows-dependent integrations on Windows.
- Run relevant checks and report actual results. Run Ruff and unittest locally before merging; share their configuration and commands in the repository. Add Windows CI once application code exists. Formatting, pre-commit hooks, static type checking, and dependency scanning become requirements only when adopted with documented scope.
- When architecture changes are approved, update the architecture text and diagrams and affected framework/setup documentation in the same change. Keep documentation synchronized with behavior.

## Security and Public Repository Precautions

- Validate Settings, API responses, CLI results, alert-provider data, and persisted JSON at trust boundaries. Use the JSON library, preserve valid Unicode, and allowlist fixed choices.
- Build watch URLs from validated video IDs. Launch a trusted executable or Python entry point with separate arguments and the shell disabled, avoiding Windows batch parsing. Verify that a returned video path resolves to an existing file inside the configured output directory before writing adjacent metadata.
- Apply least privilege. Load secrets at runtime from a suitable local credential store or environment configuration. Commit only non-sensitive defaults and placeholder examples.
- Protect credentials, cookies, local settings, local state, generated media/metadata, and personal information. Keep sensitive data out of source, tests, documentation, logs, and diagnostics. Review files for public exposure before proposing Git operations; `.gitignore` is not a substitute for that review.
- Fail safely when security checks fail. Show actionable, sanitized errors without secrets, personal data, raw payloads, or internal stack traces; let unexpected development errors surface for investigation.
- If a credential is exposed, arrange prompt revocation or rotation and assess history remediation. Obtain explicit approval before destructive repository operations.

## Reporting and Task Completion

End every assignment with a clearly identifiable section headed:

## REPORT

The report must be concise, factual, structured, and human-readable. Include the following information where applicable:

- **Summary:** What was accomplished or discovered.
- **Changes:** Files created, modified, or deleted, with a brief explanation.
- **Verification:** Checks and tests performed, including their actual results.
- **Git status:** Current branch, working tree status, commit hash, and push or merge status.
- **Issues and deviations:** Blockers, failures, limitations, assumptions, and decisions made without explicit approval.
- **Outstanding work:** Anything incomplete or requiring further action.

Explicitly distinguish completed work from proposed or pending work. Never claim that a check passed if it was not performed.

For inspection-only assignments, report findings and confirm whether any files or repository state were changed.

Scale the report to the complexity of the assignment. Avoid unnecessary repetition, raw logs, and excessive technical detail.

The REPORT section must be the final section of the response.
