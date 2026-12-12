# Engineering Principles

These principles guide the development of my data and software projects.

## 1. Correctness before complexity

Start with a small, testable implementation. Add architectural complexity only when requirements, scale or operational evidence justify it.

## 2. Explicit boundaries

Keep presentation, API contracts, business logic, persistence and external integrations clearly separated. Define what each component owns.

## 3. Testable changes

Use unit tests for deterministic logic, integration tests for database and service boundaries, and end-to-end tests for critical user journeys.

## 4. Secure configuration

- Never commit secrets, tokens, private keys or production credentials.
- Keep server-side credentials on the server.
- Treat all browser-delivered configuration as public.
- Rotate credentials if they have ever been exposed in repository history.

## 5. Observable operation

As projects mature, add structured logs, meaningful metrics, health checks, error reporting and actionable alerts.

## 6. Reproducibility

Document environment setup, dependency installation, database migrations, test commands and experiment configuration.

## 7. Evidence-based performance work

Measure bottlenecks before optimising. Track latency, throughput, resource use and data-processing costs where relevant.
