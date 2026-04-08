import io

import streamlit as st
import pandas as pd

from config import FUND_IDS
from data_sources.morningstar import get_morningstar_data
from data_sources.yahoo import get_yahoo_returns
from data_sources.utils import is_morningstar_id, fund_score

st.set_page_config(page_title="Fondos de Inversión", layout="wide")
st.title("📊 Dashboard de Fondos de Inversión")

@st.cache_data(ttl=3600)
def load_data():
    rows = []
    for fid in FUND_IDS:
        ms = get_morningstar_data(fid)
        if not ms:
            continue

        ytd = get_yahoo_returns(fid) if not is_morningstar_id(fid) else "N/D"

        rows.append({
            "ID": fid,
            "Nombre": ms["name"],
            "YTD (%)": ytd,
            "1Y (%)": ms["return_1y"],
            "3Y (%)": ms["return_3y"],
            "5Y (%)": ms["return_5y"],
            "TER": ms["ter"],
            "País": ms["country"],
            "⭐ Morningstar": ms["rating"]
        })

    df = pd.DataFrame(rows)
    df["Score"] = df.apply(fund_score, axis=1)
    return df

if st.button("🔄 Actualizar datos"):
    st.cache_data.clear()

df = load_data()

if df.empty:
    st.error("❌ No se han podido cargar datos de los fondos. Intenta actualizar más tarde.")
    st.stop()

st.sidebar.header("Filtros")

if "País" not in df.columns:
    st.error("❌ La columna 'País' no está disponible en los datos.")
    st.stop()

countries = sorted(df["País"].dropna().unique())
ratings = sorted(df["⭐ Morningstar"].dropna().unique())


sel_countries = st.sidebar.multiselect("País", countries, default=countries)
sel_ratings = st.sidebar.multiselect("Rating", ratings, default=ratings)

df = df[df["País"].isin(sel_countries) & df["⭐ Morningstar"].isin(sel_ratings)]

st.dataframe(df, use_container_width=True)

buffer = io.BytesIO()
df.to_excel(buffer, index=False, engine="openpyxl")

st.download_button(
    "📥 Exportar a Excel",
    data=buffer.getvalue(),
    file_name="fondos.xlsx",
    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
)
