import pandas as pd
import pytest

from app.services.preprocessing_service import split_dataset


def test_split_dataset():
    df = pd.DataFrame({
        "age": [20, 25, 30, 35, 40, 45, 50, 55, 60, 65],
        "salary": [2000, 3000, 4000, 5000, 6000,
                   7000, 8000, 9000, 10000, 11000],
        "purchased": [0, 1, 0, 1, 0, 1, 0, 1, 0, 1]
    })

    result = split_dataset(df, target="purchased")

    assert len(result["X_train"]) == 8
    assert len(result["X_test"]) == 2

    assert len(result["y_train"]) == 8
    assert len(result["y_test"]) == 2

    assert "purchased" not in result["X_train"].columns
    assert "purchased" not in result["X_test"].columns


def test_split_dataset_invalid_target():
    df = pd.DataFrame({
        "age": [20, 30, 40],
        "salary": [2000, 3000, 4000]
    })

    with pytest.raises(ValueError, match="Target column"):
        split_dataset(df, target="purchased")


def test_split_dataset_empty_dataframe():
    df = pd.DataFrame()

    with pytest.raises(ValueError, match="Dataset is empty"):
        split_dataset(df, target="purchased")


def test_split_dataset_invalid_test_size():
    df = pd.DataFrame({
        "age": [20, 30, 40, 50],
        "purchased": [0, 1, 0, 1]
    })

    with pytest.raises(ValueError, match="test_size"):
        split_dataset(df, target="purchased", test_size=1.0)
