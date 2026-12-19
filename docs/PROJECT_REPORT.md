# AtmoGraph – Supply Chain Ripple Effect Predictor

## 1. Introduction

AtmoGraph is an AI-powered supply-chain risk analysis and prediction system designed to identify how disruptions in one part of a supply chain can affect other connected companies and industries.

The project uses graph database technology to represent relationships between companies, suppliers, industries, countries, and ports. By analysing these connections, the system aims to understand how disruptions can spread across interconnected supply-chain networks.

## 2. Problem Statement

Traditional supply-chain systems often analyse companies and suppliers independently. They may fail to identify how a disruption affecting one supplier, port, or country can impact other connected businesses.

AtmoGraph addresses this challenge by representing the supply chain as an interconnected graph and analysing the potential ripple effects of disruptions across the network.

## 3. Project Objectives

- Develop a graph-based supply-chain representation.
- Store and manage company and supplier relationships.
- Identify important companies and connections within the supply-chain network.
- Analyse potential supply-chain disruptions.
- Assess risk levels for connected companies.
- Visualise supply-chain networks and disruption risks through an interactive dashboard.

## 4. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data processing and backend logic |
| Neo4j | Graph database |
| Cypher | Graph database queries |
| FastAPI | Backend API development |
| React | Frontend development |
| Vite | Frontend development environment |
| React Flow | Graph visualisation |
| NetworkX | Graph analysis |

## 5. System Architecture

The AtmoGraph system consists of the following major components:

1. **Data Sources:** Supply-chain datasets containing company, shipping, and disruption-related information.
2. **Data Processing:** Python-based processing prepares the data for graph operations and risk analysis.
3. **Graph Database:** Neo4j stores companies, countries, industries, ports, disruption events, and their relationships.
4. **Backend:** FastAPI provides endpoints for accessing graph information and prediction results.
5. **Prediction Services:** Analyse supply-chain information and provide risk-related results.
6. **Frontend:** React provides an interactive dashboard for exploring supply-chain networks and disruption information.
7. **Real-Time Integration:** WebSocket-based communication supports live updates where implemented.

## 6. Database Design

AtmoGraph uses Neo4j, a graph database, to represent supply-chain relationships.

The database includes six node types:

- Company
- Country
- Industry
- Port
- DisruptionEvent
- AnonNode

The defined relationship types include:

- SUPPLIES_TO
- LOCATED_IN
- BELONGS_TO
- CONNECTS_TO
- PORT_IN
- AFFECTED_BY

This graph structure helps represent dependencies between different supply-chain entities and supports graph exploration and disruption analysis.

## 7. Disruption Prediction Methodology

The Week 2 architecture describes a weighted risk-scoring approach based on five factors:

| Risk Factor | Weight |
|---|---:|
| Port Exposure | 30% |
| Supplier Concentration | 25% |
| Graph Centrality | 20% |
| Industry Vulnerability | 15% |
| Network Propagation | 10% |
| **Total** | **100%** |

These factors are combined to calculate an overall supply-chain risk score.

The weighted approach helps identify companies that may be vulnerable to disruptions affecting connected parts of the supply chain.

The project also documents Shipping Delay Risk as an additional risk signal. Its exact role in the weighted scoring formula should be distinguished from the five factors above.

## 8. Testing and Validation

Testing and validation help verify that the different components of AtmoGraph function as expected.

The project includes a Week 2 integration test script named `test_week2.py`, which is documented as containing 17 test cases.

### 8.1 Testing Areas

The following areas are considered during system validation:

1. **Database Connectivity:** Verify the connection between the application and Neo4j.
2. **Graph Data Validation:** Check whether company nodes and supplier relationships are available.
3. **API Testing:** Verify that backend API endpoints return expected responses.
4. **Risk Score Validation:** Check whether the weighted risk-scoring methodology produces scores within the expected range of 0 to 1.
5. **Disruption Analysis:** Verify the identification of affected companies and connected supply-chain entities.
6. **Frontend Validation:** Check whether the dashboard displays graph information and prediction results correctly.

### 8.2 Expected Outcomes

- Successful communication between the backend and Neo4j database.
- Correct retrieval of graph information.
- Valid API responses.
- Risk scores within the defined range.
- Proper display of disruption information on the dashboard.

### 8.3 Validation Status

Testing and validation activities cover backend services, graph operations, prediction functionality, and frontend integration.

The actual number of passed and failed tests should be reported separately for each test suite using its recorded execution results.

## 9. Limitations

- The quality of disruption analysis depends on the availability and reliability of supply-chain data.
- Weighted risk-scoring approaches may not capture every complex supply-chain dependency.
- Incomplete or outdated data may affect the identification of potentially affected companies.
- Prediction results require appropriate evaluation before being used for real-world decisions.
- Real-time analysis depends on the availability and reliability of updated information.

## 10. Future Scope

- **Real-Time News Analysis:** Further improve NLP-based techniques to extract supply-chain disruption information from news articles.
- **Advanced Prediction:** Explore improvements to GNN models for more effective disruption impact prediction.
- **Live Data Integration:** Integrate additional updated supply-chain and port information.
- **Improved Visualisation:** Enhance the dashboard to display disruption paths and affected companies more clearly.
- **Prediction Evaluation:** Improve model evaluation using additional real-world datasets and suitable performance metrics.

## 11. Conclusion

AtmoGraph – Supply Chain Ripple Effect Predictor demonstrates how graph-based technologies and data-driven analysis can help understand supply-chain disruptions.

By combining Neo4j, Python-based data processing, FastAPI, graph analysis, prediction services, and interactive visualisation, the platform provides a way to explore supply-chain dependencies and assess potential disruption impacts.

The project brings together multiple components, including graph database management, risk signals, backend APIs, and an interactive dashboard, to support the analysis of how disruptions in one part of a supply chain can affect other connected businesses.

Through this project, the team gained experience in graph databases, supply-chain networks, risk analysis, API integration, and system architecture.

Overall, AtmoGraph demonstrates the potential of AI and graph-based technologies in supporting supply-chain risk assessment and more informed decision-making.
