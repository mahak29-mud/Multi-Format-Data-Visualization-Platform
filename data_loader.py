import pandas as pd

def load_all_data():
    try:
        df = pd.read_csv("datasets/kaggle-sales.csv")

        # Clean column names
        df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

        print("Loaded Columns:", df.columns)
        print(df.head())

        return df

    except Exception as e:
        print("Error:", e)
        return pd.DataFrame()