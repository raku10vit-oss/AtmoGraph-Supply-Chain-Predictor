
# AtmoGraph – Data Processing Workflow

## 1. Overview

AtmoGraph processes supply-chain and disruption-related data to support graph analysis and risk assessment.

The backend uses Python, FastAPI, Neo4j, and prediction services to process and provide project information.

## 2. Data Processing Workflow

### Step 1: Dataset Loading

Supply-chain and disruption-related datasets are loaded by the backend for further processing and analysis.

### Step 2: Data Preparation

The loaded data is prepared in a structured format for use by the graph and prediction services.

Data quality checks and transformations should be verified against the actual processing code.

### Step 3: Graph Processing

Neo4j is used to represent supply-chain entities as nodes and their connections as relationships.

The graph service handles operations such as retrieving graph data, searching nodes, and analysing node connections.

### Step 4: Risk Analysis

The prediction service processes supply-chain information and provides risk-related results using the project's risk signals.

### Step 5: API Response

FastAPI exposes graph and prediction endpoints.

The frontend can request information through these endpoints, and the backend returns the results, commonly in JSON format.

## 3. Backend Workflow

1. FastAPI application starts.
2. Neo4j database connection is initialized.
3. Prediction data caches are preloaded.
4. API requests are received.
5. Relevant graph or prediction services process the requests.
6. Results are returned to the frontend.

## 4. Importance of Data Processing

- Organizes supply-chain information.
- Supports graph creation and analysis.
- Helps provide risk-related information.
- Enables communication between backend and frontend.

## 5. Conclusion

The data processing workflow connects dataset loading, graph operations, prediction services, and API communication to support the AtmoGraph supply-chain analysis system.
