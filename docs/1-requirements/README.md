# Lab 1 — Requirements

## Use case diagram

![Use case diagram](use-case-diagram.svg)

Source: [use-case-diagram.puml](use-case-diagram.puml)

| Actor | Kind | What they want from the system |
|---|---|---|
| **Resident** | primary, a person | Submit a repair request, view its status, and cancel their own request. |
| **Technician** | primary, a person | View repair requests, assign requests, and update their status. |
| **Messenger Bot** | supporting, an external system | Send notifications about new repair requests and status changes. |

## Use case specification: UC1 Submit Repair Request

| Field | Content |
|---|---|
| **Primary actor** | Resident |
| **Level** | user goal |
| **Precondition** | The resident is registered in the system and has a dormitory room or access to a shared dormitory area. |
| **Success guarantee** | A new repair request is stored in the system with the status Submitted and has a unique identifier. |

**Main success scenario**

1. Resident provides information about the repair problem, including the location, repair category, and problem description.
2. System checks that all required information is provided and that the resident is allowed to report a problem at the specified location.
3. System creates a new repair request and assigns it the status Submitted.
4. System sends a notification about the new repair request to the technician through Messenger Bot.
5. System confirms that the repair request has been created and provides its identifier and current status to the resident.

**Extensions**

- **2a.** Some required information is missing or incorrect:
  System informs the resident about the missing or incorrect information and asks them to correct it. The use case continues at step 1.

- **2b.** The resident is not allowed to submit a request for the specified location:
  System refuses to create the repair request and explains the reason. The use case ends.

- **4a.** Messenger Bot is unavailable or does not respond:
  System keeps the created repair request and records that the notification has not been sent. The use case continues at step 5.

**Words used above.**

- **Repair request** — a record describing a maintenance problem that needs to be fixed in a dormitory.
- **Resident** — a person who lives in the dormitory and can submit repair requests.
- **Technician** — a person responsible for handling and completing repair requests.
- **Submitted** — the initial status of a newly created repair request.
- **Shared dormitory area** — a common area used by dormitory residents, such as a corridor or kitchen.
