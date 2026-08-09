import streamlit as st
import pandas as pd
from pathlib import Path

# =========================================================
# CONFIGURAÇÃO
# =========================================================

st.set_page_config(
    page_title="Datathon - Passos Mágicos",
    page_icon="📊",
    layout="wide"
)

# =========================================================
# CARREGAMENTO DOS DADOS
# =========================================================

BASE_PATH = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "BASE DE DADOS PEDE 2024 - DATATHON.xlsx"
)

if not BASE_PATH.exists():
    st.error(f"Base de dados não encontrada: {BASE_PATH}")
    st.stop()

df = pd.read_excel(BASE_PATH)

# =========================================================
# TÍTULO
# =========================================================

st.title("📊 Datathon - Passos Mágicos")
st.subheader("Análise de desempenho, engajamento e risco de defasagem")

# =========================================================
# FILTROS
# =========================================================

st.sidebar.header("🔎 Filtros")

df_filtrado = df.copy()

if "Fase" in df.columns:
    fases = sorted(df["Fase"].dropna().unique())
    fase = st.sidebar.multiselect(
        "Fase",
        fases,
        default=fases
    )
    df_filtrado = df_filtrado[df_filtrado["Fase"].isin(fase)]

if "Gênero" in df.columns:
    generos = sorted(df["Gênero"].dropna().unique())
    genero = st.sidebar.multiselect(
        "Gênero",
        generos,
        default=generos
    )
    df_filtrado = df_filtrado[df_filtrado["Gênero"].isin(genero)]

# =========================================================
# KPIs
# =========================================================

st.markdown("### Visão geral")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("👥 Alunos", len(df_filtrado))

with col2:
    st.metric("📊 Variáveis", len(df.columns))

with col3:
    if "INDE" in df_filtrado.columns:
        inde_medio = pd.to_numeric(
            df_filtrado["INDE"], errors="coerce"
        ).mean()
        st.metric("📈 INDE médio", f"{inde_medio:.2f}")
    else:
        st.metric("📈 INDE médio", "N/D")

with col4:
    if "IEG" in df_filtrado.columns:
        ieg_medio = pd.to_numeric(
            df_filtrado["IEG"], errors="coerce"
        ).mean()
        st.metric("🤝 IEG médio", f"{ieg_medio:.2f}")
    else:
        st.metric("🤝 IEG médio", "N/D")

st.divider()

# =========================================================
# GRÁFICOS
# =========================================================

st.markdown("### Principais indicadores")

col1, col2 = st.columns(2)

# INDE por faixa
with col1:
    if "INDE" in df_filtrado.columns:
        inde = pd.to_numeric(
            df_filtrado["INDE"], errors="coerce"
        ).dropna()

        faixas = pd.cut(
            inde,
            bins=[0, 5, 6, 7, 8, 9, 10],
            labels=[
                "Até 5",
                "5–6",
                "6–7",
                "7–8",
                "8–9",
                "9–10"
            ]
        )

        distribuicao = faixas.value_counts().sort_index()

        st.markdown("**Distribuição do INDE**")
        st.bar_chart(distribuicao)

# IDA x IEG
with col2:
    if "IDA" in df_filtrado.columns and "IEG" in df_filtrado.columns:

        temp = df_filtrado[["IDA", "IEG"]].copy()

        temp["IDA"] = pd.to_numeric(
            temp["IDA"], errors="coerce"
        )

        temp["IEG"] = pd.to_numeric(
            temp["IEG"], errors="coerce"
        )

        temp = temp.dropna()

        if len(temp) > 0:
            medias = pd.DataFrame({
                "Média": [
                    temp["IDA"].mean(),
                    temp["IEG"].mean()
                ]
            }, index=["IDA", "IEG"])

            st.markdown("**Desempenho acadêmico × engajamento**")
            st.bar_chart(medias)

st.divider()

# =========================================================
# PRINCIPAIS INSIGHTS
# =========================================================

st.markdown("### 💡 Principais insights")

st.info(
    """
**1. O risco de defasagem é multidimensional**

A situação acadêmica dos alunos não deve ser avaliada a partir de um único indicador.
A combinação entre desempenho acadêmico e engajamento apresentou diferenças relevantes no INDE.

**2. Desempenho e engajamento estão relacionados à situação acadêmica**

Alunos com melhores indicadores de desempenho e engajamento apresentam, em média,
melhores resultados no INDE.

**3. O acompanhamento deve considerar múltiplos indicadores**

IDA, IEG e INDE devem ser analisados conjuntamente para identificar alunos que podem
necessitar de maior acompanhamento.
"""
)

st.divider()

# =========================================================
# BASE DE DADOS
# =========================================================

with st.expander("📋 Visualizar base de dados"):
    st.dataframe(
        df_filtrado,
        width="stretch",
        height=400
    )

st.success("Dashboard carregado com sucesso!")

# ============================================================
# PREVISÃO DE RISCO DE DEFASAGEM
# ============================================================

import joblib

MODEL_PATH = Path(__file__).resolve().parent.parent / "models" / "modelo_risco.pkl"

try:
    modelo_risco = joblib.load(MODEL_PATH)

    st.divider()

    st.markdown("## 🔮 Previsão de risco de defasagem")
    st.write(
        "Informe os indicadores do aluno para estimar a probabilidade "
        "de entrada em situação de risco."
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        inde = st.number_input("INDE", min_value=0.0, max_value=10.0, value=6.5)

    with col2:
        iaa = st.number_input("IAA", min_value=0.0, max_value=10.0, value=7.0)

    with col3:
        ieg = st.number_input("IEG", min_value=0.0, max_value=10.0, value=7.0)

    with col4:
        ips = st.number_input("IPS", min_value=0.0, max_value=10.0, value=7.0)

    col5, col6, col7, col8 = st.columns(4)

    with col5:
        ida = st.number_input("IDA", min_value=0.0, max_value=10.0, value=6.5)

    with col6:
        ipv = st.number_input("IPV", min_value=0.0, max_value=10.0, value=7.0)

    with col7:
        mat = st.number_input("Matemática", min_value=0.0, max_value=10.0, value=6.5)

    with col8:
        por = st.number_input("Português", min_value=0.0, max_value=10.0, value=6.5)

    if st.button("🔎 Calcular risco", type="primary"):

        entrada = pd.DataFrame([{
            "INDE": inde,
            "IAA": iaa,
            "IEG": ieg,
            "IPS": ips,
            "IDA": ida,
            "IPV": ipv,
            "Mat": mat,
            "Por": por
        }])

        try:
            probabilidade = modelo_risco.predict_proba(entrada)[0][1]
            risco = modelo_risco.predict(entrada)[0]

            st.metric(
                "Probabilidade de risco",
                f"{probabilidade:.1%}"
            )

            st.info(f"Classificação prevista: **{risco}**")

        except Exception as e:
            st.error(f"Erro ao realizar a previsão: {e}")

except Exception as e:
    st.warning(
        "Modelo preditivo ainda não disponível. "
        f"Verifique o arquivo: {MODEL_PATH}"
    )