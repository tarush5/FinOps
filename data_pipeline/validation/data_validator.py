class DataValidator:
    def __init__(self, schema_rules):
        self.rules = schema_rules
        
    def validate(self, records):
        errors = []
        for i, row in enumerate(records):
            for col, val in row.items():
                if pd.isna(val):
                    errors.append({
                        "record_index": i,
                        "column": col,
                        "value": "NULL",
                        "rule": "not_null",
                        "error_message": f"{col} cannot be null",
                        "severity": "ERROR"
                    })
        return errors
