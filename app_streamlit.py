import streamlit as st
import pandas as pd
import pickle

# -------- LOAD FILES --------
model = pickle.load(open("LinearRegressionModel.pkl",'rb'))
data = pd.read_csv("cleaned_data.csv")

# -------- CLEAN DATA --------
data['fuel_type'] = data['fuel_type'].astype(str).str.strip()
data['company'] = data['company'].astype(str).str.strip()
data['name'] = data['name'].astype(str).str.strip()

st.title("Car Price Predictor")

# -------- COMPANY --------
companies = sorted(data['company'].unique())
company = st.selectbox("Select Company", companies)

# -------- MODEL (Dynamic like Tkinter) --------
filtered_models = data[data['company'] == company]['name'].unique()
models = sorted(filtered_models)
car_model = st.selectbox("Select Model", models)

# -------- YEAR --------
years = sorted(data['year'].unique(), reverse=True)
year = st.selectbox("Year", years)

# -------- FUEL --------
fuel_types = sorted(data['fuel_type'].unique())
fuel = st.selectbox("Fuel Type", fuel_types)

# -------- KMS --------
kms = st.number_input("KMs Driven", min_value=0.0)

# -------- PREDICT --------
if st.button("Predict Price"):
    try:
        # Validation
        if not company or not car_model or not fuel:
            st.warning("⚠️ Fill all fields")
        else:
            input_df = pd.DataFrame(
                [[car_model, company, int(year), float(kms), fuel]],
                columns=['name','company','year','kms_driven','fuel_type']
            )

            prediction = model.predict(input_df)[0]

            if prediction < 0:
                st.warning("⚠️ Invalid prediction")
            else:
                st.success(f"₹ {int(prediction):,}")

    except Exception as e:
        st.error("❌ Error: Check inputs")