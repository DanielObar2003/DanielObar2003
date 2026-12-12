# AgroPal Engineering Roadmap

This roadmap separates verified engineering work from planned work. A green CI run is evidence that automated checks passed; it is not a claim that the application is production-ready.

## Verified engineering baseline

| Area | Current evidence | Status |
|---|---|---|
| Backend test suite | 39 tests pass in GitHub Actions | Complete for current suite |
| Backend static validation | Python modules compile successfully in CI | Passing |
| Database configuration | `DATABASE_URL` is required; hard-coded fallback removed | Complete |
| Database sessions | Session lifecycle regression tests cover normal and exceptional cleanup | Passing |
| Backend health endpoint | Reports database and Redis service state, timestamp, and version | Implemented |
| Frontend dependencies | Committed lockfile matches the package manifest; CI uses `npm ci` | Complete |
| Frontend lint | Zero lint errors; 24 React Hooks / Fast Refresh warnings remain | Needs cleanup |
| Frontend production build | Vite build passes in GitHub Actions | Passing |
| CI workflows | Backend and frontend workflows run on pushes and pull requests | Active |

## Milestone 1 — Stabilise automated quality gates

**Current status: baseline established**

- Keep backend pytest and Python compilation green.
- Keep frontend clean dependency installation, lint, and production build green.
- Preserve the lockfile and avoid replacing `npm ci` with an unconstrained install in CI.
- Review React effect warnings one component at a time. Do not silence the rule or add dependencies mechanically.

## Milestone 2 — Add frontend behaviour tests

**Current status: planned**

Prioritise tests around:

1. Login, logout, expired tokens, and transient API failures.
2. Role-based route protection for farmers, buyers, drivers, and administrators.
3. Produce listing, filtering, and pagination.
4. Order creation and payment state transitions.
5. WebSocket setup, reconnection, and cleanup.
6. Form validation and visible error/success feedback.

Use mocked API responses and browser APIs so tests do not require live payment, map, weather, or messaging providers.

## Milestone 3 — Backend reliability and maintainability

**Current status: in progress**

- Migrate deprecated FastAPI startup event handling to a lifespan handler.
- Review dependency version constraints and test against the intended deployment versions.
- Expand API tests for authorization boundaries, payment callbacks, order transitions, and delivery state transitions.
- Validate database migrations against a disposable PostgreSQL test database.
- Review database connection-pool sizing against the actual hosting database limits.

## Milestone 4 — Security and release readiness

**Current status: blocked on credential rotation and deployment verification**

- Rotate every credential that was previously committed or exposed.
- Remove historical secret files from Git history after rotation, then force-push the rewritten history.
- Keep secrets in the backend environment or a managed secret store; never expose privileged credentials in browser variables.
- Verify production CORS origins, API base URLs, HTTPS, payment-provider callbacks, and role permissions.
- Add deployment smoke tests, monitoring alerts, backup verification, and a rollback procedure.

## Milestone 5 — Demonstrable product quality

**Current status: planned**

- Capture genuine screenshots of implemented user journeys.
- Record short demonstrations of the farmer, buyer, driver, and administrator workflows.
- Document architecture decisions and API contracts as they stabilise.
- Distinguish implemented features from prototypes, integrations awaiting credentials, and future plans.

## Release gate

Do not label AgroPal production-ready until the security work, deployment verification, frontend behaviour tests, and payment integration checks have been completed successfully.
