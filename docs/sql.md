# SQL Capabilities Showcase

## Query Inventory
- `reconciliation.sql`: The core matching logic.
- `analytics.sql`: Business intelligence and metrics.

## Technique Demonstrations
- **CTEs**: Used extensively for breaking down complex joins.
- **Window Functions**: `ROW_NUMBER()` for duplicates, `LAG()` for timing, running totals.
- **FULL OUTER JOIN**: For 3-way matching.
- **GROUPING SETS**: Multi-dimensional aggregation in analytics.

## Performance Considerations
- Composite indexes on `client_id` + common query fields.
- Partial indexes for active exceptions.
