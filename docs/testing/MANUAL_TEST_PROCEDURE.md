# AtmoGraph – Manual API Test Procedure

## 1. Purpose
This procedure describes how to run the AtmoGraph API test cases through the FastAPI OpenAPI interface without modifying application source code.

## 2. Preconditions
- The project team has made a backend instance available.
- The API documentation page is accessible at the host/port supplied by the project team, using `/docs`.
- The current routes and request schemas are visible in the OpenAPI page.
- Neo4j is available for graph-backed cases, or its unavailability is recorded as a blocker.

## 3. Procedure
1. Open the API documentation page at `/docs`.
2. Locate the operation corresponding to the test case in `TEST_CASES.md`.
3. Confirm its HTTP method, route, parameters, and request schema.
4. Select **Try it out**.
5. Enter only values supported by the displayed schema and the input-selection rules in `TEST_DATA.md`.
6. Execute the request.
7. Observe the actual HTTP status code and response body.
8. Compare the response with the expected result in `TEST_CASES.md`.
9. Treat a dependency outage as Blocked, not Passed.
10. Do not change backend code, database configuration, or source datasets during this procedure.

## 4. Result definitions
- **Pass:** actual behaviour matches the expected result.
- **Fail:** the endpoint executes but its behaviour differs from the expected result.
- **Blocked:** a required service or test environment is unavailable.
- **Not Executed:** the test has not been run.

## 5. Evidence requirements
A test result is meaningful only when it is supported by:
- Test ID.
- Date/time of execution.
- Endpoint and method shown in `/docs`.
- Safe description of the input.
- Actual HTTP status code.
- Concise response observation.
- Pass, Fail, or Blocked conclusion.

Do not include credentials, tokens, or private connection strings in screenshots or committed evidence.

## 6. Handling unavailable dependencies
If a test requires Neo4j and the database is unavailable:
- Mark the affected case Blocked.
- Record the exact safe error summary and time in `DEFECT_LOG.md`.
- Notify the teammate responsible for the database/backend service.
- Do not mark the case Passed and do not alter application code to hide the issue.

## 7. Scope boundary
This procedure is intended for a testing/documentation contribution. Backend implementation, frontend implementation, database schema, database scripts, and application configuration remain outside this contributor's change scope.
