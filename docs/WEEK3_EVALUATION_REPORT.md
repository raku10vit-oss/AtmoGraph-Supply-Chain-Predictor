# Week 3 – Ground Truth Validation and Evaluation

## 1. Objective
Validate 30 ground-truth scenarios and check supply-chain path integrity.

## 2. Scenario Label Audit
- Total scenarios: 30
- Positive scenarios: 21
- Negative scenarios: 9
- Labels synchronized with raw ground-truth scenario metadata.
- All 9 empty scenarios are labelled False.

## 3. Ground-Truth Data Audit
- Inspected 30 raw scenario files.
- Reviewed Tier 1 to Tier 4 chain counts.
- Inspected supplier risk scores and risk profiles.
- Confirmed all 9 empty scenarios have zero ground-truth chains.

## 4. Supply-Chain Path Integrity
- Links checked: 134,625
- Links found in CSV: 134,625
- Missing links: 0
- Reference-data match: 100%

This confirms consistency with the CSV dataset, not independent real-world validation.

## 5. Path Evaluation Diagnostic
- True-positive paths: 25,247
- False-positive paths: 1,950,337
- False-negative paths: 0
- Precision: 1.28%
- Recall: 100%
- F1-score: 2.52%
- Scenario detection agreement: 21/30

These are graph path-matching diagnostics, NOT AtmoGraph model accuracy.

## 6. Limitations
- The six-signal risk model has not been independently evaluated.
- Ground-truth risk scores have not been independently validated.
- The path evaluator measures graph consistency, not real-world prediction performance.
- A GNN has not been implemented.

## 7. Week 3 Completion
Ground-truth label and data audits are complete.
Supply-chain reference path checks are complete.
Independent model-level evaluation remains future work.