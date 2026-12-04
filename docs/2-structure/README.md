# Lab 2 — Structure and data
## Class diagram (domain model)

```mermaid
classDiagram
    direction LR

    class Resident {
        name
        phone
    }

    class Technician {
        name
        specialty
        phone
    }

    class RepairRequest {
        description
        status : RepairRequestStatus
    }

    class RepairCategory {
        name
        description
    }

    class DormitoryLocation {
        name
        type
    }

    class RepairRequestStatus {
        <<enumeration>>
        Submitted
        Assigned
        InProgress
        Completed
        Cancelled
    }

    Resident "1" -- "0..*" RepairRequest : submits
    Technician "0..1" -- "0..*" RepairRequest : handles
    RepairCategory "1" -- "0..*" RepairRequest : classifies
    DormitoryLocation "1" -- "0..*" RepairRequest : concerns
    RepairRequest ..> RepairRequestStatus
```

How to read it:

- A Resident submits zero or many RepairRequests; each RepairRequest is submitted by exactly one Resident.
- A Technician handles zero or many RepairRequests; each RepairRequest is handled by zero or one Technician.
- A RepairCategory classifies zero or many RepairRequests; each RepairRequest belongs to exactly one RepairCategory.
- A DormitoryLocation concerns zero or many RepairRequests; each RepairRequest concerns exactly one DormitoryLocation.

A rule that the diagram cannot show:

- A Resident can create a RepairRequest only for their own dormitory room or a shared dormitory area. This rule will be enforced in the application code when a request is created.
## ERD

```mermaid
erDiagram
    first_classes ||--o{ second_classes : verb
    first_classes {
        integer id PK
        text attribute_one
        text attribute_two
    }
    second_classes {
        integer id PK
        integer first_class_id FK
        text attribute_one
        text status
    }
```

## From the class diagram to the ERD

| In the class diagram | In the ERD | Rule used |
|---|---|---|
| class `FirstClass` | table `first_classes` | a class becomes a table; its name is plural and lower-case |
| `FirstClass "1" -- "0..*" SecondClass` | `second_classes.first_class_id` FK | one-to-many: the foreign key is on the "many" side |
| _TODO_ | | |
| _TODO_ | | |

**A rule the ERD cannot express — and where it will be enforced:**

- _TODO_
