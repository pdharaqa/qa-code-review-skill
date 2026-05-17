# Business Validation Reference Template

Use this file for company-specific business rules and QA validation guidance. Replace or extend the placeholders with internal domain rules as they become available. During review, use this document to map the JIRA story to behavior, not to invent requirements that are not present in JIRA, code, or known business policy.

## Acceptance Criteria Mapping

- Extract each acceptance criterion from the JIRA story, linked requirements, subtasks, and relevant comments.
- Confirm each acceptance criterion has a clear implementation path in the diff.
- Identify acceptance criteria that are partially implemented, untested, ambiguous, or implemented in the wrong layer.
- Check whether the diff handles both positive and negative paths implied by the story.
- Confirm the implementation matches business terminology, statuses, roles, dates, amounts, and workflow names used in the story.
- Treat comments, linked stories, and subtasks as supporting context, not replacements for the primary story requirements.

## User Roles, Authorization, And Access

- Verify role, permission, tenant, account, ownership, and feature-flag checks for protected actions.
- Check both read and write paths when a change exposes, filters, exports, imports, or mutates business data.
- Confirm users cannot bypass UI restrictions through API calls, direct routes, stale state, crafted input, replayed requests, or deep links.
- Validate behavior for admin, standard user, read-only user, unauthenticated user, suspended user, cross-account user, and service account paths when applicable.
- Confirm bulk actions enforce permissions per item, not only at the request level.
- Check whether authorization failures return the expected status, message, redirect, or audit event.

## State And Workflow Rules

- Validate allowed and disallowed state transitions.
- Confirm status changes are idempotent when users retry, refresh, double-click, or resubmit forms.
- Check concurrent actions, stale reads, queued jobs, and out-of-order events.
- Verify cancellation, reversal, expiration, reactivation, override, rollback, and retry paths when relevant.
- Confirm audit, history, notification, report, analytics, or downstream side effects occur only when intended.
- Ensure workflow changes do not skip required approvals, reviews, signatures, payment checks, compliance gates, or validation steps.

## Data Integrity

- Check required fields, uniqueness, referential integrity, precision, rounding, date/time zones, and boundary values.
- Verify migrations, defaults, nullable fields, indexes, and backfills when persisted data shape changes.
- Confirm external system IDs, statuses, and synchronization rules are handled consistently.
- Validate duplicate submissions, partial saves, failed external calls, retries, and background job reprocessing.
- Check whether derived fields, totals, counts, balances, eligibility flags, and denormalized values stay consistent.
- Verify delete, archive, deactivate, anonymize, and restore behavior preserves required records and relationships.

## Calculations, Money, Dates, And Limits

- Confirm formulas match the story, existing domain rules, and historical behavior.
- Check rounding, precision, currency, tax, fee, discount, proration, threshold, and minimum/maximum rules.
- Validate inclusive and exclusive date boundaries, timezone conversions, daylight saving transitions, month-end behavior, and expiration rules.
- Verify pagination, quantity limits, rate limits, quota limits, and bulk operation limits.
- Check whether calculations are repeated consistently across UI, API, jobs, reports, exports, and integrations.

## External Integrations

- Confirm outbound payloads include required fields and preserve expected formats.
- Validate inbound webhooks, callbacks, imports, and sync jobs for missing, duplicated, stale, malformed, or out-of-order data.
- Check retry, timeout, rate-limit, idempotency, and partial-failure behavior.
- Verify external status mapping and error mapping are complete for known integration states.
- Ensure secrets, credentials, tokens, and external identifiers are handled through established secure configuration.
- Confirm the system remains internally consistent when an external dependency is unavailable.

## Notifications, Audit, And Reporting

- Check that emails, in-app notifications, webhooks, audit logs, and activity history are triggered exactly once when required.
- Verify recipients, templates, localization, links, and sensitive data handling.
- Confirm reports, exports, dashboards, metrics, and analytics reflect the new or changed behavior.
- Validate audit entries include enough context to support compliance, support, and troubleshooting.
- Check that failed notifications or analytics calls do not incorrectly roll back core business actions unless required.

## UI And Customer-Visible Behavior

- Confirm visible labels, statuses, messages, disabled states, empty states, and error states match business terminology.
- Check that users receive actionable validation errors for recoverable problems.
- Verify loading, retry, refresh, optimistic update, and stale-data behavior.
- Confirm users cannot perform unavailable actions from hidden controls, direct navigation, cached pages, or browser back behavior.
- Validate accessibility and localization only when the story or changed area touches user-facing UI.

## Regression And Compatibility

- Identify existing workflows that share the changed service, validator, model, API, event, job, or UI component.
- Check backward compatibility for existing data, old clients, saved links, reports, exports, scheduled jobs, and integration consumers.
- Confirm feature flags, rollout states, migration order, and mixed-version deployments are safe when relevant.
- Look for changes that alter defaults, sorting, filtering, permissions, or visibility outside the story scope.

## Risk Triggers

Read this reference and look deeper when changes touch:

- Money, billing, pricing, refunds, credits, balances, or financial reporting.
- Compliance, auditability, retention, privacy, consent, legal terms, or regulated data.
- Identity, authentication, authorization, roles, permissions, tenant boundaries, or feature flags.
- Customer-visible statuses, workflow transitions, approvals, cancellations, expirations, or destructive actions.
- Dates, time zones, recurring schedules, SLAs, thresholds, limits, or eligibility.
- Bulk updates, imports, exports, reports, dashboards, background jobs, webhooks, or external integrations.

## Finding Guidance

- Report a business validation finding when the implementation can violate a stated requirement, known policy, or strongly implied workflow rule.
- Mark unclear or missing requirements as `Open Questions` instead of pretending they are defects.
- Use `Story Coverage Gaps` when acceptance criteria are absent from the diff or only partially implemented.
- Use `Test Recommendations` when a missing test maps to a real business risk, such as authorization, state transition, calculation, or integration failure.
- Include expected behavior, observed diff behavior, and the concrete business risk in each finding.
