import streamlit as st
import plotly.express as pt
import pandas as ps
from pandas import DataFrame

st.title("Comunidades Quilombolas do Estado de Goiás")
st.header("Mapa da distribuição das comunidades no Estado")

# Read the file
data_frame = DataFrame(ps.read_csv("data/comunidades_quilombolas_goias.csv"))

# Create the map using the data of file
mapFigure = pt.scatter_map(
    data_frame=data_frame,
    lat="latitude",
    lon="longitude",
    zoom=2,
    color="municipio",
    map_style="open-street-map"
)

# Show the created map
st.plotly_chart(mapFigure)