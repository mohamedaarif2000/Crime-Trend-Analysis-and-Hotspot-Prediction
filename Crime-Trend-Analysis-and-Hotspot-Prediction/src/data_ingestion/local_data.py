import pandas as pd

def load_crime_data(path):
    df = pd.read_csv(path)
    return df
