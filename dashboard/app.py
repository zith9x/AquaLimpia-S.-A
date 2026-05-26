import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

df = pd.read_excel(
    "data/dataset_set_A_aguas_residuales.xlsx"
)

df["fecha_registro"] = pd.to_datetime(df["fecha_registro"])
df = df.sort_values(by="fecha_registro")

# KPI
df["eficiencia_remocion"] = (
    (
        df["DBO_entrada_mg_L"]
        - df["DBO_salida_mg_L"]
    )
    / df["DBO_entrada_mg_L"]
) * 100


# TITULO
st.title(
    "Dashboard AquaLimpia S.A."
)


# FILTRO
planta = st.selectbox(
    "Seleccione una planta",
    df["planta"].unique()
)

df_filtrado = df[
    df["planta"] == planta
]

# KPI
st.metric(
    "Eficiencia promedio (%)",
    round(
        df_filtrado[
            "eficiencia_remocion"
        ].mean(),
        2
    )
)

# GRAFICO
fig, ax = plt.subplots()

ax.plot(
    df_filtrado["fecha_registro"],
    df_filtrado["DBO_salida_mg_L"]
)

ax.set_title(
    "DBO salida temporal"
)

plt.xticks(rotation=45)

st.pyplot(fig)