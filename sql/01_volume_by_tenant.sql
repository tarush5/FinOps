SELECT 
    t.name as tenant_name,
    COUNT(tx.id) as total_transactions,
    SUM(tx.amount) as total_volume
FROM tenants t
LEFT JOIN transactions tx ON t.id = tx.tenant_id
GROUP BY t.id, t.name;
