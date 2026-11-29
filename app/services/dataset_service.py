import pandas as pd
from io import BytesIO


def analyze_dataset(file_content: bytes) -> dict:
    df = pd.read_csv(BytesIO(file_content))
    return{
        "rows": len(df),
        "columns": len(df.columns),
        "column_names": df.columns.tolist(),
        "data_types":{
            column: str(dtype)
            for column, dtype in df.dtypes.items()
        },
        "missing_values":{
            column: int(count)
            for column, count in df.isnull().sum().items()
        },
        "missing_percentage":{
            column: round(float(percentage),2)
            for column, percentage in (
                df.isnull().mean()*100
            ).items()
        },
        "duplicate_rows": int(df.duplicated().sum()),
        "unique_values": {
            column: int(count)
            for column, count in df.nunique().items()
        },
        "numeric_statistics": (
            df.describe()
            .select_dtypes(include="number")
            .round(2)
            .to_dict()
        ),
        "preview": df.head(5).fillna("").to_dict(orient="records"),
    }