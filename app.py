import pandas as pd
import plotly.express as px
import streamlit as st

car_data = pd.read_csv(r'C:\Users\LENOVO\Documents\projects\vehicles_us.csv')
hist_button = st.button('Construir histograma') # crear un botón
hist_button2 = st.button('Construir grafica de dispersion') # crear un botón

st.header("VEHICLE DATASET ANALYSIS")  


if hist_button:
            
         st.write('Creación de un histograma para el conjunto de datos de anuncios de venta de coches')
         fig = px.histogram(car_data, x="odometer")
         st.plotly_chart(fig, use_container_width=True)

if hist_button2: 
        
        st.write("creacion de una grafica de dispersion para el conjunto de datos de odometro y precios")
        fig = px.scatter(car_data, x="odometer", y="price")
        st.plotly_chart(fig, use_container_width=True)

build_histogram = st.checkbox('Construir un histograma')

if build_histogram: 
    st.write('Construir un histograma para la columna odómetro') 