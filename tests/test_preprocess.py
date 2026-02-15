import pytest
import pandas as pd
import os
from src.preprocess import clean_data

def test_preprocess():
    # Ensure we can find the file relative to where tests run
    # Assuming tests are run from the root of Task6
    file_path = "data/sample.csv"
    
    # Check if file exists to avoid path errors
    assert os.path.exists(file_path), "sample.csv not found"

    df = clean_data(file_path)
    
    # Confirm dataframe is not empty
    assert not df.empty, "Resulting dataframe is empty"
    
    # Confirm no missing values remain
    assert not df.isnull().values.any(), "Dataframe still contains missing values"
    
    # Verify exact number of rows if we know input (optional but good)
    # Input has 4 rows, 2 have missing values. Should have 2 left.
    assert len(df) == 2, f"Expected 2 rows, got {len(df)}"
