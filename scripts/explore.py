import pandas as pd

def data_summary():
    df = pd.read_csv("data/kinases.csv")
    table_size = df.shape
    table_types = df.dtypes
    columns_names = df.head(0)
    missing_values = df.isnull().sum()
    families = df["protein_family"].unique()
    return {
        f"table_size:\n{table_size}\n"
        f"table_types:\n{table_types}\n"
        f"{columns_names}\n"
        f"missing_values:\n{missing_values}\n"
        f"families:\n{families}"
    }

summary_stats = data_summary()
summary = pd.DataFrame([summary_stats])
summary.to_csv("results/summary_stats.csv", index=False)

