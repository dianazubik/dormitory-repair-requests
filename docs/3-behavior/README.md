# Lab 3 — Behavior

## Sequence diagram: UC1 Submit Repair Request

```mermaid
sequenceDiagram
    actor Resident
    participant Web as Web App
    participant API
    participant DB as Database
    participant Bot as Messenger Bot

    Resident->>Web: submit repair details (step 1)
    Web->>API: POST /repair-requests
    API->>API: validate required information and location permission (step 2)

    alt required information is missing or incorrect
        API-->>Web: 400 Bad Request, with validation errors
        Web-->>Resident: asks to correct the information
    else resident is not allowed at the location
        API-->>Web: 403 Forbidden, with the reason
        Web-->>Resident: shows the reason
    else information is valid and location is allowed
        API->>DB: create repair request with status Submitted (step 3)
        DB-->>API: saved request and identifier
        API->>Bot: send new repair request notification (step 4)
        alt notification sent
            Bot-->>API: notification sent
        else Messenger Bot is unavailable
            Bot-->>API: delivery failed
            API->>DB: record that notification was not sent
            DB-->>API: notification failure recorded
        end
        API-->>Web: 201 Created, with request identifier and status
        Web-->>Resident: confirms request creation (step 5)
    end
```

How it follows the use case:

| Use case | In the diagram |
|---|---|
| steps 1–2: resident provides repair details; system validates information and location | `submit repair details`, `POST /repair-requests`, validation |
| step 3: system creates the repair request with status Submitted | `create repair request with status Submitted` |
| step 4: system sends notification to the technician | `send new repair request notification` |
| step 5: system confirms creation and provides identifier and status | `201 Created`, `confirms request creation` |
| extension 2a: required information is missing or incorrect | first branch of `alt`: `400 Bad Request` |
| extension 2b: resident is not allowed at the location | second branch of `alt`: `403 Forbidden` |
| extension 4a: Messenger Bot is unavailable | nested `alt`: notification failure is recorded in the database |

## State machine: RepairRequest

```mermaid
stateDiagram-v2
    direction TB

    [*] --> Submitted : submit / save request

    Submitted --> Assigned : assign [technician is available]
    Submitted --> Cancelled : cancel

    Assigned --> InProgress : start repair
    Assigned --> Cancelled : cancel

    InProgress --> Completed : complete repair

Completed --> Completed : complete repair / ignore duplicate event
Completed --> [*]
Cancelled --> [*]
```
The states are the values of the enumeration in the [class diagram](../2-structure/README.md).

## State-event table

Every state meets every event. A cell says what happens: **→ State** (a transition), **reject** (the user gets an error, nothing changes), **ignore** (nothing changes, no error) or **n/a** (the event cannot occur in this state). No cell stays empty.

| State \ Event | assign | start repair | complete repair | cancel |
|---|---|---|---|---|
| **Submitted** | → Assigned, if technician is available; else reject | reject | reject | → Cancelled |
| **Assigned** | reject | → InProgress | reject | → Cancelled |
| **InProgress** | reject | reject | → Completed | reject |
| **Completed** | reject | reject | ignore | reject |
| **Cancelled** | reject | reject |  reject | reject |

## Findings

| # | Cell | What the table showed | Decision |
|---|---|---|---|
| **F1** | Cancelled × complete repair | A technician may send a delayed completion event after a repair request has already been cancelled. | Reject the event and keep the request in the Cancelled state. No transition is added to the state machine. |
## Tests that follow from the model (optional now — you automate at least one in Lab 5)

| Test | Events | Expected | Covers |
|---|---|---|---|
| TC1 | assign, start repair, complete repair | Submitted → Assigned → InProgress → Completed | the main path |
| TC2 | start repair while in Submitted | Request remains in Submitted; event is rejected | a "reject" cell |
