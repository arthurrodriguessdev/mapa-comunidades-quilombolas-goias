import streamlit as st
import plotly.express as pt
import pandas as ps
from pandas import DataFrame
from components.card import create_card

# Read the file
data_frame = DataFrame(ps.read_csv("data/comunidades_quilombolas_goias.csv"))

# Create the map using the data of file
mapFigure = pt.scatter_map(
    data_frame=data_frame,
    lat="latitude",
    lon="longitude",
    zoom=2,
    color="municipio",
    map_style="open-street-map",
    custom_data=[
        "municipio",
        "pop_quilombola_municipio",
        "domicilios_quilombolas_municipio",
        "delimitado_ibge",
        "comunidade"
    ]
)

mapFigure.update_traces(
    marker=dict(
        size=15,
        opacity=0.8
    ),
    hovertemplate=create_card()
)

# Show the created map
st.plotly_chart(mapFigure)