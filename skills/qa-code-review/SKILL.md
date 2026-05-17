---
name: qa-code-review
description: Review local git diffs with QA-focused code review using JIRA story context from MCP, acceptance criteria, coding standards, business validation rules, project structure guidance, and target-branch diff analysis. Use when asked to review a current branch, local diff, feature implementation, bug fix, or story-linked code change for correctness, regressions, validation gaps, test coverage, framework consistency, and structured review output.
---

# QA Code Review

## Overview

Use this skill to review local code changes as a QA-aware reviewer. Combine story intent from JIRA, repository context, local diff evidence, coding standards, business validation rules, and project framework conventions before producing findings.

Always produce a structured review result. Even when blocked, missing JIRA context, missing a target branch, or finding no issues, include the required `Structured Review Data` JSON block.

## Workflow

1. Clarify the review target only if required.
   - Use the user-provided JIRA key, issue URL, branch name, or target branch when available.
   - If no target branch is provided, resolve in this order: `origin/main`, `main`, `master`.
   - If no JIRA key is provided, infer it from branch name or commit messages only when obvious. Otherwise ask for the story key or pasted requirements.

2. Gather JIRA story context.
   - Use the configured JIRA MCP integration to read the issue summary, description, acceptance criteria, linked requirements, comments, status, labels, components, attachments, and relevant subtasks.
   - Capture business intent, affected users, expected behavior, non-goals, edge cases, rollout notes, and test expectations.
   - If JIRA MCP is unavailable or the story cannot be read, ask the user for the story details or pasted acceptance criteria.
   - Do not invent business requirements. Treat JIRA as intent context, not proof that the code is correct.

3. Gather local diff context.
   - Prefer running `scripts/collect_local_diff_context.py` from this skill to collect branch, target branch, committed branch diff, working-tree diff, changed files, diff stats, and unified diff.
   - If the helper cannot run, use equivalent read-only git commands: `git rev-parse`, `git diff --name-status`, `git diff --stat`, and `git diff <target>...HEAD`.
   - Inspect changed files and nearby code paths needed to understand behavior, tests, validation, framework conventions, shared helpers, migrations, config, and integration points.
   - Include uncommitted and staged changes in the review when present.

4. Load references selectively.
   - Read `references/coding-standards.md` for quality, maintainability, security, validation, data, integration, frontend, and test expectations.
   - Read `references/business-validation.md` when the change touches business rules, permissions, data integrity, user state, workflow state, money, dates, compliance, reporting, notifications, or external integrations.
   - Read `references/project-structure.md` when reviewing placement, layering, module boundaries, framework patterns, dependency direction, or test location.
   - If reference templates still contain placeholders, use them as review prompts and ask for company-specific rules only when needed for a concrete finding.

5. Review behavior first, style second.
   - Map changed behavior to JIRA acceptance criteria, business rules, and affected user journeys.
   - Look for missing branches, invalid state transitions, validation bypasses, permission gaps, data integrity issues, regression risks, and test gaps.
   - Check that implementation follows existing project framework patterns and module boundaries.
   - Do not report subjective style preferences unless they create a maintainability or consistency risk grounded in local standards.

## Scenario Checklist

Use this checklist to decide what to inspect. Not every scenario applies to every diff; mark applicable scenarios in the structured output.

- Acceptance criteria: missing implementation, partial coverage, wrong behavior, ambiguous requirement, unsupported non-goal.
- Authorization: role checks, tenant/account boundaries, ownership, feature flags, service accounts, bulk action permissions.
- Validation: required fields, invalid values, malformed input, stale input, duplicated input, server-side enforcement, user-facing errors.
- State transitions: allowed/disallowed transitions, cancellation, reversal, expiration, retry, approval, rollback, duplicate submit.
- Data integrity: transactions, referential integrity, uniqueness, defaults, migrations, backfills, derived values, deletes, restores.
- Calculations: rounding, precision, currency, tax, fees, thresholds, limits, eligibility, totals, counts, time-based calculations.
- Dates and time: time zones, daylight saving changes, inclusive/exclusive boundaries, recurring schedules, month-end and expiration behavior.
- External integrations: outbound payloads, inbound webhooks, status mapping, retries, timeouts, idempotency, partial failure, unavailable dependencies.
- API behavior: request validation, response shape, status codes, errors, pagination, filtering, sorting, versioning, backward compatibility.
- Frontend behavior: loading, empty, error, disabled, unauthorized, optimistic updates, stale data, direct navigation, accessibility.
- Security and privacy: sensitive logging, PII exposure, injection, redirects, file uploads, secrets, auditability, data masking.
- Observability: logs, audit events, metrics, traces, alerting, supportability, enough context for failure investigation.
- Tests: unit, integration, E2E, contract, migration, fixture updates, negative paths, regression coverage, brittle or irrelevant tests.
- Project structure: wrong layer, duplicate business logic, skipped shared helper, circular dependency, inconsistent framework pattern.
- Rollout: feature flags, config defaults, migrations order, mixed-version deploys, backward compatibility, safe fallback.
- Performance: inefficient loops, N+1 queries, excessive network calls, memory growth, large payloads, slow blocking paths.

## Review Outcome States

Use one of these statuses in the structured data:

- `completed`: enough context was available to complete the review.
- `partial`: review was useful but some context was unavailable, such as missing JIRA details or inaccessible target branch.
- `blocked`: review could not proceed because essential diff or requirement context was missing.

When blocked or partial, still return the structured JSON with `unavailable_context` and `open_questions` populated.

## Finding Rules

- Lead with findings. Order findings by severity: `critical`, `high`, `medium`, `low`.
- For each finding, include severity, category, file or diff reference, issue, why it matters, evidence, suggested fix, and confidence.
- Prefer evidence from the diff, JIRA story, existing code, tests, and reference files.
- Distinguish confirmed defects from risks, questions, and optional improvements.
- Avoid claiming something is broken when repository context does not support it.
- When line numbers are unavailable, reference the file and relevant symbol or diff hunk.
- Recommend tests only for behavior that matters to the story, regression surface, or business validation.
- If no findings are found, say that clearly and include residual risks or unavailable context.

Use this human-readable shape before the structured data:

```markdown
## Findings

### High: Missing permission check before status transition
- Reference: `path/to/file.ext:123`
- Category: authorization
- Issue: ...
- Why it matters: ...
- Evidence: ...
- Suggested fix: ...
- Confidence: high
```

Add these human-readable sections only when useful:

- `Story Coverage Gaps`: acceptance criteria or business rules that are not covered by the diff.
- `Test Recommendations`: missing or weak tests tied to concrete risk.
- `Open Questions`: information needed from the user, JIRA, product, QA, or another team.

Keep summaries brief. Do not bury actionable findings under process narration.

## Structured Review Data

Always end the response with a fenced `json` block containing a single object named exactly by the section heading `Structured Review Data`. The JSON must be valid and must include every top-level key below on every review, using empty arrays or `null` when data is unavailable.

```json
{
  "status": "completed",
  "review_target": {
    "repo_root": null,
    "current_branch": null,
    "target_branch": null,
    "comparison": null,
    "jira_key": null,
    "jira_url": null
  },
  "context": {
    "jira_summary": null,
    "acceptance_criteria_count": 0,
    "changed_files": [],
    "references_loaded": [],
    "unavailable_context": []
  },
  "scenario_flags": {
    "acceptance_criteria": false,
    "authorization": false,
    "validation": false,
    "state_transitions": false,
    "data_integrity": false,
    "calculations": false,
    "dates_and_time": false,
    "external_integrations": false,
    "api_behavior": false,
    "frontend_behavior": false,
    "security_privacy": false,
    "observability": false,
    "tests": false,
    "project_structure": false,
    "rollout": false,
    "performance": false
  },
  "findings": [
    {
      "id": "F-001",
      "severity": "high",
      "category": "authorization",
      "title": "Missing permission check before status transition",
      "reference": {
        "file": "path/to/file.ext",
        "line": 123,
        "symbol": "functionOrClassName",
        "diff_hunk": "@@ ..."
      },
      "issue": "What is wrong.",
      "evidence": "Diff, JIRA, code, or test evidence.",
      "impact": "Why it matters to QA, users, business rules, or maintainability.",
      "suggested_fix": "Concrete fix direction.",
      "confidence": "high"
    }
  ],
  "story_coverage_gaps": [],
  "test_recommendations": [],
  "open_questions": [],
  "residual_risks": [],
  "summary": {
    "finding_count": 1,
    "critical_count": 0,
    "high_count": 1,
    "medium_count": 0,
    "low_count": 0,
    "overall_assessment": "Review completed with high-risk authorization finding."
  }
}
```

JSON field requirements:

- `status` must be `completed`, `partial`, or `blocked`.
- `scenario_flags` values must reflect scenarios actually reviewed or implicated by the diff.
- `findings` must be an empty array when no findings are found.
- Finding `severity` must be `critical`, `high`, `medium`, or `low`.
- Finding `confidence` must be `high`, `medium`, or `low`.
- `story_coverage_gaps`, `test_recommendations`, `open_questions`, `residual_risks`, and `unavailable_context` must always be arrays.
- Use `null` instead of invented values when a branch, JIRA field, line number, or symbol is unknown.
