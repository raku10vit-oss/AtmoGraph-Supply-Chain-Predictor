
# AtmoGraph – Dataset Documentation

## 1. Overview

AtmoGraph uses supply-chain and disruption-related datasets to support graph creation, risk analysis, and prediction.

## 2. Integrated Datasets

| Dataset | Integrated Information |
|---|---|
| SynDelay | 155,488 shipping records |
| Company Merges | 245 company aliases |
| Company Attributes | 10 company corrections |
| Ground Truth | 30 disruption scenarios |

## 3. Data Processing Results

The backend startup logs reported the following results:

- Knowledge graph rows: 16,640
- Nodes used in PageRank: 7,245
- Edges used in PageRank: 43,926
- Countries in shipping risk data: 161
- Scenarios loaded: 30
- Active risk signals: 6

## 4. Importance of Dataset Integration

- Provides information about companies and shipping activities.
- Helps establish relationships between supply-chain entities.
- Supports graph analysis and risk assessment.
- Provides disruption scenarios for future model evaluation.

## 5. Current Limitations

- Database import into a running Neo4j instance still needs verification.
- Prediction performance needs evaluation against the ground-truth scenarios.
- Data-loading statistics should not be treated as prediction accuracy.

## 6. Conclusion

Dataset integration and processing provide the foundation for AtmoGraph's graph analysis and risk prediction workflow.
