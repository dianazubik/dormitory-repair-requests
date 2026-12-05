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
    is_available : Boolean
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
    Resident "0..1" -- "0..*" DormitoryLocation : owns
    RepairRequest ..> RepairRequestStatus
```

### How to read it

- A Resident submits zero or many RepairRequests; each RepairRequest is submitted by exactly one Resident.
- A Technician handles zero or many RepairRequests; each RepairRequest is handled by zero or one Technician.
- A RepairCategory classifies zero or many RepairRequests; each RepairRequest belongs to exactly one RepairCategory.
- A DormitoryLocation concerns zero or many RepairRequests; each RepairRequest concerns exactly one DormitoryLocation.
- A Resident can own zero or many DormitoryLocations; each DormitoryLocation belongs to zero or one Resident. Shared areas do not have an individual owner.

## ERD

```mermaid
erDiagram
    residents ||--o{ repair_requests : submits
    technicians o|--o{ repair_requests : handles
    repair_categories ||--o{ repair_requests : classifies
    dormitory_locations ||--o{ repair_requests : concerns
    residents o|--o{ dormitory_locations : owns

    residents {
        integer id PK
        text name
        text phone
    }

   technicians {
    integer id PK
    text name
    text specialty
    text phone
    integer is_available
    }

    repair_categories {
        integer id PK
        text name
        text description
    }

    dormitory_locations {
        integer id PK
        text name
        text type
        integer resident_id FK
    }

    repair_requests {
        integer id PK
        integer resident_id FK
        integer technician_id FK
        integer repair_category_id FK
        integer dormitory_location_id FK
        text description
        text status
    }
```

## From the class diagram to the ERD

| In the class diagram | In the ERD | Rule used |
|---|---|---|
| class `Resident` | table `residents` | a class becomes a table; its name is plural and lower-case |
| class `Technician` | table `technicians` | a class becomes a table; its name is plural and lower-case |
| `Technician.is_available` | `technicians.is_available` | a Boolean attribute is stored as an integer in SQLite: 1 means available, 0 means unavailable |
| class `RepairRequest` | table `repair_requests` | a class becomes a table; its name is plural and lower-case |
| class `RepairCategory` | table `repair_categories` | a class becomes a table; its name is plural and lower-case |
| class `DormitoryLocation` | table `dormitory_locations` | a class becomes a table; its name is plural and lower-case |
| `Resident "1" -- "0..*"` `RepairRequest` | `repair_requests.resident_id` FK | one-to-many: the foreign key is on the "many" side |
| `Technician "0..1" -- "0..*"` `RepairRequest` | `repair_requests.technician_id` FK | one-to-many: the foreign key is on the "many" side; it can be nullable |
| `RepairCategory "1" -- "0..*"` `RepairRequest` | `repair_requests.repair_category_id` FK | one-to-many: the foreign key is on the "many" side |
| `DormitoryLocation "1" -- "0..*"` `RepairRequest` | `repair_requests.dormitory_location_id` FK | one-to-many: the foreign key is on the "many" side |
| `Resident "0..1" -- "0..*"` `DormitoryLocation` | `dormitory_locations.resident_id` FK | one-to-many: the foreign key is on the "many" side; it can be nullable for shared areas |
| enumeration `RepairRequestStatus` | `repair_requests.status` | an enumeration becomes a text column with a fixed list of allowed values |

**A rule the ERD cannot fully express — and where it will be enforced:**

- A Resident can create a RepairRequest only for their own dormitory room or a shared dormitory area. The application code checks that the resident owns the selected room or that the selected location is shared.
