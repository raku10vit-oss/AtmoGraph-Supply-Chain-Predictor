# AtmoGraph – API Documentation

## 1. Overview

AtmoGraph uses FastAPI to provide backend services for graph operations and supply-chain disruption prediction.

The API enables communication between the React frontend and Python backend, allowing them to exchange information in JSON format.

## 2. Graph API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /api/health | Checks backend health and Neo4j connectivity. |
| GET | /api/graph/statistics | Returns graph node and relationship statistics. |
| GET | /api/graph/search | Searches graph entities. |
| GET | /api/graph | Retrieves graph data. |
| GET | /api/graph/node/{node_id} | Retrieves details of a specific node. |
| GET | /api/graph/node/{node_id}/connections | Retrieves connections of a specific node. |

## 3. Prediction API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /api/predictions/overview | Returns an overall supply-chain risk overview. |
| GET | /api/predictions/disruptions | Retrieves disruption events. |
| GET | /api/predictions/affected-companies | Lists companies ranked by risk. |
| GET | /api/predictions/company/{company_name} | Returns a company's risk profile. |
| GET | /api/predictions/impact/{country} | Analyses disruption impact for a country. |
| GET | /api/predictions/propagation/{node_id} | Analyses disruption propagation through the graph. |
| GET | /api/predictions/scenarios | Retrieves structured disruption scenarios. |

## 4. HTTP Methods

The documented API routes use the GET method to retrieve information from the backend.

GET requests allow the frontend to request data without directly accessing the database or modifying stored information.

## 5. Query Parameters

Some endpoints support additional parameters to customize requests, depending on the route definition.

Examples include:

- **q:** Search term.
- **limit:** Maximum number of records to retrieve.
- **label:** Filters graph nodes by label.
- **max_hops:** Controls the maximum graph traversal depth.

## 6. Frontend and Backend Communication

The communication process follows these steps:

1. The React frontend sends an API request.
2. FastAPI receives and processes the request.
3. The backend calls the relevant service.
4. The service retrieves or processes the required information.
5. FastAPI returns the response, commonly in JSON format.

## 7. Error Handling

The API uses HTTP status codes to communicate request results and errors.

- **200:** Request successful.
- **404:** Requested resource not found.
- **422:** Request validation error.
- **500:** Internal server error.

The health endpoint also reports backend health and Neo4j connectivity.

## 8. Conclusion

FastAPI provides the communication layer between the frontend and backend of AtmoGraph. Its graph and prediction endpoints support graph exploration, company risk analysis, disruption analysis, and supply-chain network propagation.
