# AtmoGraph - Test Environment

## 1. Purpose
This document records the environment used to validate the AtmoGraph Supply Chain Ripple Effect Predictor, so that test results can be reproduced.

## 2. Environment
| Item | Value |
|---|---|
| Operating system | Windows (Git Bash terminal) |
| Git | 2.53.0.windows.1 |
| Python | 3.13.14 |
| Backend | Python, FastAPI (`backend/app/main.py`) |
| Frontend | React (`frontend/`) |
| Graph database | Neo4j AuraDB Free |
| API testing tool | Swagger UI (`/docs`) |

## 3. Scope Rules
- Testing documentation is maintained in `docs/` only.
- Defects found during testing are reported in DEFECT_LOG.md instead of being fixed in the application code.

## 4. Setup Steps Followed
1. Clone the repository.
2. Pull the latest changes from `main`.
3. Install backend requirements from `backend/requirements.txt`.
4. Start the backend and open its `/docs` page to list the available API routes.
5. Execute the test cases and record actual results.
