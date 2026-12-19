# AtmoGraph – Database Schema

## 1. Introduction

AtmoGraph uses Neo4j, a graph database, to store and manage supply-chain information. It represents companies, countries, industries, ports, and disruption events as connected entities, making it easier to understand complex supply-chain relationships.

## 2. Graph Database Components

A graph database consists of three main components:

- **Nodes:** Represent entities such as companies, countries, and ports.
- **Relationships:** Represent connections between different entities.
- **Properties:** Store additional information about nodes and relationships.

## 3. Node Types

The AtmoGraph database includes the following six node types:

| Node | Description |
|---|---|
| Company | Represents a company in the supply chain. |
| Country | Represents the country associated with an entity. |
| Industry | Represents the industry of a company. |
| Port | Represents a shipping port. |
| DisruptionEvent | Represents a supply-chain disruption event. |
| AnonNode | Represents an anonymised supply-chain network entity. |

## 4. Relationship Types

The database defines the following six relationship types:

| Relationship | Description |
|---|---|
| SUPPLIES_TO | Connects a supplier company to another company. |
| LOCATED_IN | Connects a company to a country. |
| BELONGS_TO | Connects a company to an industry. |
| CONNECTS_TO | Connects anonymised network entities. |
| PORT_IN | Connects a port to a country. |
| AFFECTED_BY | Represents the connection between a port and a disruption event. |

## 5. Importance of the Graph Database

Neo4j helps represent complex supply-chain connections. Its graph structure allows the system to:

- Explore supplier and company relationships.
- Identify connected entities in the supply chain.
- Analyse dependencies between companies and locations.
- Understand how disruptions may affect connected parts of the supply chain.
- Support graph-based risk analysis.

## 6. Conclusion

The Neo4j database provides the foundation for the AtmoGraph platform. Its graph-based structure helps represent supply-chain dependencies, explore connected entities, and support disruption risk analysis.
