from sklearn.model_selection import train_test_split


def split_dataset(
    df,
    target: str,
    test_size: float = 0.2,
    random_state: int = 42
) -> dict:

    if df.empty:
        raise ValueError("Dataset is empty")

    if target not in df.columns:
        raise ValueError(f"Target column '{target}' not found")

    if not 0 < test_size < 1:
        raise ValueError("test_size must be between 0 and 1")

    X = df.drop(columns=[target])
    y = df[target]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=test_size,
        random_state=random_state
    )

    return {
        "X_train": X_train,
        "X_test": X_test,
        "y_train": y_train,
        "y_test": y_test
    }
