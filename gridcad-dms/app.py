import streamlit as st
import folium
from streamlit_folium import st_folium
import pandas as pd

st.set_page_config(page_title="GridCAD DMS", layout="wide")
st.title("GridCAD DMS - Washington DC")
st.markdown("**Distribution Management & Outage System**")

# Mock Data
feeders = pd.DataFrame({
    'Feeder': ['Capitol 12kV', 'Dupont 25kV', 'Anacostia Lateral', 'Georgetown'],
    'Load_MW': [5.2, 4.1, 2.8, 1.9],
    'Status': ['Normal', 'Normal', 'Alert', 'Normal'],
    'Customers': [1240, 890, 650, 420]
})

col1, col2 = st.columns([3,2])

with col1:
    st.subheader("Geographic View")
    m = folium.Map(location=[38.895, -77.036], zoom_start=13)
    
    # Feeders
    folium.PolyLine([[38.889, -77.01], [38.895, -77.02], [38.90, -77.03]], color="green", weight=6, popup="Capitol 12kV").add_to(m)
    folium.PolyLine([[38.91, -77.044], [38.92, -77.05]], color="green", weight=6, popup="Dupont 25kV").add_to(m)
    
    # Devices
    folium.Marker([38.889, -77.01], popup="SUB-CAP - 22 MW", icon=folium.Icon(color="blue")).add_to(m)
    folium.Marker([38.895, -77.02], popup="RCL-101 Recloser", icon=folium.Icon(color="green")).add_to(m)
    
    st_folium(m, width=800, height=600)

with col2:
    st.subheader("Feeders")
    st.dataframe(feeders, use_container_width=True)
    
    st.subheader("Outages")
    st.error("Navy Yard - 620 customers (Cable fault)")
    st.warning("Georgetown - 340 customers (Tree contact)")
    
    if st.button("Simulate Load Transfer"):
        st.success("2.2 MVA transferred from Capitol to Dupont. No violations.")

st.caption("Mock data for demonstration. Built with Streamlit + Folium")