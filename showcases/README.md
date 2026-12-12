# Project Showcases

A curated overview of selected applications and research directions. Project status is stated explicitly: deployed functionality, active development and conceptual research are not interchangeable.

## AgroPal — agricultural marketplace

**Status:** Application in development  
**Repositories:** [Frontend](https://github.com/DanielObar2003/AgroPal-Frontend) · [Backend](https://github.com/DanielObar2003/AgroPal-Backend)

AgroPal is a marketplace concept connecting agricultural producers with buyers and supporting logistics services.

### System overview

```mermaid
flowchart LR
  U[Farmers, buyers and operators] --> FE[React frontend]
  FE --> API[FastAPI application]
  API --> DB[(PostgreSQL)]
  API --> EXT[External integrations]
  EXT --> MAP[Mapping and routing]
  EXT --> PAY[Payment provider]
  EXT --> MSG[Messaging services]
```

### Engineering boundaries

- **Frontend:** React and Vite provide the browser interface and client-side navigation.
- **API:** FastAPI owns request handling and server-side business rules.
- **Persistence:** PostgreSQL stores application data; SQLAlchemy provides ORM access.
- **Integrations:** Mapping, payments and messaging are external boundaries and must be configured and tested independently.
- **Security:** Private credentials belong in server-side environment configuration. Browser-exposed `VITE_*` variables are public.

### Current engineering baseline

- Backend CI currently passes 39 tests and Python compilation.
- Frontend CI performs a clean `npm ci`, ESLint validation and a Vite production build.
- Database configuration requires `DATABASE_URL`; the health endpoint reports database and Redis state.
- The frontend still has 24 non-blocking React Hooks / Fast Refresh lint warnings and needs dedicated behaviour tests.
- Credential rotation and historical secret removal remain release-readiness requirements.

**Detailed milestone plan:** [AgroPal Engineering Roadmap](agropal-engineering-roadmap.md)

## World Economic Intelligence Platform (WEIP)

**Status:** Research and system-design direction

WEIP explores how alternative data sources and analytical models could support economic situational awareness and scenario analysis, particularly where official data is incomplete or delayed.

### Conceptual architecture

```mermaid
flowchart TD
  S[Alternative data sources] --> I[Ingestion and validation]
  I --> D[(Historical and current data)]
  D --> F[Feature and indicator engineering]
  F --> C[Causal analysis]
  F --> M[Forecasting models]
  C --> A[Agent-based simulation]
  M --> A
  A --> O[Scenario outputs and uncertainty]
  O --> V[Analyst dashboard]
```

The modelling direction currently emphasises causal inference and agent-based modelling. Forecasting components may provide inputs to scenario simulations as the design is validated.

## AetherMinds Mathematical Intelligence Engine

**Status:** Early concept

AetherMinds is a proposed computational modelling project focused on mathematical intelligence, simulation and experimentation. The initial emphasis is on sound mathematical foundations, reproducible experiments and clear evaluation rather than premature system complexity.

### Proposed development sequence

1. Define a narrow mathematical problem and measurable objective.
2. Build a transparent baseline implementation.
3. Validate results against analytical or trusted numerical solutions.
4. Profile performance before introducing lower-level optimisation.
5. Add reproducible experiments and documented evaluation.

---

*This page describes project intent and architecture direction. It does not claim that every conceptual component is already implemented or deployed.*
