# Lab 4 — Architecture

The model is one text file: [workspace.dsl](workspace.dsl) (Structurizr DSL). Both pictures below are **views of that one model**, exported from it.

## System context view

![System context view](context.svg)

## Container view

![Container view](containers.svg)

| Container | Technology | What it is responsible for |
|---|---|---|
| **Web App** | HTML, JavaScript | Provides the interface for residents and technicians to submit, view and manage repair requests. |
| **API** | Python | Validates repair requests, enforces business rules and manages repair request statuses. |
| **Database** | SQLite | Stores residents, technicians, repair requests, repair categories and dormitory locations. |

## ADR-001 — Enforce business rules in the API

**Status:** accepted

**Context.** When a resident submits a repair request, the system must validate the required information and check whether the resident is allowed to report a problem at the specified location. Only a technician can assign a request and change its status to InProgress or Completed. These rules must be enforced consistently.

**Decision.** The API validates repair requests, enforces business rules and controls repair request status transitions before saving changes to the database.

**Consequences.**

- ✓ Business rules are enforced centrally, making request validation and status management consistent.
- ✗ The API becomes responsible for additional validation and business logic, which makes it more complex.

**Alternatives that were rejected.** Implementing business rules only in the Web App was rejected because users could bypass interface validation. Keeping the rules in one place in the API provides more consistent enforcement.
