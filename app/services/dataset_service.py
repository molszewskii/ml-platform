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
        "preview": df.head(5).fillna("").to_dict(orient="records"),
    }