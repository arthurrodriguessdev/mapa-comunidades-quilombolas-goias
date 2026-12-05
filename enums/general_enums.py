class FileEnum:
    PERMITTED_EXTENSION=["text/csv"]

    # Permitted headers
    MUNICIPIO = "municipio"
    COMUNIDADE = "comunidade"
    LATITUDE = "latitude"
    LONGITUDE = "longitude"
    DOMICILIOS_QUILOMBOLAS_MUNICIPIO = "domicilios_quilombolas_municipio"
    POP_QUILOMBOLA_MUNICIPIO = "pop_quilombola_municipio"
    DELIMITADO_IBGE = "delimitado_ibge"
    COMUNIDADE_ESTRATEGICA_GAT4 = "comunidade_estrategica_gat4"

    PERMITTED_HEADERS = [
        "municipio",
        "comunidade",
        "latitude",
        "longitude",
        "domicilios_quilombolas_municipio",
        "pop_quilombola_municipio",
        "delimitado_ibge",
        "comunidade_estrategica_gat4",
    ]

    # Default data file name
    DEFAULT_FILE_NAME_QUILOMBOLAS = "comunidades_quilombolas_goias.csv"