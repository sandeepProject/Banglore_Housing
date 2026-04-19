
import streamlit as st
import pandas as pd
import joblib
import numpy as np

model = joblib.load('bang_house_model.pkl')
locations = joblib.load('locations.pkl')

st.title("Bengaluru House Price Predictor")
st.markdown("Enter property details to estimate the market price in Lakhs.")

# User Inputs:
col1, col2 = st.columns(2)

with col1:
    loc = st.selectbox("Select Location", options=sorted(locations))
    bhk = st.number_input("BHK (Rooms)", min_value=1, max_value=10, value=2)
    bath = st.number_input("Bathrooms", min_value=1, max_value=10, value=2)

with col2:
    sqft = st.number_input("Total Area (sqft)", min_value=0.0, step=50.0, value=1200.0)
    balcony = st.slider("Balcony Count", 0, 5, 1)

# Prediction & Validation:
if st.button("Predict Price"):

    if sqft <= 0:
        st.error("Total square footage must be a positive value.")
    else:
        # Note: If you used One-Hot Encoding for area_type, ensure those are handled/defaulted here
        input_data = pd.DataFrame([[loc, bhk, bath, sqft, balcony]], 
                                  columns=['location', 'bhk', 'bath', 'total_sqft', 'balcony'])
        
        prediction = model.predict(input_data)[0]
        st.success(f"### Estimated Price: ₹ {prediction:.2f} Lakhs")

# --- SECTION 3: Market Insights ---
st.divider()
st.subheader(f"Top 5 Most Expensive Locations for {bhk} BHK")

# Mock data for demonstration
mock_data = pd.DataFrame({
    'Location': ['Indiranagar', 'Cunningham Road', 'Rajaji Nagar', 'Malleshwaram', 'Frazer Town'],
    'Avg Price (Lakhs)': [250, 240, 210, 195, 180]
})
st.bar_chart(mock_data.set_index('Location'))

