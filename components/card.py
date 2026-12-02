def create_card():
    """
    This function creates the card displayed when the cursor hovers
    a point of map
    """
    return """
        <span style="font-size: 10px; letter-spacing: 1px;">COMUNIDADE QUILOMBOLA</span>
        
        <br><br>
        <b style="font-size: 20px; color: #172554;">%{customdata[4]}</b>

        <br>
        Município: %{customdata[0]} - GO
        <br><br>
        <b style="color: #172554;">DADOS DO MUNICÍPIO</b><br>
        População quilombola: %{customdata[1]}<br>
        Domicílios quilombolas: %{customdata[2]}<br>
        <br>
        Delimitação IBGE: <b>%{customdata[3]}</b>
        <extra></extra>
    """