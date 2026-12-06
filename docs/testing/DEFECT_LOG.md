# AtmoGraph – Defect Log

## 1. Purpose
This log defines how observed defects and test blockers are classified and reported. It does not assert that unverified defects currently exist.

## 2. Severity
- **Critical:** application or essential service is unavailable, or data integrity/security is seriously affected.
- **High:** a major feature is unusable and no practical workaround is available.
- **Medium:** a feature behaves incorrectly while other core functionality remains usable.
- **Low:** a minor issue has limited functional impact.

## 3. Status
- **Open:** observed and not resolved.
- **In Progress:** actively investigated or being fixed.
- **Resolved:** a fix is available and awaiting verification.
- **Closed:** the fix has been verified.
- **Blocked:** resolution or verification depends on an unavailable service or team action.
- **Needs Recheck:** a historical report has not been confirmed in the current build.

## 4. Current log
No defect is confirmed as currently open by the evidence included in this documentation package.

A Neo4j connection refusal on port `7687` was mentioned in an earlier project discussion. It is a historical observation and should be treated as **Needs Recheck**, not as a currently confirmed defect. If it is reproduced, create a dated defect entry with the relevant test ID and safe error evidence.

## 5. Defect reporting format
When a defect is actually observed, record:
- Unique defect ID.
- Affected component.
- Test case ID.
- Date/time observed.
- Reproduction steps.
- Expected behaviour.
- Actual behaviour and HTTP status, if applicable.
- Severity and current status.
- Responsible project owner.
- Retest evidence before closure.

## 6. Reporting rules
- Do not create a defect because a test has not been executed.
- Do not report a historical issue as current without reproducing it.
- Do not include credentials, tokens, private keys, or secret connection strings.
- Do not close a defect until a retest verifies the fix.
