import streamlit as st
import pickle 

model1 = pickle.load(open("area.pkl","rb"))

def mydeploy():
    st.title("Area Price Prediction Model")
    area=st.number_input("Enter the value of area : ")
    pred=st.button("Predict Price")
    if pred:
        predi=model1.predict([[area]])
        st.write(f"price for {area} sqft is : ",predi[0])

mydeploy()    