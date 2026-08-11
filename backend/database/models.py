from sqlalchemy import Column, String, Numeric, Enum, ForeignKey, Integer, DateTime, Boolean, JSON
from sqlalchemy.orm import relationship
from backend.database.connection import Base
import datetime
import uuid
import enum

def generate_uuid():
    return str(uuid.uuid4())

class RoleEnum(str, enum.Enum):
    ADMIN = "ADMIN"
    IMPLEMENTATION_MANAGER = "IMPLEMENTATION_MANAGER"
    IMPLEMENTATION_ENGINEER = "IMPLEMENTATION_ENGINEER"
    ANALYST = "ANALYST"
    VIEWER = "VIEWER"

class ClientStatusEnum(str, enum.Enum):
    DISCOVERY = "DISCOVERY"
    DATA_ASSESSMENT = "DATA_ASSESSMENT"
    MAPPING = "MAPPING"
    DEVELOPMENT = "DEVELOPMENT"
    UAT = "UAT"
    PRODUCTION_READY = "PRODUCTION_READY"
    LIVE = "LIVE"
    ON_HOLD = "ON_HOLD"
    COMPLETED = "COMPLETED"

class Organization(Base):
    __tablename__ = "organizations"
    id = Column(String, primary_key=True, default=generate_uuid, index=True)
    name = Column(String, nullable=False)
    slug = Column(String, unique=True, index=True)
    industry = Column(String)
    status = Column(String, default="ACTIVE")
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)
    clients = relationship("Client", back_populates="organization")

class User(Base):
    __tablename__ = "users"
    id = Column(String, primary_key=True, default=generate_uuid, index=True)
    org_id = Column(String, ForeignKey("organizations.id"), index=True)
    email = Column(String, unique=True, index=True)
    password_hash = Column(String)
    full_name = Column(String)
    role = Column(Enum(RoleEnum), default=RoleEnum.VIEWER)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    organization = relationship("Organization")

class Client(Base):
    __tablename__ = "clients"
    id = Column(String, primary_key=True, default=generate_uuid, index=True)
    org_id = Column(String, ForeignKey("organizations.id"), index=True)
    company_name = Column(String)
    industry = Column(String)
    contact_person = Column(String)
    contact_email = Column(String)
    contact_phone = Column(String)
    implementation_owner = Column(String)
    status = Column(Enum(ClientStatusEnum), default=ClientStatusEnum.DISCOVERY)
    go_live_date = Column(DateTime)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)
    organization = relationship("Organization", back_populates="clients")

class Requirement(Base):
    __tablename__ = "requirements"
    id = Column(String, primary_key=True, default=generate_uuid, index=True)
    org_id = Column(String, ForeignKey("organizations.id"), index=True)
    client_id = Column(String, ForeignKey("clients.id"), index=True)
    code = Column(String)
    title = Column(String)
    description = Column(String)
    business_objective = Column(String)
    priority = Column(String)
    stakeholder = Column(String)
    owner = Column(String)
    status = Column(String)
    acceptance_criteria = Column(String)
    due_date = Column(DateTime)
    notes = Column(String)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)

class Transaction(Base):
    __tablename__ = "transactions"
    id = Column(String, primary_key=True, default=generate_uuid, index=True)
    org_id = Column(String, ForeignKey("organizations.id"), index=True)
    client_id = Column(String, ForeignKey("clients.id"), index=True)
    batch_id = Column(String, index=True)
    reference_id = Column(String, index=True)
    source = Column(String)
    amount = Column(Numeric(15,2))
    currency = Column(String, default="INR")
    transaction_date = Column(DateTime)
    status = Column(String)
    counterparty = Column(String)
    payment_method = Column(String)
    category = Column(String)
    raw_data = Column(JSON)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

class ExceptionModel(Base):
    __tablename__ = "exceptions"
    id = Column(String, primary_key=True, default=generate_uuid, index=True)
    org_id = Column(String, ForeignKey("organizations.id"), index=True)
    client_id = Column(String, ForeignKey("clients.id"), index=True)
    exception_code = Column(String)
    reference_id = Column(String, index=True)
    exception_type = Column(String)
    expected_amount = Column(Numeric(15,2))
    actual_amount = Column(Numeric(15,2))
    difference = Column(Numeric(15,2))
    severity = Column(String)
    status = Column(String)
    assigned_to = Column(String)
    resolution_notes = Column(String)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    resolved_at = Column(DateTime)

# ADDED 16 MISSING MODELS
class ImplementationPhase(Base):
    __tablename__ = "implementation_phases"
    id = Column(String, primary_key=True, default=generate_uuid, index=True)
    client_id = Column(String, ForeignKey("clients.id"), index=True)
    phase_number = Column(Integer)
    phase_name = Column(String)
    description = Column(String)
    owner = Column(String)
    status = Column(String)
    start_date = Column(DateTime)
    due_date = Column(DateTime)
    completed_date = Column(DateTime)
    completion_pct = Column(Integer)
    dependencies = Column(String)
    notes = Column(String)

class DataSource(Base):
    __tablename__ = "data_sources"
    id = Column(String, primary_key=True, default=generate_uuid, index=True)
    org_id = Column(String, ForeignKey("organizations.id"), index=True)
    client_id = Column(String, ForeignKey("clients.id"), index=True)
    name = Column(String)
    source_type = Column(String)
    provider = Column(String)
    description = Column(String)
    frequency = Column(String)
    status = Column(String)
    config = Column(JSON)
    last_sync = Column(DateTime)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

class FieldMapping(Base):
    __tablename__ = "field_mappings"
    id = Column(String, primary_key=True, default=generate_uuid, index=True)
    org_id = Column(String, ForeignKey("organizations.id"), index=True)
    client_id = Column(String, ForeignKey("clients.id"), index=True)
    data_source_id = Column(String)
    source_field = Column(String)
    target_field = Column(String)
    transformation_rule = Column(String)
    is_active = Column(Boolean)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

class BusinessRule(Base):
    __tablename__ = "business_rules"
    id = Column(String, primary_key=True, default=generate_uuid, index=True)
    org_id = Column(String, ForeignKey("organizations.id"), index=True)
    client_id = Column(String, ForeignKey("clients.id"), index=True)
    rule_name = Column(String)
    rule_type = Column(String)
    field = Column(String)
    condition = Column(String)
    threshold = Column(Numeric(15,2))
    action = Column(String)
    is_active = Column(Boolean)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

class IngestionBatch(Base):
    __tablename__ = "ingestion_batches"
    id = Column(String, primary_key=True, default=generate_uuid, index=True)
    org_id = Column(String, ForeignKey("organizations.id"), index=True)
    client_id = Column(String, ForeignKey("clients.id"), index=True)
    data_source_id = Column(String)
    filename = Column(String)
    file_type = Column(String)
    record_count = Column(Integer)
    valid_count = Column(Integer)
    invalid_count = Column(Integer)
    detected_schema = Column(JSON)
    status = Column(String)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

class ReconciliationRun(Base):
    __tablename__ = "reconciliation_runs"
    id = Column(String, primary_key=True, default=generate_uuid, index=True)
    org_id = Column(String, ForeignKey("organizations.id"), index=True)
    client_id = Column(String, ForeignKey("clients.id"), index=True)
    run_date = Column(DateTime)
    total_records = Column(Integer)
    matched = Column(Integer)
    mismatched = Column(Integer)
    missing = Column(Integer)
    duplicates = Column(Integer)
    match_rate = Column(Numeric(5,2))
    processing_time_seconds = Column(Integer)
    status = Column(String)
    created_by = Column(String)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

class ReconciliationResult(Base):
    __tablename__ = "reconciliation_results"
    id = Column(String, primary_key=True, default=generate_uuid, index=True)
    run_id = Column(String, ForeignKey("reconciliation_runs.id"), index=True)
    org_id = Column(String)
    reference_id = Column(String)
    bank_amount = Column(Numeric(15,2))
    gateway_amount = Column(Numeric(15,2))
    erp_amount = Column(Numeric(15,2))
    variance = Column(Numeric(15,2))
    match_status = Column(String)
    bank_date = Column(DateTime)
    gateway_date = Column(DateTime)
    erp_date = Column(DateTime)
    notes = Column(String)

class ExceptionComment(Base):
    __tablename__ = "exception_comments"
    id = Column(String, primary_key=True, default=generate_uuid, index=True)
    exception_id = Column(String, ForeignKey("exceptions.id"), index=True)
    user_id = Column(String, ForeignKey("users.id"))
    comment = Column(String)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

class ValidationError(Base):
    __tablename__ = "validation_errors"
    id = Column(String, primary_key=True, default=generate_uuid, index=True)
    batch_id = Column(String, ForeignKey("ingestion_batches.id"), index=True)
    record_index = Column(Integer)
    column = Column(String)
    value = Column(String)
    rule = Column(String)
    error_message = Column(String)
    severity = Column(String)

class TransformationRule(Base):
    __tablename__ = "transformation_rules"
    id = Column(String, primary_key=True, default=generate_uuid, index=True)
    org_id = Column(String, ForeignKey("organizations.id"), index=True)
    client_id = Column(String, ForeignKey("clients.id"), index=True)
    rule_name = Column(String)
    operation = Column(String)
    source_column = Column(String)
    target_column = Column(String)
    config = Column(JSON)
    priority = Column(Integer)
    is_active = Column(Boolean)

class UATTestCase(Base):
    __tablename__ = "uat_test_cases"
    id = Column(String, primary_key=True, default=generate_uuid, index=True)
    org_id = Column(String, ForeignKey("organizations.id"), index=True)
    client_id = Column(String, ForeignKey("clients.id"), index=True)
    requirement_id = Column(String, ForeignKey("requirements.id"))
    test_code = Column(String)
    scenario = Column(String)
    input_description = Column(String)
    expected_result = Column(String)
    actual_result = Column(String)
    status = Column(String)
    tester = Column(String)
    tested_date = Column(DateTime)
    notes = Column(String)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

class Report(Base):
    __tablename__ = "reports"
    id = Column(String, primary_key=True, default=generate_uuid, index=True)
    org_id = Column(String, ForeignKey("organizations.id"), index=True)
    client_id = Column(String, ForeignKey("clients.id"), index=True)
    report_type = Column(String)
    file_path = Column(String)
    file_name = Column(String)
    generated_by = Column(String)
    status = Column(String)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

class AuditLog(Base):
    __tablename__ = "audit_logs"
    id = Column(String, primary_key=True, default=generate_uuid, index=True)
    org_id = Column(String, ForeignKey("organizations.id"), index=True)
    user_id = Column(String)
    action = Column(String)
    entity_type = Column(String)
    entity_id = Column(String)
    old_value = Column(JSON)
    new_value = Column(JSON)
    ip_address = Column(String)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

class Notification(Base):
    __tablename__ = "notifications"
    id = Column(String, primary_key=True, default=generate_uuid, index=True)
    org_id = Column(String, ForeignKey("organizations.id"), index=True)
    user_id = Column(String)
    title = Column(String)
    message = Column(String)
    notification_type = Column(String)
    entity_type = Column(String)
    entity_id = Column(String)
    is_read = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

class IndustryTemplate(Base):
    __tablename__ = "industry_templates"
    id = Column(String, primary_key=True, default=generate_uuid, index=True)
    industry = Column(String)
    name = Column(String)
    description = Column(String)
    required_sources = Column(JSON)
    default_fields = Column(JSON)
    default_rules = Column(JSON)
    reconciliation_config = Column(JSON)

class AutomationRun(Base):
    __tablename__ = "automation_runs"
    id = Column(String, primary_key=True, default=generate_uuid, index=True)
    org_id = Column(String, ForeignKey("organizations.id"), index=True)
    client_id = Column(String, ForeignKey("clients.id"), index=True)
    run_type = Column(String)
    steps = Column(JSON)
    total_duration_seconds = Column(Integer)
    records_processed = Column(Integer)
    exceptions_found = Column(Integer)
    status = Column(String)
    triggered_by = Column(String)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
