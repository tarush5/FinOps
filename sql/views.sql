-- v_executive_dashboard
CREATE OR REPLACE VIEW v_executive_dashboard AS
SELECT 
    c.org_id,
    COUNT(DISTINCT c.id) as total_clients,
    COUNT(t.id) as total_transactions,
    SUM(t.amount) as total_volume
FROM clients c
LEFT JOIN transactions t ON c.id = t.client_id
GROUP BY c.org_id;

-- v_client_summary
CREATE OR REPLACE VIEW v_client_summary AS
SELECT 
    c.id as client_id,
    c.name,
    COUNT(t.id) as txns,
    COUNT(e.id) as exceptions
FROM clients c
LEFT JOIN transactions t ON c.id = t.client_id
LEFT JOIN exceptions e ON t.id = e.transaction_id
GROUP BY c.id, c.name;

-- v_reconciliation_summary
CREATE OR REPLACE VIEW v_reconciliation_summary AS
SELECT 
    run_id,
    COUNT(*) as total_results,
    SUM(CASE WHEN match_status = 'Matched' THEN 1 ELSE 0 END) as matches
FROM reconciliation_results
GROUP BY run_id;

-- v_exception_queue
CREATE OR REPLACE VIEW v_exception_queue AS
SELECT 
    e.id,
    e.exception_type,
    e.severity,
    e.status,
    t.reference_id,
    t.amount
FROM exceptions e
JOIN transactions t ON e.transaction_id = t.id
WHERE e.status = 'Open';

-- v_implementation_status
CREATE OR REPLACE VIEW v_implementation_status AS
SELECT 
    client_id,
    name as phase_name,
    status
FROM implementation_phases;

-- v_daily_operations
CREATE OR REPLACE VIEW v_daily_operations AS
SELECT 
    transaction_date,
    COUNT(*) as daily_txns,
    SUM(amount) as daily_volume
FROM transactions
GROUP BY transaction_date;

-- v_uat_summary
CREATE OR REPLACE VIEW v_uat_summary AS
SELECT 
    client_id,
    COUNT(*) as total_cases,
    SUM(CASE WHEN status = 'Passed' THEN 1 ELSE 0 END) as passed_cases
FROM uat_test_cases
GROUP BY client_id;

-- v_production_readiness
CREATE OR REPLACE VIEW v_production_readiness AS
SELECT 
    c.id as client_id,
    CASE WHEN u.passed_cases = u.total_cases AND u.total_cases > 0 THEN true ELSE false END as is_ready
FROM clients c
LEFT JOIN v_uat_summary u ON c.id = u.client_id;
