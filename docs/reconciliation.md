# Reconciliation Engine

## 3-Way Matching Algorithm
Compares Source A (e.g. Bank), Source B (e.g. ERP), and Source C (e.g. Payment Gateway) using a FULL OUTER JOIN strategy.

## Tolerance Matching
For amounts that vary due to forex or minor fees, a tolerance threshold (e.g., $0.05) is applied using `ABS(A.amount - B.amount) <= tolerance`.

## Exception Classification
9 categories based on amount and missing sources:
1. Missing in Bank
2. Missing in ERP
3. Amount Mismatch
4. Duplicate
...and so on.

## SQL Query Breakdown
The `sql/reconciliation.sql` file contains the core CTEs and window functions powering this logic.
