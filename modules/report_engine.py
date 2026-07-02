import pandas as pd

def monthly_report(df, month, year):

    filtered = df[
        (df['Month'] == month) &
        (df['Year'] == year)
    ]

    if filtered.empty:
        return pd.DataFrame()

    filtered = filtered.copy()

    filtered['Attendance_Date'] = (
        filtered['Date'].dt.date
    )

    filtered = filtered.drop_duplicates(
        subset=['Student_Name', 'Attendance_Date']
    )

    report = filtered.groupby(
        ['Student_Name', 'Class']
    ).agg(
        Present_Days=('Attendance_Date', 'count')
    )

    report = report.reset_index()

    report = report.sort_values(
        by='Present_Days',
        ascending=False
    )

    return report