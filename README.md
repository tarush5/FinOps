# FinOpsFlow — Enterprise Financial Operations Automation & Reconciliation Platform

> A production-grade SaaS platform that automates enterprise financial data ingestion, multi-source reconciliation, exception management, implementation tracking, and regulatory reporting using **Python**, **SQL**, **Excel**, and **PostgreSQL**.

---

## 🎯 Overview

FinOpsFlow is a comprehensive financial operations automation platform designed for implementation teams managing complex enterprise client onboarding, data reconciliation, and operational workflows. The platform supports multi-tenant isolation, role-based access control, and industry-specific templates.

### Core Capabilities

| Capability | Description |
|---|---|
| **Data Ingestion Engine** | Upload and parse Excel (.xlsx) and CSV files with automatic schema detection, validation, and error reporting |
| **3-Way Reconciliation** | Match transactions across Bank Statements, Payment Gateways, and ERP Ledgers using configurable tolerance rules |
| **Exception Triage** | Automated exception detection with severity classification, escalation workflows, and resolution tracking |
| **Implementation Roadmap** | 12-phase structured client onboarding lifecycle from Discovery through Go-Live |
| **Client Requirements Tracker** | Capture, analyze, and track business requirements with traceability to test cases |
| **Multi-Tab Excel Reporting** | Generate 8-tab styled Excel workbooks (Executive Summary, Matched, Mismatched, Missing, Duplicates, Exceptions, Validation Errors, Audit Log) |
| **UAT & Production Readiness** | Automated test case management and 10-point go-live gate validation |
| **Audit Logging** | Complete audit trail for compliance and traceability |

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│                        FinOpsFlow SaaS Platform                        │
├──────────────────┬──────────────────────┬───────────────────────────────┤
│     Frontend     │       Backend        │      Database & SQL           │
│   React 18 + TS  │    Python FastAPI     │    PostgreSQL / SQLite       │
│  Vite + Tailwind │   SQLAlchemy ORM     │     22 Core Tables           │
│    lucide-react  │  Pandas + OpenPyXL   │   NUMERIC(15,2) Precision    │
│     Recharts     │   JWT + bcrypt RBAC  │   Multi-Tenant Isolation     │
└──────────────────┴──────────────────────┴───────────────────────────────┘
```

### Technology Stack

- **Frontend**: React 18, TypeScript, Vite, Tailwind CSS v4, Recharts, lucide-react
- **Backend**: Python 3.12, FastAPI, SQLAlchemy 2.0, Pandas, OpenPyXL, PyJWT, bcrypt
- **Database**: PostgreSQL (production) / SQLite (development)
- **Infrastructure**: Docker, Docker Compose, Redis (task queue)

---

## 📂 Project Structure

```
finops-flow/
├── backend/
│   ├── api/                    # 21 REST API router modules
│   │   ├── auth.py             # JWT registration, login, user profile
│   │   ├── clients.py          # Client CRUD & onboarding
│   │   ├── requirements.py     # Business requirements management
│   │   ├── implementation.py   # 12-phase implementation tracking
│   │   ├── data_sources.py     # Data source configuration
│   │   ├── ingestion.py        # Excel/CSV upload & parsing engine
│   │   ├── mapping.py          # Field mapping rules
│   │   ├── business_rules.py   # Tolerance & matching rule config
│   │   ├── reconciliation.py   # 3-way reconciliation engine
│   │   ├── exceptions.py       # Exception triage & resolution
│   │   ├── reports.py          # 8-tab Excel report generator
│   │   ├── uat.py              # UAT test case management
│   │   ├── production_readiness.py  # Go-live gate validation
│   │   ├── dashboard.py        # Executive dashboard metrics
│   │   ├── analytics.py        # Financial analytics queries
│   │   ├── audit.py            # Audit log viewer
│   │   ├── notifications.py    # Notification center
│   │   ├── search.py           # Global search
│   │   ├── automation.py       # Automation run history
│   │   ├── sql_studio.py       # SQL query interface
│   │   ├── templates.py        # Industry templates
│   │   └── middleware.py       # Auth & tenant isolation middleware
│   ├── database/
│   │   ├── connection.py       # SQLAlchemy engine & session factory
│   │   ├── models.py           # 22 SQLAlchemy ORM models
│   │   └── init_db.py          # Database initialization & seeder
│   ├── schemas/
│   │   ├── auth.py             # Pydantic auth models
│   │   ├── clients.py          # Pydantic client models
│   │   └── common.py           # Shared response models
│   ├── config.py               # Environment settings
│   └── main.py                 # FastAPI application entry point
├── frontend/
│   └── src/
│       ├── pages/              # All application pages
│       │   ├── client/         # 11 client workspace sub-pages
│       │   ├── DashboardPage.tsx
│       │   ├── LoginPage.tsx
│       │   └── ...             # 10+ global pages
│       ├── components/         # Shared UI components
│       ├── App.tsx             # Router & layout
│       └── main.tsx            # Application entry point
├── sql/
│   ├── schema.sql              # DDL for all 22 tables
│   ├── seed.sql                # Demo data (500+ transactions)
│   ├── reconciliation.sql      # 8 CTE-based reconciliation queries
│   ├── analytics.sql           # 8 BI queries with window functions
│   ├── indexes.sql             # Composite multi-tenant indexes
│   ├── views.sql               # 8 operational database views
│   └── stored_procedures.sql   # Automation stored procedures
├── docs/
│   ├── architecture.md         # System architecture overview
│   ├── database.md             # Database schema documentation
│   ├── api.md                  # API endpoint reference
│   ├── reconciliation.md       # Reconciliation engine guide
│   ├── implementation-roadmap.md  # 12-phase lifecycle
│   ├── client-onboarding.md    # Client setup guide
│   ├── sql.md                  # SQL query documentation
│   └── uat.md                  # UAT testing guide
├── tests/
│   ├── conftest.py             # Pytest fixtures & test DB setup
│   ├── test_auth.py            # Authentication tests (6 tests)
│   ├── test_clients.py         # Client CRUD tests (6 tests)
│   ├── test_exceptions.py      # Exception management tests (4 tests)
│   ├── test_ingestion.py       # File upload tests (5 tests)
│   ├── test_reconciliation.py  # Reconciliation engine tests (6 tests)
│   ├── test_reports.py         # Report generation tests (2 tests)
│   ├── test_requirements.py    # Requirements tests (3 tests)
│   └── test_tenant_isolation.py  # Security isolation tests (3 tests)
├── docker-compose.yml          # 5-container orchestration
├── Dockerfile.backend          # Backend container
├── Dockerfile.frontend         # Frontend container
├── requirements.txt            # Python dependencies
└── .env.example                # Environment variable template
```

---

## 🚀 Quick Start

### Prerequisites
- Python 3.12+
- Node.js 18+
- PostgreSQL 15+ (optional, SQLite used by default)

### 1. Clone & Setup
```bash
cd finops-flow
cp .env.example .env
pip install -r requirements.txt
```

### 2. Start Backend Server
```bash
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
```
- **Swagger API Docs**: http://127.0.0.1:8000/docs
- **Health Check**: http://127.0.0.1:8000/api/health

### 3. Start Frontend Application
```bash
cd frontend
npm install
npm run dev
```
- **Web App**: http://localhost:5173

### 4. Login
- **Email**: Register a new account or use seeded admin
- **Password**: `password123`

### Docker Deployment
```bash
docker-compose up --build
```

---

## 🧪 Testing

```bash
# Run all 35 tests
python -m pytest

# Run with verbose output
python -m pytest -v

# Run specific test module
python -m pytest tests/test_reconciliation.py
```

### Test Coverage

| Test Module | Tests | Coverage |
|---|:---:|---|
| `test_auth.py` | 6 | Registration, login, duplicate detection, JWT validation |
| `test_clients.py` | 6 | CRUD operations, detail views, tenant filtering |
| `test_exceptions.py` | 4 | Exception listing, resolution, escalation, comments |
| `test_ingestion.py` | 5 | Excel upload, CSV upload, format validation, empty files |
| `test_reconciliation.py` | 6 | CTE matching, tolerance, missing/duplicate detection |
| `test_reports.py` | 2 | Multi-tab Excel generation & download |
| `test_requirements.py` | 3 | CRUD with status update workflows |
| `test_tenant_isolation.py` | 3 | Cross-tenant security boundary enforcement |
| **Total** | **35** | **100% pass rate** |

---

## 🔐 Security

- **Authentication**: JWT tokens with configurable expiration
- **Password Hashing**: bcrypt with salt rounds
- **Role-Based Access Control**: 5-tier hierarchy (Admin → Implementation Manager → Implementation Engineer → Analyst → Viewer)
- **Multi-Tenant Isolation**: Organization-scoped data access enforced at middleware level
- **CORS Configuration**: Configurable allowed origins

---

## 💰 Financial Precision

All monetary calculations use **`NUMERIC(15,2)`** (Python `Decimal`) to eliminate floating-point arithmetic errors. This applies to:
- Transaction amounts
- Reconciliation variances
- Exception difference calculations
- Report aggregations

---

## 📊 SQL Engineering

The `sql/` directory contains production-grade queries demonstrating:
- **3-Way CTE Reconciliation**: Cross-source matching with `FULL OUTER JOIN` and tolerance bands
- **Window Functions**: `LAG`/`LEAD` for settlement analysis, `ROW_NUMBER` for deduplication
- **Rolling Averages**: 7-day and 30-day moving averages for trend analysis
- **GROUPING SETS**: Multi-dimensional aggregation for executive dashboards
- **Composite Indexes**: Multi-tenant query optimization patterns

---

## 📄 License

MIT License — Built for demonstration and educational purposes.
