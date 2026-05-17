# Coding Standards Reference Template

Use this file for company and project coding standards that should influence QA code review findings. Treat these standards as review prompts, not automatic findings. Report an issue only when the diff creates real risk, violates an explicit local convention, or makes future maintenance materially harder.

## General Quality

- Prefer clear, maintainable code over clever implementation.
- Keep changes scoped to the JIRA story, defect, or technical task being reviewed.
- Follow existing naming, formatting, module, and abstraction patterns in the repository.
- Avoid duplicated business logic when a shared helper, validator, service, or existing pattern already exists.
- Prefer small, cohesive functions and components with clear inputs and outputs.
- Keep comments focused on non-obvious decisions, constraints, business rules, or integration behavior.
- Avoid dead code, unused flags, debug logging, commented-out blocks, and temporary test hooks.

## Architecture And Boundaries

- Keep domain logic out of presentation, routing, serialization, and persistence layers unless local framework patterns explicitly allow it.
- Reuse established service, repository, controller, job, command, middleware, and component boundaries.
- Avoid bypassing shared authorization, validation, transaction, caching, logging, audit, or telemetry layers.
- Keep external integration code isolated behind existing clients, adapters, gateways, or service wrappers.
- Avoid introducing cross-module dependencies that reverse ownership or create circular coupling.
- Confirm new abstractions are justified by current complexity, not speculative reuse.

## Readability And Maintainability

- Prefer direct control flow over deeply nested branches.
- Name variables and functions after business meaning, not implementation mechanics.
- Keep boolean conditions understandable; extract named predicates when the rule is business-important.
- Avoid broad utility functions that mix unrelated concerns.
- Preserve existing public contracts unless the story explicitly requires a breaking change.
- Keep configuration, constants, magic numbers, and feature flags in established project locations.

## Error Handling

- Handle expected failure modes explicitly.
- Preserve useful error context for logs, user feedback, retries, and upstream callers.
- Avoid swallowing errors unless the fallback behavior is intentional and consistent with local patterns.
- Avoid exposing sensitive internal details in user-facing errors.
- Ensure retries, fallbacks, defaults, and partial-success paths do not hide data integrity problems.
- Confirm cleanup, rollback, or compensation happens when multi-step operations fail.
- Verify async errors, background job failures, and integration failures are observable.

## Validation

- Validate inputs at the correct boundary for the framework.
- Reuse existing validators, schemas, request objects, form rules, or domain guards.
- Treat server-side validation as required for business-critical rules, even when UI validation exists.
- Normalize and validate user-controlled values before persistence, authorization checks, calculations, or external calls.
- Check null, empty, boundary, malformed, duplicated, stale, and unauthorized input cases.
- Ensure validation errors are testable and visible to the appropriate caller or user.
- Avoid relying on client-side state, hidden fields, route parameters, or cached values as trusted input.

## Security And Privacy

- Verify protected operations use established authentication and authorization checks.
- Check tenant, account, role, ownership, and feature-flag boundaries where applicable.
- Avoid logging secrets, tokens, PII, payment data, protected health data, or confidential business data.
- Validate file uploads, URLs, redirects, webhooks, callbacks, and dynamic queries carefully.
- Prefer parameterized queries and framework-safe APIs over manual string construction.
- Confirm sensitive data is masked, encrypted, or omitted according to local patterns.

## Data And Persistence

- Keep database writes transactional when multiple related records must change together.
- Preserve idempotency for retries, duplicate events, refreshes, background jobs, and webhook delivery.
- Consider concurrency, stale reads, locking, optimistic updates, and duplicate submissions.
- Check migrations, default values, nullable fields, indexes, uniqueness, and backfill behavior when schema changes.
- Avoid changing persisted semantics without corresponding migration, documentation, and tests.
- Confirm reads and writes use the same source of truth expected by the rest of the system.

## API And Integration Changes

- Preserve response shapes, status codes, error contracts, pagination, sorting, filtering, and versioning unless intentionally changed.
- Confirm downstream consumers, webhooks, jobs, analytics, reports, and exports still receive expected fields.
- Handle timeouts, rate limits, retries, partial failures, and external service unavailability.
- Keep integration credentials and environment-specific values in established configuration.
- Avoid making network calls from paths where local patterns require background jobs, queues, or cached data.

## Frontend And UX Code

- Keep UI state derived from a clear source of truth.
- Avoid duplicating business validation only in the UI.
- Handle loading, empty, error, disabled, unauthorized, and optimistic-update states.
- Ensure user-visible text, formatting, date/time display, currency, and status labels match business terminology.
- Preserve accessibility patterns for forms, buttons, dialogs, tables, focus management, and keyboard use.
- Confirm client-side routing and deep links respect authorization and feature availability.

## Testing

- Prefer tests that prove acceptance criteria, business rules, and regression-prone edge cases.
- Update existing tests when behavior intentionally changes.
- Add focused tests near the changed behavior using the repository's established test style.
- Cover negative paths: invalid input, unauthorized access, missing data, stale state, and integration failure.
- Cover boundary values for dates, money, counts, pagination, statuses, and permissions where relevant.
- Avoid snapshot-only coverage for business behavior unless local standards require it.
- Do not request tests for implementation details that are already covered by higher-value behavior tests.

## Review Severity Guide

- Critical: Data loss, security exposure, unauthorized access, money/compliance impact, destructive action risk, or production-blocking failure.
- High: Missing required business rule, broken acceptance criterion, regression in a core workflow, unsafe migration, or unhandled integration failure.
- Medium: Important edge case, maintainability issue with near-term defect risk, missing focused test for meaningful behavior, or inconsistent framework usage.
- Low: Minor maintainability, clarity, or convention issue with limited behavioral risk.

## Review Guidance

- Ground every finding in diff evidence, story requirements, existing code, or an explicit standard.
- Separate confirmed defects from risks, questions, and optional improvements.
- Do not report formatting or personal preference unless it violates project standards or creates maintainability risk.
- Prefer one strong finding over several small findings describing the same root cause.
- Suggest a fix at the same level of abstraction as the issue: validation rule, service guard, test case, transaction boundary, or UI state handling.
