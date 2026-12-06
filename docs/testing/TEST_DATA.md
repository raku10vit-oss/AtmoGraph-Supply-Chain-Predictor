# AtmoGraph - Test Data

## 1. Purpose
This document describes the inputs used for test cases TC01-TC10 defined in TEST_CASES.md. Inputs are taken from the running backend, so no application data is hard-coded or modified.

## 2. Input Selection Rules
| Test ID | Input | How it is chosen |
|---|---|---|
| TC01 | None | Health route of the backend |
| TC02 | None | Database/Neo4j status route if one exists |
| TC03 | None | Graph statistics route |
| TC04 | None | Graph data route |
| TC05 | Existing company name | First company name returned by the graph data response (TC04) |
| TC06 | Unknown company name | Fixed value `ZZZ_not_a_company_999`; expected empty result |
| TC07 | Existing node ID | First node ID returned by the graph data response (TC04) |
| TC08 | Invalid node ID | Fixed value `does-not-exist-000`; expected error response |
| TC09 | Valid prediction parameters | Built from the request schema published by the backend |
| TC10 | Missing parameters | Empty request body; validation error expected |

## 3. Result Status Values
- Pass: actual result matches the expected result.
- Fail: actual result differs from the expected result.
- Blocked: the test could not run because of a dependency such as the database being offline.
- Review: the automatically chosen input was rejected, and a manual check is needed.
- Not Run: no matching route exists in the backend.

## 4. Data Sources in the Project
- SynDelay shipping records (155,488 records)
- Company merges (245 aliases)
- Company attributes (10 corrections)
- Ground truth (30 disruption scenarios)
