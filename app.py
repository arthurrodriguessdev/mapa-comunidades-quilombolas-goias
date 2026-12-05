import streamlit as st
import plotly.express as pt
import pandas as ps
import time
from enums.general_enums import FileEnum
from components.card import create_card
from service.file_service import process_file_data_quilombolas

# Read the file
data_frame = ps.read_csv(f'data/{FileEnum.DEFAULT_FILE_NAME_QUILOMBOLAS}')

# Normaliza lat/lon caso haja vírgula decimal
for col in ["latitude", "longitude"]:
    data_frame[col] = data_frame[col].astype(str).str.replace(",", ".").astype(float)

# Formata colunas numéricas para não exibir "0" no cartão do mapa
def formatar_valor(val):
    if ps.isna(val) or str(val).strip() in ["", "0", "0.0", "nan", "None"]:
        return "Não informado"
    try:
        num = int(float(str(val).replace(",", ".")))
        return "Não informado" if num == 0 else str(num)
    except ValueError:
        return str(val)
    
for col in ["pop_quilombola_municipio", "domicilios_quilombolas_municipio"]:
        if col in data_frame.columns:
            data_frame[col] = data_frame[col].apply(formatar_valor)

def classificar_comunidade(row):
    estrategica = str(row.get("comunidade_estrategica_gat4", "")).strip()
    delimitado = str(row.get("delimitado_ibge", row.get("territorio_delimitado_ibge", ""))).strip()
    
    if estrategica == "Sim":
        return "Estratégica GAT-4"
    elif delimitado == "Sim":
        return "Território Delimitado (IBGE)"
    return "Demais Comunidades (SEDS-GO)"

data_frame["categoria_mapa"] = data_frame.apply(classificar_comunidade, axis=1)

cores_categorias = {
    "Estratégica GAT-4": "#eab308",
    "Território Delimitado (IBGE)": "#2563eb",
    "Demais Comunidades (SEDS-GO)": "#16a34a"
}

# Create the map using the data of file
mapFigure = pt.scatter_map(
    data_frame=data_frame,
    lat="latitude",
    lon="longitude",
    zoom=5.5,
    center={"lat": -15.9339, "lon": -49.8559},
    color="categoria_mapa",
    color_discrete_map=cores_categorias,
    category_orders={
        "categoria_mapa": [
            "Estratégica GAT-4",
            "Território Delimitado (IBGE)",
            "Demais Comunidades (SEDS-GO)"
        ]
    },
    labels={"categoria_mapa": "Classificação"},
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

# Update the file:
with st.form("form_atualizar_csv"):
    new_csv_file = st.file_uploader(
        label="Selecione o novo arquivo CSV de comunidades quilombolas",
        type="csv"
    )

    submitted = st.form_submit_button("Atualizar base de dados")

if submitted:
    if not new_csv_file:
        st.warning("Selecione um arquivo CSV.")
    else:
        try:
            process_file_data_quilombolas(new_csv_file)
            st.success("Comunidades quilombolas atualizadas com sucesso!")
            time.sleep(2)
            st.rerun()

        except Exception as e:
            st.error(str(e))