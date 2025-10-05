import streamlit as st
import pandas as pd

# --- Page Configuration ---
st.set_page_config(
    page_title="Travel Package Assistant",
    page_icon="✈️",
    layout="wide"
)

# --- Data Loading ---
@st.cache_data
def load_data(file_path):
    """Loads data from a CSV file."""
    try:
        return pd.read_csv(file_path)
    except FileNotFoundError:
        st.error(f"Error: The file {file_path} was not found. Please make sure the data files exist.")
        return pd.DataFrame()

def main():
    """Main function to run the Streamlit app."""
    # Load all datasets
    hotel_data = load_data('data/hotels.csv')
    flight_data = load_data('data/flights.csv')
    transport_data = load_data('data/transportation.csv')

    # --- Sidebar Navigation ---
    st.sidebar.title("Travel Package Builder")
    st.sidebar.image("https://i.imgur.com/6GVrSA3.png", use_column_width=True) # A simple travel-themed image

    page = st.sidebar.radio(
        "Choose a section:",
        ("Hotels", "Flights", "Transportation")
    )

    st.sidebar.markdown("---")
    st.sidebar.info(
        "This is an intelligent assistant to help you build the perfect travel package for your clients."
    )

    # --- Page Content ---
    st.title(f"{page} Information")

    if page == "Hotels":
        st.header("Find the Perfect Hotel")

        if not hotel_data.empty:
            # --- Country and City Selection ---
            countries = hotel_data['Country'].unique()
            selected_country = st.selectbox("Select a Country", countries)

            if selected_country:
                cities = hotel_data[hotel_data['Country'] == selected_country]['City'].unique()
                selected_city = st.selectbox("Select a City", cities)

                st.markdown(f"### Showing hotels in **{selected_city}, {selected_country}**")

                # --- Filtering ---
                st.sidebar.markdown("---")
                st.sidebar.header("Filter Hotels")

                # Filter by Price
                min_price = int(hotel_data['Price_per_Night_USD'].min())
                max_price = int(hotel_data['Price_per_Night_USD'].max())
                price_range = st.sidebar.slider(
                    "Price per Night (USD)",
                    min_value=min_price,
                    max_value=max_price,
                    value=(min_price, max_price)
                )

                # Filter by Rating
                ratings = sorted(hotel_data['Rating'].unique(), reverse=True)
                selected_ratings = st.sidebar.multiselect(
                    "Hotel Rating",
                    options=ratings,
                    default=ratings
                )

                # --- Apply Filters ---
                filtered_hotels = hotel_data[
                    (hotel_data['Country'] == selected_country) &
                    (hotel_data['City'] == selected_city) &
                    (hotel_data['Price_per_Night_USD'] >= price_range[0]) &
                    (hotel_data['Price_per_Night_USD'] <= price_range[1]) &
                    (hotel_data['Rating'].isin(selected_ratings))
                ]

                # --- Display Data ---
                if not filtered_hotels.empty:
                    st.dataframe(
                        filtered_hotels,
                        use_container_width=True,
                        column_config={
                            "Price_per_Night_USD": st.column_config.NumberColumn(
                                "Price (USD)",
                                format="$%d"
                            )
                        }
                    )
                else:
                    st.warning("No hotels found matching your criteria. Try adjusting the filters.")

    elif page == "Flights":
        st.header("Search for Flights")
        st.info("Flight search functionality will be implemented soon.")
        if not flight_data.empty:
            st.dataframe(flight_data.head()) # Display a preview

    elif page == "Transportation":
        st.header("Arrange Transportation")
        st.info("Transportation options will be available here soon.")
        if not transport_data.empty:
            st.dataframe(transport_data.head()) # Display a preview


if __name__ == "__main__":
    main()