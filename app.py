import streamlit as st
import pandas as pd

# Set page configuration
st.set_page_config(layout="wide")

# Title of the dashboard
st.title("🏨 Hotel Information Dashboard")
st.write("This dashboard provides an overview of hotel booking data.")

# --- Data Loading ---
@st.cache_data
def load_data(path):
    """Loads data from a CSV file."""
    try:
        df = pd.read_csv(path)
        return df
    except FileNotFoundError:
        st.error(f"Error: The file at {path} was not found. Please make sure the data file exists.")
        return None

# Load the hotel booking data
DATA_PATH = "data/hotel_bookings_sample.csv"
df = load_data(DATA_PATH)

if df is not None:
    # --- Display Raw Data ---
    st.subheader("Raw Hotel Booking Data")
    st.write("Here is a sample of the raw data used in this dashboard. You can sort and filter it.")
    st.dataframe(df)

    # --- Sidebar Filters ---
    st.sidebar.header("Filter Options")

    # Filter by hotel type
    hotel_type = st.sidebar.multiselect(
        "Select Hotel Type:",
        options=df["hotel"].unique(),
        default=df["hotel"].unique()
    )

    # Filter by market segment
    market_segment = st.sidebar.multiselect(
        "Select Market Segment:",
        options=df["market_segment"].unique(),
        default=df["market_segment"].unique()
    )

    # Apply filters to the dataframe
    df_selection = df.query(
        "hotel == @hotel_type & market_segment == @market_segment"
    )

    # --- Main Page Display ---
    st.header("Filtered Hotel Data")
    if df_selection.empty:
        st.warning("No data available for the selected filters.")
    else:
        st.dataframe(df_selection)

        # --- Analytics Section ---
        st.header("📊 Analytics")

        # 1. Monthly Bookings Analysis
        st.subheader("Monthly Booking Trends")
        # Ensure 'arrival_date_month' is treated as a categorical variable for correct ordering
        months_order = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
        df_selection['arrival_date_month'] = pd.Categorical(df_selection['arrival_date_month'], categories=months_order, ordered=True)

        bookings_by_month = df_selection['arrival_date_month'].value_counts().sort_index()
        st.bar_chart(bookings_by_month)
        st.write("This chart shows the number of bookings for each month based on the selected filters.")

        # 2. Top 10 Countries by Bookings
        st.subheader("Top 10 Guest Countries")
        # Some country codes might be NaN, fill them with 'Unknown'
        top_10_countries = df_selection['country'].fillna('Unknown').value_counts().nlargest(10)
        st.bar_chart(top_10_countries)
        st.write("This chart displays the top 10 countries of origin for guests.")

        # 3. Cancellation Analysis with Altair
        st.subheader("Booking Cancellation Analysis")
        cancellation_df = df_selection['is_canceled'].value_counts().reset_index()
        cancellation_df.columns = ['is_canceled', 'count']
        cancellation_df['Status'] = cancellation_df['is_canceled'].map({0: 'Not Canceled', 1: 'Canceled'})

        if not cancellation_df.empty:
            import altair as alt
            pie_chart = alt.Chart(cancellation_df).mark_arc(innerRadius=50).encode(
                theta=alt.Theta(field="count", type="quantitative"),
                color=alt.Color(field="Status", type="nominal",
                                scale=alt.Scale(domain=['Not Canceled', 'Canceled'],
                                                range=['#66b3ff', '#ff9999']),
                                legend=alt.Legend(title="Booking Status")),
                tooltip=['Status', 'count']
            ).properties(
                title='Cancellation Rate'
            )
            st.altair_chart(pie_chart, use_container_width=True)
            st.write("This chart shows the proportion of canceled and non-canceled bookings.")
        else:
            st.write("No cancellation data to display for the selected filters.")


    st.info("Use the filters on the left sidebar to narrow down the results.")
else:
    st.warning("Could not load data. Dashboard cannot be displayed.")