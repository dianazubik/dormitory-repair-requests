# AI log

One short entry per lab — a few honest lines are enough.

## Lab 1 — 2026-12-05

| Field | Content |
|---|---|
| **Tool** | ChatGPT |
| **What I asked** | Help structure the dormitory system requirements, develop the main `Submit Repair Request` use case, and explain its structure. |
| **What I accepted** | Accepted suggestions about actors, business rules, and main and alternative flows. I checked the diagram and its consistency with the requirements. |
| **What I rejected, and why** | Rejected adding authentication and extra use cases that were not related to the main request creation process. |

## Lab 2 — 2026-12-05

| Field | Content |
|---|---|
| **Tool** | ChatGPT |
| **What I asked** | Help create and review the class diagram and ERD, and understand the relationships between entities. |
| **What I accepted** | Accepted suggestions about class structure, attributes, relationship multiplicities, and database tables. I checked whether the models matched the system domain. |
| **What I rejected, and why** | Rejected adding unnecessary technical classes and attributes so the diagram remained focused on domain concepts. |

## Lab 3 — 2026-12-05

| Field | Content |
|---|---|
| **Tool** | ChatGPT |
| **What I asked** | Help develop the sequence diagram and state machine diagram, and understand the transitions between repair request statuses. |
| **What I accepted** | Accepted suggestions about the five request states, allowed transitions, and handling invalid events. I checked the request lifecycle logic. |
| **What I rejected, and why** | Rejected extra states and transitions that made the diagram more complex and did not reflect the actual system process. |

## Lab 4 — 2026-12-05

| Field | Content |
|---|---|
| **Tool** | ChatGPT |
| **What I asked** | Help create the architecture model using Structurizr DSL, implement the diagrams, and understand the purpose of each container. |
| **What I accepted** | Accepted suggestions about separating the responsibilities of `Web App`, `API`, and `Database`, checked the connections between components, and reviewed the architectural decision about enforcing business rules at the API level. |
| **What I rejected, and why** | Rejected adding extra microservices and complex components that were unnecessary for the project scope. |

## Lab 5 — 2026-12-06

| Field | Content |
|---|---|
| **Tool** | ChatGPT |
| **What I asked** | Help with the initial implementation of the Python vertical slice, writing the code, and understanding how the API, database, and business logic work together. |
| **What I accepted** | Accepted help with implementing validation, permission checks, `TRANSITIONS`, SQLite operations, and automated tests. I ran the tests myself, checked API responses, and verified data persistence after restarting the server. |
| **What I rejected, and why** | Rejected implementing a full Web App and a real Messenger Bot to keep the work focused on the API, database, and main use case. |
