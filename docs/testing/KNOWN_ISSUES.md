# AtmoGraph – Known Issues and Testing Constraints

## 1. Purpose
This document records testing constraints and historical observations without presenting unverified information as a current defect.

## 2. Historical Neo4j connectivity report
An earlier project discussion included a Neo4j connection refusal on Bolt port `7687`.

- Classification: Historical observation; current status unverified.
- Potential impact if reproduced: database connectivity, graph statistics, graph retrieval, and node-detail tests may be blocked.
- Required interpretation: do not assume Neo4j is currently offline based only on the historical report.
- Reporting: if reproduced during testing, record the date/time, affected test IDs, and safe error summary in `DEFECT_LOG.md`.

## 3. API documentation dependency
The running application's `/docs` page is the source of truth for route paths, HTTP methods, parameters, and request schemas. This documentation does not invent route names or request fields.

## 4. Prediction feature constraint
Prediction test cases apply only if a prediction endpoint is available in the tested build. A project proposal or roadmap is not evidence that a feature has been implemented.

## 5. Dataset count constraint
Dataset sizes mentioned in project discussions are reported figures, not independently verified measurements in this documentation package.

## 6. Scope boundary
This testing contribution is restricted to documentation under `docs/`. Backend, frontend, database, model, and application configuration changes belong to their respective implementation owners.

## 7. Testing integrity
- Unexecuted tests must not be reported as Passed.
- Dependency-blocked tests must be reported as Blocked.
- Defects must be reproducible or supported by concrete evidence.
- Credentials and secrets must never be committed.
