import pandas as pd

def auto_load_csv_with_header(filepath):
    header_index = -1
    with open(filepath, 'r', encoding='utf-8') as csvfile:
        for i, line in enumerate(csvfile):
            line = line.strip()
            if line.startswith("pl_name") and "," in line:
                header_index = i
                break

    if header_index == -1:
        raise ValueError("Header not found")

    # Skip all lines BEFORE the header, then use header=0
    print("Reading CSV starting from header line:", header_index)
    return pd.read_csv(filepath, skiprows=list(range(header_index)), header=0)


def clean_csv_data(df, drop_threshold=0.5):
    df = df.dropna(axis=1, thresh=len(df) * drop_threshold)
    df = df.dropna()
    df.columns = [col.strip().lower().replace(" ", "_") for col in df.columns]
    return df
