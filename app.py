import streamlit as st

from modules.google_sheet import (
    connect_sheet,
    load_data
)

from modules.processor import (
    process_attendance
)

from modules.report_engine import (
    monthly_report
)

from modules.export import (
    export_excel,
    export_pdf
)

st.set_page_config(
    page_title="Attendance System",
    layout="wide"
)

st.title(" Attendance Management System")


@st.cache_data(ttl=300)
def get_data():

    sheet = connect_sheet()

    df = load_data(sheet)

    df = process_attendance(df)

    return df


try:

    df = get_data()

except Exception as e:

    st.error(
        f"Failed to load data: {e}"
    )

    st.stop()


st.sidebar.header("Filters")

month = st.sidebar.selectbox(
    "Select Month",
    range(1, 13)
)

year = st.sidebar.number_input(
    "Select Year",
    min_value=2024,
    max_value=2035,
    value=2025
)

if st.sidebar.button(
    "Generate Report"
):

    report = monthly_report(
        df,
        month,
        year
    )

    if report.empty:

        st.warning(
            "No attendance data found."
        )

    else:

        st.subheader(
            "Monthly Attendance Report"
        )

        st.dataframe(
            report,
            use_container_width=True
        )

        csv = report.to_csv().encode()

        st.download_button(
            "⬇ Download CSV",
            csv,
            "attendance.csv",
            "text/csv"
        )

        col1, col2 = st.columns(2)

        with col1:

            if st.button(
                "📊 Export Excel"
            ):

                file = export_excel(
                    report
                )

                st.success(
                    f"Saved: {file}"
                )

        with col2:

            if st.button(
                "📄 Export PDF"
            ):

                file = export_pdf(
                    report
                )

                st.success(
                    f"Saved: {file}"
                )