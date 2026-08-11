# FinOpsFlow Architecture

## System Overview
FinOpsFlow v2 is a scalable, multi-tenant financial operations platform designed to automate data ingestion, reconciliation, and reporting.

## Component Diagram
```text
  +-------------------+
  |   Web Frontend    |  (Vite + React/Vue)
  +---------+---------+
            | HTTP/REST
            v
  +-------------------+
  |    API Gateway    |  (FastAPI)
  +----+---------+----+
       |         |
       v         v
+--------+ +-----------+
| Worker | | App Logic |
|(Celery)| |(Services) |
+----+---+ +-----+-----+
     |           |
     v           v
  +-----+   +----------+
  |Redis|   |PostgreSQL|
  +-----+   +----------+
```

## Technology Stack
- **Frontend**: Node.js, Vite
- **Backend**: Python 3.12, FastAPI, SQLAlchemy
- **Task Queue**: Celery + Redis
- **Database**: PostgreSQL 16
- **Deployment**: Docker, Docker Compose

## Data Flow
1. Client uploads file (CSV/Excel).
2. API validates file and saves to blob/disk.
3. Celery worker picks up parsing task.
4. Parsed records enter `ingestion_batches`.
5. Reconciliation engine compares against target data.
6. Results stored in `reconciliation_results` and `exceptions`.

## Multi-tenant Isolation
- All tables have `org_id` or link to a table with `org_id`.
- Application level checks ensure users only query their `org_id`.

## Security Architecture
- JWT authentication.
- Passwords hashed with bcrypt.
- Role-based access control (Admin/User).

## Scalability Approach
- Stateless API scale horizontally.
- Async workers scale based on queue depth.
- PostgreSQL indexed for heavy analytics.
