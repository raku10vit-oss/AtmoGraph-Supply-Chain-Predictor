# AtmoGraph – Data Processing Workflow

## 1. Overview

AtmoGraph processes supply-chain and disruption-related data to support graph analysis and risk assessment.

The backend uses Python, FastAPI, Neo4j, and prediction services to process information and provide results to the frontend.

## 2. Data Processing Workflow

### Step 1: Dataset Loading

Supply-chain and disruption-related datasets are loaded by the backend for further processing and analysis.

These include shipping records, company information, and disruption scenarios.

### Step 2: Data Preparation

The loaded data is organized into structured formats for use by graph and prediction services.

Data preparation helps make the information suitable for further analysis and processing.

### Step 3: Graph Processing

Neo4j is used to represent supply-chain entities as nodes and their connections as relationships.

The graph service supports operations such as:

- Retrieving graph data.
- Searching graph entities.
- Retrieving node details.
- Analysing connections between nodes.

### Step 4: Risk Analysis

The prediction service processes supply-chain information and provides risk-related results using the project's six risk signals.

These results support company-level risk analysis, disruption assessment, and network propagation analysis.

### Step 5: API Response

FastAPI exposes graph and prediction endpoints.

The frontend sends requests through these endpoints, and the backend processes the requests and returns the required information, commonly in JSON format.

## 3. Backend Workflow

The backend follows this general startup and request-processing sequence:

1. FastAPI application starts.
2. Neo4j database connection is initialized.
3. Prediction service data is preloaded.
4. API requests are received from the frontend.
5. Relevant graph or prediction services process the requests.
6. Results are returned to the frontend.

## 4. Importance of Data Processing

- Organizes supply-chain information for further analysis.
- Supports graph creation and relationship analysis.
- Provides information for supply-chain risk assessment.
- Connects dataset processing with prediction services.
- Enables communication between backend and frontend.

## 5. Conclusion

The data processing workflow connects dataset loading, data preparation, graph operations, prediction services, and API communication.

Together, these components support AtmoGraph's goal of analysing supply-chain dependencies and understanding the potential ripple effects of disruptions.
