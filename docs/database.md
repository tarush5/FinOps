# Database Documentation

## ER Diagram
```mermaid
erDiagram
    ORGANIZATIONS ||--o{ USERS : has
    ORGANIZATIONS ||--o{ CLIENTS : has
    CLIENTS ||--o{ REQUIREMENTS : has
    CLIENTS ||--o{ TRANSACTIONS : has
    TRANSACTIONS ||--o{ EXCEPTIONS : generates
```

## Tables
- `organizations`: Root tenant table.
- `users`: Identity and access.
- `clients`: Tenant sub-entities.
- `transactions`: Core financial records. NUMERIC(15,2) used for precision.
- `exceptions`: Identified mismatches.

## Indexing Strategy
- Composite indexes for multi-tenant isolation `(org_id, client_id)`.
- Foreign keys indexed.
- Status columns indexed partially for open records.

## Data Types Rationale
`NUMERIC(15,2)` is used for all monetary columns to avoid floating point precision errors common in financial calculations.
