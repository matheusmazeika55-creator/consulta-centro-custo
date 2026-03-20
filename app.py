import streamlit as st

st.title("Consulta de Centro de Custo")

centros = {
    "001": {
        "empresa": "Frisa",
        "tipo": "Industrialização",
        "icms": "Sim",
        "pis_cofins": "Sim"
    },
    "002": {
        "empresa": "Castrolanda",
        "tipo": "Uso no serviço",
        "icms": "Não",
        "pis_cofins": "Sim"
    },
    "003": {
        "empresa": "Ambev",
        "tipo": "Revenda",
        "icms": "Sim",
        "pis_cofins": "Sim"
    }
}

centro_digitado = st.text_input("Digite o centro de custo")

if centro_digitado:
    if centro_digitado in centros:
        dados = centros[centro_digitado]

        st.subheader("Resultado da consulta")
        st.write("Centro de custo:", centro_digitado)
        st.write("Empresa:", dados["empresa"])
        st.write("Tipo de entrada:", dados["tipo"])
        st.write("ICMS:", dados["icms"])
        st.write("PIS/COFINS:", dados["pis_cofins"])

    else:
        st.error("Centro de custo não encontrado")