import pandas as pd

def load_logs(file_path: str) -> pd.DataFrame:
    df = pd.read_csv(file_path, parse_dates=['timestamp'])
    
    # Basic preprocessing
    df['level'] = df['level'].str.upper()
    df['service'] = df['service'].str.strip()
    
    return df