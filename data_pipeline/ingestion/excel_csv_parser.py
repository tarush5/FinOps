import pandas as pd
import io

class ExcelCSVParser:
    @staticmethod
    def parse_excel(contents: bytes):
        df = pd.read_excel(io.BytesIO(contents))
        return ExcelCSVParser._process_df(df)
        
    @staticmethod
    def parse_csv(contents: bytes):
        df = pd.read_csv(io.BytesIO(contents))
        return ExcelCSVParser._process_df(df)
        
    @staticmethod
    def _process_df(df: pd.DataFrame):
        schema = {col: str(dtype) for col, dtype in df.dtypes.items()}
        records = df.to_dict(orient='records')
        return schema, records
