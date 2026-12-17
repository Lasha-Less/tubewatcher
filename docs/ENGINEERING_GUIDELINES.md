# TubeWatcher Engineering and Coding Guidelines

Use this standard to design, implement, and review TubeWatcher slices. It adapts the principles in Coding_guidelines_1.docx to a local Python application with a command-line interface, a Windows desktop interface, external integrations, and local files. Keep the daily instructions in AGENTS.md short and refer back to this standard and the Architecture & Tech Stack document when a decision needs more context.

## 1 Clean and Readable Code

- **Keep it simple (KISS).** Choose straightforward control flow and data structures that fit the requirement. If several comments are needed to explain what a block does, first improve its names or structure. Use comments to explain the reason for a decision or a non-obvious constraint.

- **Build what is needed now (YAGNI).** Work backward from an acceptance criterion to the smallest working change. Add a feature, dependency, or extension point when a concrete use calls for it. Keep the slice focused and preserve behavior outside it.

- **Make names reveal intent.** Use descriptive names for functions, classes, variables, and modules. Keep functions small and focused at one level of abstraction. Use guard clauses when they make exceptional cases easier to see. Put orchestration and lower-level I/O in clearly named functions.

- **Document every code definition.** Write a brief, human-readable docstring for each module, package, class, function, and method, including private helpers. State its purpose or behavior in plain language. One sentence is enough when it covers the contract. Add details about inputs, return values, side effects, or raised exceptions when callers need them.

- **Follow the principle of least surprise.** Make read functions behave like reads. Name operations that write files, download videos, or send alerts so callers can anticipate the side effects. Follow Python and repository conventions. Use type hints on shared interfaces and integration boundaries so callers can see what data they provide and receive.

### Python example

Guard clauses make error cases visible before the success path. This example extracts a reported path. A separate filesystem check verifies the file before TubeWatcher uses it.

```python
from pathlib import Path

def reported_video_path(ok: bool, file_path: str | None) -> Path:
    """Return the path from a successful AudioScribe download."""
    if not ok:
        raise ValueError("AudioScribe reported a failed download")
    if not file_path:
        raise ValueError("AudioScribe did not report a saved path")
    return Path(file_path)
```

## 2 Maintainable Design and Testing

- **Keep one source of truth (DRY).** Share a rule that must change consistently, such as retry limits or settings validation. Have both interfaces call the same workflow. When similar code represents unrelated rules, keep them separate until there is a concrete reason to share them.

Use SOLID as a set of design questions. Introduce the smallest boundary that makes the code clearer, easier to test, or easier to replace.

- **Single responsibility.** Give a component one clear reason to change. YouTube response parsing and retry policy belong in different places.

- **Open and closed.** Where variation already exists, structure the code so a new alert provider can be added through the notification boundary with little change to the tested workflow.

- **Liskov substitution.** If two implementations share a contract, callers should be able to substitute either with the same expectations about results, errors, and side effects. Apply this to test doubles and real providers as well as subclasses.

- **Interface segregation.** Expose only the operations a caller uses. A notifier only needs the alert data and a way to report delivery success or failure.

- **Dependency inversion.** Have the workflow depend on a small callable or interface for I/O that needs substitution. Keep process arguments, HTTP details, and file formats inside the relevant component.

### Refactoring and tests

Improve touched code in small steps and keep unrelated cleanup visible in the backlog. Add or update tests when behavior changes or a regression needs coverage. Each test should check one behavior and run independently. Prefer behavioral assertions so a refactor usually leaves the tests intact. Tests that assert an implementation detail may need adjustment if that detail changes.

Use representative API responses, simulated CLI results, temporary folders, and a controllable clock. This keeps ordinary tests fast and repeatable. Verify changed integrations on Windows when success depends on the real AudioScribe launcher, filesystem behavior, or a notification provider.

## 3 Secure Coding

- **Validate at each trust boundary.** Treat input from Settings, YouTube, AudioScribe, alert providers, and persisted JSON as external to the workflow. Check required fields, types, supported values, formats, lengths, and ranges as relevant. Allowlist fixed choices and keep valid Unicode in titles and descriptions. Serialize text with the JSON library and handle data according to its destination. [OWASP input validation](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html)

- **Control commands and file paths.** Build the watch URL from a valid YouTube video ID. Launch a trusted AudioScribe executable or Python entry point with separate arguments and the shell disabled. Use a direct launcher that avoids Windows batch parsing. Check that the returned video path resolves to an existing file inside the configured output directory before writing adjacent metadata. [Python subprocess security considerations](https://docs.python.org/3/library/subprocess.html#security-considerations)

- **Apply least privilege.** Run under a normal Windows user account. Give API credentials, notification credentials, and automation jobs only the access they need. Prefer narrowly scoped and short-lived credentials when the provider supports them. Enable access or alert delivery deliberately and review permissions when integrations change.

- **Protect secrets and configuration.** Load secrets at runtime from a suitable local credential store or environment configuration. Commit only non-sensitive defaults and placeholder examples. Keep credentials, cookies, and machine-specific settings out of source, tests, documentation, and diagnostic output. If a credential is committed, revoke or rotate it promptly and assess whether repository history also needs remediation. [GitHub guidance on exposed credentials](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository)

- **Fail safely and explain what happened.** Handle expected failures explicitly, including timeouts, invalid input, and missing configuration. Decline an operation if a required security check fails. Show the failed step and a useful next action. Log sanitized details for diagnosis, such as the video ID and error class. Keep credentials, personal data, raw payloads, and internal stack traces out of user-facing errors. During development, let unexpected errors surface so they can be investigated. [OWASP logging guidance](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)

## 4 Reliability and Engineering Tooling

The reliability rules below add project-specific detail to the general guideline. Use the timing and behavior agreed in Architecture & Tech Stack.

- **Make completed work recoverable.** Persist progress and retry counts by video ID. Use one writer and replace state.json atomically. Before retrying after an interruption, check whether a verified output already exists. Retry a failed JSON write independently of a successful download. This reduces duplicate downloads and helps the app resume at the correct step.

- **Bound retries and external calls.** Use timeouts appropriate to the operation. Separate an unavailable replay from a failed download attempt and preserve the agreed retry limit for actual attempts. Keep failures for each alert channel independent. These boundaries prevent one waiting replay or failed provider from consuming retry attempts or blocking unrelated work.

- **Keep saved data readable across changes.** When changing the shape of stored settings or state, test that a previous valid file still loads or has a deliberate migration path. Surface unreadable state before overwriting it. This preserves first-run and deduplication history across upgrades.

### Checks and dependencies

- **Agreed starting checks.** Run Ruff and unittest locally before merging. Share the Ruff configuration and the check commands in the repository. Add the Windows CI job once there is application code to verify. A shared formatter configuration is useful when formatting is added to the routine. Pre-commit hooks are an optional way to run the same checks earlier.

- **Dependency hygiene.** Keep dependencies purposeful. Prefer maintained, reviewed libraries for security-sensitive functions. Review new dependencies for license, known vulnerabilities, and maintenance. Record reproducible versions for development and release environments and update them deliberately.

- **Additional automation.** Evaluate a static type checker and automatic dependency scanning as separate additions to the initial workflow. Type checking can catch contract mismatches and scanning can flag known dependency issues. Adopt each with a documented scope and a way to act on its findings.

Use relevant language and framework security guidance, including OWASP or CERT where it covers the actual boundary being implemented. The general engineering principles here build on [NCSC secure development guidance](https://www.ncsc.gov.uk/collection/developers-collection/principles).

## 5 Scope and Review Checklist

The following adaptations preserve the intent of the source guideline while matching TubeWatcher’s current design and solo development workflow.

- **Web, database, and service controls.** HTML escaping, SQL parameterization, and service-to-service controls apply when those boundaries exist. The current design uses a local desktop UI, JSON files, and outbound integrations. Apply output handling to the boundaries in use now, especially files, logs, and subprocess arguments.

- **Organizational access roles.** Separate deployment, administrator, and read-only roles when a shared service or team introduces those responsibilities. A local solo application can apply least privilege through its Windows account, repository permissions, and provider credentials.

- **Absolute rules and examples.** Use concise comments when a real constraint needs explanation. Treat pure refactoring without test edits as a goal for behavioral tests. Use Python examples and Python tooling for this repository. These adaptations keep the principles useful when the implementation or language differs.

- **History rewriting and extra checks.** Respond to exposed credentials first. Evaluate history cleanup based on the remaining risk and coordination needed. Extra CI checks become merge requirements when the project has adopted them and documented how to use them.

### Before merging a change

- Names reveal intent, responsibilities are clear, and side effects are apparent. Every module, package, class, function, and method has a brief docstring.

- Shared rules have one home. Any new abstraction or dependency solves a concrete problem.

- Relevant behavior and failure cases are covered. Ruff, unittest, and any adopted checks pass.

- Changed external data is validated. Paths, command arguments, and saved data are handled safely.

- Secrets are absent from the diff and diagnostics. Any new permissions are narrowly scoped.

- Relevant retry, restart, and duplicate cases behave as intended. Document user-visible setup changes.
