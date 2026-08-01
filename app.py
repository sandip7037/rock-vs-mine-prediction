import streamlit as st
import numpy as np
import pickle

# Load model
loaded_model = pickle.load(open('trained_model.sav', 'rb'))

st.title("Rock vs Mine Prediction")

input_data = st.text_input("Enter 60 values separated by commas")

if st.button("Predict"):
    values = [float(x) for x in input_data.split(",")]

    input_array = np.asarray(values).reshape(1, -1)

    prediction = loaded_model.predict(input_array)

    if prediction[0] == 'R':
        st.success("The object is Rock")
    else:
        st.success("The object is Mine")