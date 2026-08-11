-- Stored procedures (Using generic SQL / PostgreSQL PL/pgSQL syntax)

-- Batch reconciliation execution
CREATE OR REPLACE FUNCTION sp_batch_reconciliation(p_client_id VARCHAR) RETURNS VOID AS $$
BEGIN
    -- Dummy logic
    UPDATE transactions SET status = 'Matched' WHERE client_id = p_client_id AND status = 'Pending';
END;
$$ LANGUAGE plpgsql;

-- Auto-triage exception classification
CREATE OR REPLACE FUNCTION sp_auto_triage() RETURNS VOID AS $$
BEGIN
    UPDATE exceptions 
    SET severity = 'High' 
    WHERE exception_type = 'Amount Mismatch' AND status = 'Open';
END;
$$ LANGUAGE plpgsql;

-- Daily summary generation
CREATE OR REPLACE FUNCTION sp_generate_daily_summary() RETURNS VOID AS $$
BEGIN
    -- Could insert into a summary table
    -- INSERT INTO daily_summaries (date, total) SELECT CURRENT_DATE, count(*) from transactions;
END;
$$ LANGUAGE plpgsql;

-- Exception escalation (open > 72h)
CREATE OR REPLACE FUNCTION sp_escalate_exceptions() RETURNS VOID AS $$
BEGIN
    UPDATE exceptions
    SET severity = 'Critical'
    WHERE status = 'Open' AND created_at < CURRENT_TIMESTAMP - INTERVAL '72 hours';
END;
$$ LANGUAGE plpgsql;

-- UAT completion calculation
CREATE OR REPLACE FUNCTION sp_calc_uat_completion(p_client_id VARCHAR) RETURNS NUMERIC AS $$
DECLARE
    total INT;
    passed INT;
BEGIN
    SELECT COUNT(*) INTO total FROM uat_test_cases WHERE client_id = p_client_id;
    SELECT COUNT(*) INTO passed FROM uat_test_cases WHERE client_id = p_client_id AND status = 'Passed';
    IF total = 0 THEN RETURN 0; END IF;
    RETURN (passed * 100.0) / total;
END;
$$ LANGUAGE plpgsql;
