import pandas as pd
class DataNormalizer:
    @staticmethod
    def normalize_currency(df: pd.DataFrame, col: str):
        if col in df.columns:
            df[col] = df[col].replace('[\$,]', '', regex=True).astype(float)
        return df

    @staticmethod
    def apply_mappings(df: pd.DataFrame, mappings: dict):
        return df.rename(columns=mappings)
