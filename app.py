import streamlit as st
import pandas as pd

st.set_page_config(page_title="Hotel Information Dashboard")
st.title('Hotel Information Dashboard')

df = pd.read_csv('hotels.csv')

locations = df['location'].unique()
selected_locations = st.multiselect('Filter by location', locations, default=locations)

filtered_df = df[df['location'].isin(selected_locations)]

st.dataframe(filtered_df)