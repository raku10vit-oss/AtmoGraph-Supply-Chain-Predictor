# AtmoGraph – Week 2 Prediction API Test Cases

## 1. Objective

This document describes test cases for validating the Week 2 disruption prediction functionality of AtmoGraph. It supplements the existing testing plan and detailed test cases.

The test cases cover prediction endpoints, valid and invalid inputs, response validation, and dependency handling.

## 2. Prediction API Test Cases

| Test ID | Endpoint | Test Scenario | Expected Result |
|---|---|---|---|
| W2-TC01 | GET /api/predictions/overview | Retrieve overall risk overview | Overall risk information is returned according to the API response schema |
| W2-TC02 | GET /api/predictions/disruptions | Retrieve disruption events | Disruption records are returned correctly |
| W2-TC03 | GET /api/predictions/affected-companies | Retrieve affected companies | Company risk information is returned |
| W2-TC04 | GET /api/predictions/company/{name} | Search for an existing company | Matching company risk profile is returned |
| W2-TC05 | GET /api/predictions/company/{name} | Search for an unknown company | Missing company is handled appropriately |
| W2-TC06 | GET /api/predictions/impact/{country} | Retrieve country impact information | Country impact information is returned |
| W2-TC07 | GET /api/predictions/impact/{country} | Request an unknown country | Missing country is handled appropriately |
| W2-TC08 | GET /api/predictions/propagation/{node_id} | Retrieve network propagation | Propagation information is returned |
| W2-TC09 | GET /api/predictions/propagation/{node_id} | Submit an invalid node ID | Invalid node is handled appropriately |
| W2-TC10 | GET /api/predictions/scenarios | Retrieve evaluation scenarios | Scenario information is returned correctly |

## 3. Positive Testing

Positive testing checks the application using valid inputs.

- Verify that the prediction overview endpoint returns risk information.
- Verify that disruption records can be retrieved.
- Verify that affected company information is available.
- Verify that existing companies return their risk profiles.
- Verify that valid country names return impact information.
- Verify that valid node identifiers return propagation results.
- Verify that evaluation scenarios can be retrieved.

## 4. Negative Testing

Negative testing checks the application's response to invalid or missing information.

- Search for a company that does not exist.
- Request impact information for an unknown country.
- Submit an invalid node identifier.
- Check how the API behaves when a required dependency is unavailable in a controlled test environment.

The application should handle invalid inputs and dependency failures gracefully.

## 5. Response Validation Criteria

The following criteria should be checked during execution:

1. Correct HTTP response status.
2. Valid JSON response where applicable.
3. Required response fields are present.
4. Returned data follows the implemented API schema.
5. Risk scores follow the documented scoring range where applicable.
6. Invalid inputs are handled appropriately.
7. Error responses do not expose sensitive configuration information.

Exact response fields and status codes must be verified against the implemented API.

## 6. Test Execution Status

All test cases in this document are proposed tests and have not been marked as executed.

Actual results, pass/fail status, and supporting evidence should be recorded in `TEST_EXECUTION_LOG.md`.

## 7. Conclusion

These test cases extend the existing AtmoGraph testing documentation to include Week 2 prediction functionality. They provide a structured approach for validating prediction endpoints, input handling, and response correctness.