import streamlit as st
import requests
import matplotlib.pyplot as plt
import pandas as pd

st.title("Machine learning based KFC customer loyal and occasional segregation")
click=st.button("predict the loyal and occasional customers")
if click:
    reponse=requests.get('http://localhost:5000/predict')
    result=reponse.json()
    counts=result["count"]
    labels=result["labels"]
    st.title("pie chart of KFC loyal and occasional customers")
    fig, ax = plt.subplots ()
    ax.pie(counts, labels=labels, autopct='%1.1f%%') 
    st.pyplot(fig)
    
    loyal_customers=pd.DataFrame(result["loyal_customers"])
    occasional_customers=pd.DataFrame(result["occasional_customers"])
    st.title("all list of KFC loyal customers")
    st.table(loyal_customers)
    st.title("all list of KFC occasional customers")
    st.table(occasional_customers)