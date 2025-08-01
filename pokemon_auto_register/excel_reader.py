import pandas as pd

def read_emails(file_path):
    df = pd.read_excel(file_path)
    df.columns = df.columns.str.lower()

    if 'email' not in df.columns:
        raise KeyError("⚠️ File Excel thiếu cột 'email'.")

    return df['email'].dropna().tolist()
