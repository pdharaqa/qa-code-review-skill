# Project Structure Reference Template

Use this file for framework and repository structure expectations that matter during QA code review.

## Placement

- Put new behavior in the same layer as comparable existing behavior.
- Keep API, service, repository, validation, UI, and test responsibilities separated according to local patterns.
- Avoid introducing a new abstraction unless it removes real duplication or matches an established project convention.
- Prefer existing extension points, utilities, middleware, validators, fixtures, and test helpers.

## Framework Conventions

- Follow the repository's existing framework lifecycle, dependency injection, routing, configuration, and error handling patterns.
- Keep cross-cutting concerns such as logging, authorization, telemetry, caching, and transactions in their established locations.
- Match existing async, concurrency, transaction, and resource cleanup patterns.

## Tests

- Place tests next to comparable tests already covering the same layer or feature area.
- Use existing factories, fixtures, mocks, and integration-test harnesses.
- Prefer behavior-level assertions over implementation-detail assertions unless local test patterns require otherwise.

## Review Guidance

Flag project-structure issues when the placement or pattern creates behavioral risk, duplicate validation paths, missing shared concerns, hidden coupling, poor testability, or long-term maintenance cost.
