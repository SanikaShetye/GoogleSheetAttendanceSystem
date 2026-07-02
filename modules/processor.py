import pandas as pd

def process_attendance(df):

    df = df.copy()

    df['Date'] = pd.to_datetime(
        df['Timestamp'],
        errors='coerce'
    )

    df['Student_Name'] = (
        df['Name of the Student: SYBAF A ']
        .replace('', pd.NA)
        .fillna(df['Name of the Student - SYBAF B '])
    )

    df['Month'] = df['Date'].dt.month
    df['Year'] = df['Date'].dt.year

    return df