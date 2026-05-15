import streamlit as st
import numpy as np
import pickle

model = pickle.load(open('model.pkl', 'rb'))

st.set_page_config(page_title="Fraud Detection", page_icon="💳")
st.title("🏦 Bank Fraud Detection System")
st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    st.subheader("💳 Transaction Info")
    amount = st.number_input("Amount (₹)", min_value=0.0, value=1000.0)
    time = st.number_input("Time", value=0.0)

with col2:
    st.subheader("📊 Risk Factors")
    v1 = st.slider("Risk Factor 1", -10.0, 10.0, 0.0)
    v2 = st.slider("Risk Factor 2", -10.0, 10.0, 0.0)
    v3 = st.slider("Risk Factor 3", -10.0, 10.0, 0.0)

st.markdown("---")

if st.button("🔍 Analyze Transaction", use_container_width=True):
    input_data = np.array([[time, amount, v1, v2, v3,
                            0,0,0,0,0,0,0,0,0,0,
                            0,0,0,0,0,0,0,0,0,0,
                            0,0,0,0,0]])
    prediction = model.predict(input_data)
    probability = model.predict_proba(input_data)[0][1]
    st.metric("Fraud Probability", f"{probability:.2%}")
    if prediction[0] == 1:
        st.error("🚨 FRAUDULENT Transaction Detected!")
    else:
        st.success("✅ Transaction is SAFE!")