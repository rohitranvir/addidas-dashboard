import streamlit as st
import pandas as pd 
import plotly.express as px
import plotly.graph_objects as go
import numpy as np
import datetime
from PIL import Image
df=pd.read_excel(r"D:\Project\addidas\adidas.xlsx")
st.set_page_config(page_title="Addidas", page_icon=":shoes:", layout="wide")
st.markdown('<style>div.block-container{padding-top:2rem;}</style>', unsafe_allow_html=True)
image=Image.open(r"adidas-logo.jpg") 
col1,col2=st.columns([0.1,0.9])
with col1:
    st.image(image, width=100)
html_title = """
    <style>
        .title {
            font-size: 24px;
            font-weight: bold;
            color: #000000;
        }
    </style>
"""