import pandas as pd

def clean_data(file_path):
    df = pd.read_csv(file_path)
    df_clean = df.dropna()
    return df_clean
