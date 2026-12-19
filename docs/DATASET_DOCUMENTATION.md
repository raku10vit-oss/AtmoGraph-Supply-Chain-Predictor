# AtmoGraph – Dataset Documentation

## 1. Overview

AtmoGraph uses supply-chain, company, shipping, and disruption-related datasets to build its knowledge graph and support risk analysis and prediction.

## 2. Integrated Datasets

| Dataset | Integrated Information |
|---|---|
| SynDelay | 155,488 shipping records |
| Company Merges | 245 company aliases |
| Company Attributes | 10 company corrections |
| Ground Truth | 30 disruption scenarios |

## 3. Data Processing Results

The backend startup logs reported the following processing results:

- Knowledge graph rows: 16,640
- Nodes used in PageRank: 7,245
- Edges used in PageRank: 43,926
- Countries in shipping risk data: 161
- Scenarios loaded: 30
- Active risk signals: 6

These statistics represent dataset integration and graph processing results, not prediction accuracy.

## 4. Importance of Dataset Integration

- Provides information about companies and shipping activities.
- Helps establish relationships between supply-chain entities.
- Supports graph analysis and supply-chain risk assessment.
- Provides disruption scenarios for evaluating prediction functionality.
- Supports the identification of potential supply-chain vulnerabilities.

## 5. Data Validation and Limitations

- Dataset quality and consistency are important for reliable analysis.
- Prediction performance must be evaluated separately using appropriate metrics.
- Processing statistics indicate the volume of integrated data, not model accuracy.
- Results depend on the quality and completeness of the available datasets.

## 6. Conclusion

Dataset integration and processing provide the foundation for AtmoGraph's knowledge graph, supply-chain risk analysis, and prediction workflow. The integrated datasets support graph-based analysis and help evaluate potential disruption scenarios.
