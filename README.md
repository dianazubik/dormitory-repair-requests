# Dormitory Repair Requests

Dormitory Repair Requests is a system for managing repair requests in a student dormitory. It is used by residents who report maintenance problems and technicians who handle repair tasks. Residents can submit requests for problems such as broken lights, damaged furniture, or plumbing issues. Today, these problems are often reported verbally or through messages, which can result in lost requests, delayed repairs, and difficulties tracking their progress. The system provides a centralized way to manage repair requests and monitor their status.

| | |
|---|---|
| **Author** | Zubyk Diana, IPZ-32 |
| **Roles** | Resident, Technician |
| **Main use case** | Submit Repair Request |
| **Entity with a life cycle** | Repair Request: Submitted → Assigned → In Progress → Completed or Cancelled |
| **External system** | Messenger Bot |

## Labs

| Lab | What is in it | Page |
|---|---|---|
| 1 — Requirements | use case diagram; the specification of one use case | [docs/1-requirements](docs/1-requirements/README.md) |
| 2 — Structure and data | class diagram; ERD; how one maps to the other | [docs/2-structure](docs/2-structure/README.md) |
| 3 — Behavior | one sequence diagram; one state machine with its state-event table | [docs/3-behavior](docs/3-behavior/README.md) |
| 4 — Architecture | C4 model: system context and container views; one decision record | [docs/4-architecture](docs/4-architecture/README.md) |
| 5 — Build and check | the code of the main use case, and the code compared with the models | [docs/5-build](docs/5-build/README.md) |

How AI was used: [docs/ai-log.md](docs/ai-log.md).

## Business rules

The rules of your subject area that the system must keep, whoever uses it.

| # | Rule |
|---|---|
| BR-1 | A resident can create a repair request only for their own dormitory room or a shared dormitory area. |
| BR-2 | Only a technician can assign a repair request and change its status to In Progress or Completed. |
| BR-3 | A repair request can be assigned only to an available technician. |
| BR-4 | A resident can cancel their own repair request only while its status is Submitted or Assigned. |
