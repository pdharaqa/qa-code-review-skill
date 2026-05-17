# Implement `qa-code-review` Codex Skill

## Summary

Create an installable Codex skill at `~/.codex/skills/qa-code-review` that reviews local git diffs against a target branch using JIRA story context from MCP, bundled reference templates, repository conventions, and QA-focused review heuristics. The skill will produce findings-first code review output with severity, evidence, rationale, and suggested fixes.

## Key Changes

- Scaffold the skill with `skill-creator/scripts/init_skill.py qa-code-review --path ~/.codex/skills --resources scripts,references`.
- Replace the generated `SKILL.md` with a concise workflow covering:
  - Collect JIRA story details through the configured JIRA MCP tool.
  - Determine target branch, defaulting to `origin/main`, then `main`, then `master` if not specified.
  - Inspect local diff, changed files, relevant tests, framework structure, and nearby implementation patterns.
  - Read only relevant bundled reference files before reviewing.
  - Produce actionable findings first, ordered by severity.
- Add reference templates:
  - `references/coding-standards.md` for language, framework, testing, readability, error handling, and maintainability rules.
  - `references/business-validation.md` for company-specific validation rules, domain constraints, permissions, data integrity, and edge cases.
  - `references/project-structure.md` for framework conventions, layering, naming, module boundaries, and test placement.
- Add a helper script:
  - `scripts/collect_local_diff_context.py`
  - Inputs: optional `--target-branch`, optional `--output-json`.
  - Output: current branch, resolved target branch, changed files, stat summary, and unified diff.
  - Behavior: read-only git commands only; fail clearly if not in a git repo or target branch cannot be resolved.
- Add `agents/openai.yaml` UI metadata:
  - `display_name`: `QA Code Review`
  - `short_description`: `Review diffs with story and QA context`
  - `default_prompt`: `Use $qa-code-review to review my current branch against main using the JIRA story key I provide.`

## Review Output Contract

The skill should require this output shape:

- `Findings`: primary section, ordered by severity.
- Each finding includes severity, file/diff reference when available, issue, why it matters, and suggested fix.
- Include `Story Coverage Gaps` only when acceptance criteria or business rules are missing.
- Include `Test Recommendations` only when tests are missing, weak, or risk-driven.
- If no issues are found, say so clearly and list residual risks or unavailable context.

## Test Plan

- Run `quick_validate.py ~/.codex/skills/qa-code-review`.
- Run the helper script in:
  - A non-git directory, expecting a clear failure.
  - A git repo with default branch detection.
  - A git repo with explicit `--target-branch`.
- Manually inspect generated `SKILL.md` to confirm:
  - Frontmatter has only `name` and `description`.
  - Description includes trigger contexts: QA review, JIRA story, local diff, coding standards, business validation.
  - Workflow handles missing JIRA MCP by asking for story details rather than failing silently.
- Smoke-test by invoking `$qa-code-review` in a sample local repo with a JIRA key and target branch.

## Assumptions

- `CODEX_HOME` is unset, so the install path is `~/.codex/skills`.
- Writing to `~/.codex/skills` will require approval because it is outside the current workspace.
- JIRA MCP is expected to be configured by the user/environment; the skill will document the prerequisite and fallback behavior but will not hardcode REST credentials.
- The first version supports local git diffs only, not GitHub PR review.
