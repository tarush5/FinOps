-- Analytics queries

-- 1. Daily match rate trends with 7-day rolling average
WITH DailyStats AS (
    SELECT 
        transaction_date,
        COUNT(CASE WHEN status = 'Matched' THEN 1 END) * 100.0 / NULLIF(COUNT(*), 0) as daily_rate
    FROM transactions
    GROUP BY transaction_date
)
SELECT 
    transaction_date,
    daily_rate,
    AVG(daily_rate) OVER(ORDER BY transaction_date ROWS BETWEEN 6 PRECEDING AND CURRENT ROW) as rolling_7d_rate
FROM DailyStats;

-- 2. Exception distribution by type and severity with GROUPING SETS
SELECT 
    exception_type,
    severity,
    COUNT(*) as count
FROM exceptions
GROUP BY GROUPING SETS ((exception_type, severity), (exception_type), (severity), ());

-- 3. Top exceptions by value
SELECT 
    e.id as exception_id,
    t.amount
FROM exceptions e
JOIN transactions t ON e.transaction_id = t.id
ORDER BY t.amount DESC NULLS LAST
LIMIT 10;

-- 4. Payment method breakdown with percentages
WITH MethodCounts AS (
    SELECT 
        status as method_type, -- mocking payment method using status
        COUNT(*) as cnt
    FROM transactions
    GROUP BY status
)
SELECT 
    method_type,
    cnt,
    cnt * 100.0 / (SELECT SUM(cnt) FROM MethodCounts) as percentage
FROM MethodCounts;

-- 5. Monthly reconciliation performance
SELECT 
    DATE_TRUNC('month', created_at) as month,
    COUNT(*) as total_runs,
    AVG(EXTRACT(EPOCH FROM (end_time - start_time))) as avg_duration_seconds
FROM reconciliation_runs
GROUP BY DATE_TRUNC('month', created_at);

-- 6. SLA breach analysis (open > 48h)
SELECT 
    id,
    exception_type,
    created_at,
    CURRENT_TIMESTAMP - created_at as open_duration
FROM exceptions
WHERE status = 'Open' 
AND created_at < CURRENT_TIMESTAMP - INTERVAL '48 hours';

-- 7. Client comparison dashboard
SELECT 
    c.name,
    COUNT(t.id) as total_txns,
    SUM(t.amount) as total_volume,
    COUNT(e.id) as exception_count
FROM clients c
LEFT JOIN transactions t ON c.id = t.client_id
LEFT JOIN exceptions e ON t.id = e.transaction_id
GROUP BY c.name;

-- 8. Processing throughput metrics
SELECT 
    DATE_TRUNC('hour', created_at) as process_hour,
    COUNT(*) as records_processed,
    SUM(row_count) as total_rows
FROM ingestion_batches
GROUP BY DATE_TRUNC('hour', created_at);
