-- Composite on (org_id, client_id)
-- Note: organizations and clients might need specific naming if client doesn't have org_id but in our schema it does.
CREATE INDEX idx_clients_org_client ON clients(org_id, id);

-- Composite on (org_id, reference_id) - assuming we query transactions often by reference and org
-- Since transaction links to client, we can index client_id and reference_id
CREATE INDEX idx_transactions_client_ref ON transactions(client_id, reference_id);

-- Composite on (org_id, status)
CREATE INDEX idx_transactions_client_status ON transactions(client_id, status);

-- Composite on (org_id, created_at)
CREATE INDEX idx_transactions_client_created ON transactions(client_id, created_at);

-- Partial indexes for active records
CREATE INDEX idx_exceptions_active ON exceptions(status) WHERE status = 'Open';

-- Indexes on foreign keys
CREATE INDEX idx_transactions_batch_id ON transactions(batch_id);
CREATE INDEX idx_reconciliation_runs_client_id ON reconciliation_runs(client_id);
CREATE INDEX idx_exceptions_run_id ON exceptions(run_id);
CREATE INDEX idx_exceptions_txn_id ON exceptions(transaction_id);
