export interface User {
  id: string;
  email: string;
  full_name: string;
  role: string;
  org_id: string;
  org_name: string;
}

export interface Organization {
  id: string;
  name: string;
}

export interface Client {
  id: string;
  name: string;
  industry: string;
  status: string;
  contact_name: string;
  implementation_progress: number;
  match_rate: number;
}

export interface Requirement {
  id: string;
  client_id: string;
  code: string;
  title: string;
  priority: string;
  status: string;
  owner: string;
  due_date: string;
}

export interface ImplementationPhase {
  id: string;
  client_id: string;
  number: number;
  name: string;
  owner: string;
  status: string;
  completion_pct: number;
  start_date: string;
  end_date: string;
}

export interface DataSource {
  id: string;
  client_id: string;
  name: string;
  type: string;
  status: string;
}

export interface FieldMapping {
  id: string;
  client_id: string;
  source_field: string;
  target_field: string;
  status: string;
}

export interface BusinessRule {
  id: string;
  client_id: string;
  name: string;
  type: string;
  field: string;
  condition: string;
  threshold: string;
  status: string;
}

export interface Transaction {
  id: string;
  reference: string;
  amount: number;
  date: string;
  source: string;
}

export interface ReconciliationRun {
  id: string;
  client_id: string;
  date: string;
  status: string;
  matched: number;
  mismatched: number;
  missing: number;
  duplicates: number;
}

export interface ReconciliationResult {
  id: string;
  run_id: string;
  transaction_id: string;
  status: string;
  details: string;
}

export interface Exception {
  id: string;
  client_id: string;
  type: string;
  severity: string;
  status: string;
  date: string;
  details: string;
}

export interface ExceptionComment {
  id: string;
  exception_id: string;
  user: string;
  comment: string;
  date: string;
}

export interface UATTestCase {
  id: string;
  client_id: string;
  code: string;
  scenario: string;
  expected: string;
  actual: string;
  status: string;
  tester: string;
}

export interface AuditLog {
  id: string;
  timestamp: string;
  user: string;
  action: string;
  entity_type: string;
  entity_id: string;
  old_value: string;
  new_value: string;
}

export interface Notification {
  id: string;
  title: string;
  message: string;
  is_read: boolean;
  date: string;
}

export interface ValidationError {
  field: string;
  message: string;
}

export interface Report {
  id: string;
  client_id: string;
  name: string;
  type: string;
  date: string;
}

export interface DashboardSummary {
  total_clients: number;
  active_implementations: number;
  transactions_processed: number;
  match_rate: number;
  exception_rate: number;
  automation_rate: number;
}

export interface PaginatedResponse<T> {
  data: T[];
  total: number;
  page: number;
  page_size: number;
}
