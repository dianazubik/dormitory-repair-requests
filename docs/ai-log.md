# AI log

One short entry per lab — a few honest lines are enough.

## Lab 1 — 2026-12-05

| Field | Content |
|---|---|
| **Tool** | ChatGPT |
| **What I asked** | I shared my system description, use case diagram code, and use case specification with ChatGPT. I asked it to help me complete Lab 1 and check my work according to the lab requirements. |
| **What I accepted** | I accepted suggestions about defining two human actors (Resident and Technician), one external system (Messenger Bot), six use cases, the main use case specification, and the business rules. I checked the diagram by rendering it with PlantUML and reviewed the README files. |
| **What I rejected, and why** | I did not add a separate Log in use case because authentication is not part of the main goal of this system. I focused on the repair request process instead. |
## Lab 2 — 2026-12-05

| Field | Content |
|---|---|
| Tool | ChatGPT |
| What I asked | I shared my Lab 1 use case specification and asked ChatGPT to help me create and review the class diagram and ERD according to the lab requirements. |
| What I accepted | I accepted suggestions about identifying five domain classes, defining their attributes and associations, checking multiplicities, creating database tables with primary and foreign keys, and preparing the mapping table between the class diagram and the ERD. I also used the suggested explanation of the business rule that cannot be enforced by keys. |
| What I rejected, and why | I did not include unnecessary technical classes or attributes such as identifiers and foreign keys in the domain class diagram, because the methodology requires the class diagram to describe domain concepts rather than database or software implementation details. |
## Lab 3 — 2026-12-05

| Field | Content |
|---|---|
| Tool | ChatGPT |
| What I asked | I shared my Lab 1 use case specification, Lab 2 class diagram and the Lab 3 behavior models. I asked ChatGPT to review the sequence diagram, state machine, state-event table and tests according to the lab requirements. |
| What I accepted | I accepted suggestions about checking the sequence of messages against the use case, verifying the five repair request states, checking all state-event combinations, and documenting a delayed completion event after cancellation. I also used the review to identify a missing representation of a repeated completion event in the state machine. |
| What I rejected, and why | I did not add unnecessary transitions for events that should be rejected. I kept the existing repair request lifecycle and used the business rules from the previous lab to explain the allowed transitions. |
## Lab 4 — 2026-12-05

| Field | Content |
|---|---|
| Tool | ChatGPT |
| What I asked | I asked ChatGPT to help me create and review the Structurizr DSL model and architecture diagrams. I also asked it to review the Lab 4 documentation and help complete the container responsibilities table and ADR-001. |
| What I accepted | I accepted suggestions for describing the responsibilities of Web App, API and Database, as well as documenting the decision to enforce business rules in the API. I also checked whether the system context and container diagrams corresponded to my DSL model. |
| What I rejected, and why | I did not reject any suggestions for this lab because the proposed descriptions and architecture decision matched my system requirements and business rules. |
## Lab 5 — 2026-12-06

| Field | Content |
|---|---|
| Tool | ChatGPT |
| What I asked | I asked ChatGPT to help me implement the `UC1 Submit Repair Request` use case in Python. I requested assistance with writing the API, database operations, business logic and automated tests. I also asked ChatGPT to explain the code, check it against the models from Labs 1–4 and help me prepare the README documentation. |
| What I accepted | I accepted suggestions for implementing request validation, resident permissions, technician availability checks and repair request state transitions. I also used ChatGPT's help to review and improve the code, check the automated tests, verify the API responses and confirm that data persisted in SQLite after restarting the server. |
| What I rejected, and why | I did not implement a Web App or a real Messenger Bot integration because the current lab focuses on the API and database vertical slice. Instead, I kept the simulated notification and documented these limitations in the README. |
