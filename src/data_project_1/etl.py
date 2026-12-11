import pandas as pd
import time

source_url = 'https://raw.githubusercontent.com/allisonhorst/palmerpenguins/main/inst/extdata/penguins.csv'
output_path = 'output/penguins.csv'

def extract_data(path):
    '''Extract data from a URL and return Pandas DataFrame'''
    return pd.read_csv(path)

def transform_data(df):
    '''Transform data by removing rows with missing values, dropping unnecessary columns, revising one column, then returning aggregate values of all numeric columns grouping by species'''
    df = df.dropna()                                  # Drop rows with any missing value
    df = df.drop(columns=['year', 'island', 'sex']) # Drop unnecessary columns
    df['body_mass_g'] = df['body_mass_g'] / 1000             # Revise body_mass_g column to body_mass_kg
    df = df.rename(columns={'body_mass_g': 'body_mass_kg'}) # Rename column
    summary = (                                              # Aggregate the mean of all columns by species and add number of penguins per species
        df.groupby("species")
        .agg(
            number_of_penguins=("species", "size"),
            mean_bill_length_mm=("bill_length_mm", "mean"),
            mean_bill_depth_mm=("bill_depth_mm", "mean"),
            mean_flipper_length_mm=("flipper_length_mm", "mean"),
            mean_body_mass_kg=("body_mass_kg", "mean"),
        )
        .round(2)
        .reset_index()
        .rename(columns={"species": "species_name"})
    )
    return summary

def load_data(summary, path):
    '''Load data to a CSV file'''
    summary.to_csv(path, index=False)

def main(url, output):
    '''Main function to execute the ETL process'''
    start = time.perf_counter()
    df = extract_data(url)
    summary = transform_data(df)
    load_data(summary,output)
    elapsed = time.perf_counter() - start
    print(f"Records read: {len(df)}") # number of records read
    print(f"Records rejected: {len(df)-len(df.dropna())}") # number of records rejected
    print(f"Records written: {len(summary)}") # number of records written
    print(f"Elapsed time: {elapsed:.2f} seconds") # amount of time elapsed for run


if __name__ == "__main__":
    main(url=source_url, output=output_path)