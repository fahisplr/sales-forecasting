import pandas as pd

def load_sales_data(filepath: str) -> pd.DataFrame:
    df = pd.read_csv(filepath, parse_dates=['date'])

    # Basic cleaning
    df = df.dropna()
    df['sales'] = df['sales'].astype(float)
    
    return df
