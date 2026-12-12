import pandas as pd

def load_data(file_path="data/kinases.csv"):
    try:
        df = pd.read_csv(file_path)
        return df
    except FileNotFoundError:
        print(f"Error: The file {file_path} was not found.")
        return None
