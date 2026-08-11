-- Complex reconciliation queries

-- 1. 3-way FULL OUTER JOIN reconciliation CTE
WITH SourceA AS (
    SELECT reference_id, amount FROM transactions WHERE batch_id = 'batch-1'
),
SourceB AS (
    SELECT reference_id, amount FROM transactions WHERE batch_id = 'batch-2'
),
SourceC AS (
    SELECT reference_id, amount FROM transactions WHERE batch_id = 'batch-3'
)
SELECT 
    COALESCE(A.reference_id, B.reference_id, C.reference_id) as ref_id,
    A.amount as amt_A, B.amount as amt_B, C.amount as amt_C
FROM SourceA A
FULL OUTER JOIN SourceB B ON A.reference_id = B.reference_id
FULL OUTER JOIN SourceC C ON COALESCE(A.reference_id, B.reference_id) = C.reference_id;

-- 2. ROW_NUMBER() for duplicate detection
WITH RankedTxns AS (
    SELECT 
        id, 
        reference_id, 
        amount,
        ROW_NUMBER() OVER(PARTITION BY reference_id, amount ORDER BY created_at) as rn
    FROM transactions
)
SELECT * FROM RankedTxns WHERE rn > 1;

-- 3. LAG()/LEAD() for settlement timing
SELECT 
    id, 
    transaction_date,
    amount,
    LAG(transaction_date) OVER(PARTITION BY client_id ORDER BY transaction_date) as prev_date,
    transaction_date - LAG(transaction_date) OVER(PARTITION BY client_id ORDER BY transaction_date) as days_since_last
FROM transactions;

-- 4. CASE WHEN for 9-category classification
SELECT 
    id,
    CASE 
        WHEN amount = 0 THEN 'Zero Amount'
        WHEN amount < 10 THEN 'Micro'
        WHEN amount >= 10 AND amount < 100 THEN 'Small'
        WHEN amount >= 100 AND amount < 1000 THEN 'Medium'
        WHEN amount >= 1000 AND amount < 10000 THEN 'Large'
        WHEN amount >= 10000 AND amount < 50000 THEN 'Extra Large'
        WHEN amount >= 50000 AND amount < 100000 THEN 'Huge'
        WHEN amount >= 100000 AND amount < 1000000 THEN 'Mega'
        ELSE 'Gigantic'
    END as size_category
FROM transactions;

-- 5. Tolerance matching with configurable threshold
WITH Params AS (SELECT 0.05 as tolerance)
SELECT A.id, B.id, A.amount, B.amount
FROM transactions A
JOIN transactions B ON A.reference_id = B.reference_id AND A.id != B.id
CROSS JOIN Params P
WHERE ABS(A.amount - B.amount) <= P.tolerance;

-- 6. Multi-source summary with GROUP BY + HAVING
SELECT 
    client_id,
    batch_id,
    COUNT(*) as total_txns,
    SUM(amount) as total_amount
FROM transactions
GROUP BY client_id, batch_id
HAVING COUNT(*) > 10 AND SUM(amount) > 1000;

-- 7. Running match rate with Window functions
SELECT 
    transaction_date,
    COUNT(CASE WHEN status = 'Matched' THEN 1 END) as matches,
    COUNT(*) as totals,
    SUM(COUNT(CASE WHEN status = 'Matched' THEN 1 END)) OVER(ORDER BY transaction_date) * 1.0 / 
    SUM(COUNT(*)) OVER(ORDER BY transaction_date) as running_match_rate
FROM transactions
GROUP BY transaction_date;

-- 8. UNION ALL combining multiple analyses
SELECT 'High Value' as category, COUNT(*) as cnt FROM transactions WHERE amount > 10000
UNION ALL
SELECT 'Low Value' as category, COUNT(*) as cnt FROM transactions WHERE amount <= 10000;
