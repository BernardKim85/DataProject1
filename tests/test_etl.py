from pathlib import Path
from data_project_1.etl import extract_data, transform_data, load_data, main
import pytest
import pandas as pd

SAMPLE = Path(__file__).parent / "test_penguins_data.csv"
EXPECTED = Path(__file__).parent / "expected_output.csv"

# Test for Extraction: Length of dataset should be 6 (rows) and column names should match the list of columns for the dataset
def test_extraction():
    df = extract_data(SAMPLE)
    assert len(df) == 6 # 6 rows in dataset
    assert list(df.columns) == ['species','island','bill_length_mm','bill_depth_mm','flipper_length_mm','body_mass_g','sex','year'] # Column names match intended columns

# Test for Transformation: Transformation for Adelie penguins should produce expected values
def test_transformation():
    df = extract_data(SAMPLE)
    summary = transform_data(df)
    tests = summary.set_index("species_name")
    assert tests.loc["Adelie", "number_of_penguins"] == 2 # 2 total penguins
    assert tests.loc["Adelie", "mean_bill_length_mm"] == 40.5 # 39 and 42
    assert tests.loc["Adelie", "mean_bill_depth_mm"] == 18 # 17 and 19
    assert tests.loc["Adelie", "mean_flipper_length_mm"] == 185 # 180 and 190
    assert tests.loc["Adelie", "mean_body_mass_kg"] == 4 # 3.8 and 4.2

# Test for Invalid or missing data: After transformations Chinstrap should only have one penguin with mean body mass of 4 kg (one row)
def test_missing():
    df = extract_data(SAMPLE)
    summary = transform_data(df)
    tests = summary.set_index("species_name")
    assert tests.loc["Chinstrap", "number_of_penguins"] == 1 # Other row deleted due to NA value
    assert tests.loc["Chinstrap", "mean_body_mass_kg"] == 4 # Mean is equal to value from one row

# Test for Loading: Saved file/database contains intended columns, as well as means for 2 Adelie penguins with a value of 40.5 mm for the mean bill length
def test_loading(tmp_path):
    out = tmp_path / "test_loading_output.csv"
    df = extract_data(SAMPLE)
    summary = transform_data(df)
    load_data(summary,out)
    test_output_df = extract_data(out)
    tests = test_output_df.set_index("species_name")
    assert list(test_output_df.columns) == ["species_name","number_of_penguins", "mean_bill_length_mm", "mean_bill_depth_mm", "mean_flipper_length_mm", "mean_body_mass_kg"] # Intended columns
    assert tests.loc["Adelie","number_of_penguins"] == 2 # 2 Adelie penguins
    assert tests.loc["Adelie","mean_bill_length_mm"] == 40.5 # 39 and 42

# Test for Complete pipeline: Running ETL pipeline produces the expected final output defined by expected_output.csv
def test_etl_pipeline(tmp_path):
    out = tmp_path / "test_pipeline_output.csv"
    main(SAMPLE,out)
    actual = extract_data(out)
    expected = extract_data(EXPECTED)
    pd.testing.assert_frame_equal(actual,expected) # Checks that output file creates a dataframe that is the same as the expected dataframe