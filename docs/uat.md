# UAT Documentation

## Test Case Design
Cases should cover:
- Perfect match
- Amount mismatch within tolerance
- Amount mismatch outside tolerance
- Missing in Source A
- Duplicates

## Execution Workflow
1. Load test data.
2. Run reconciliation.
3. Validate exceptions against expected results.

## Production Readiness Criteria
- 100% critical test cases passed.
- Client sign-off on exception classification.
