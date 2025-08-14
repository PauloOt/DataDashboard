import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

st.set_page_config(page_title="Data Dashboard", layout= "wide")

uploaded_file = st.file_uploader("Escolha um arquivo CSV ou Excel", type=["csv", "xlsx"])

if uploaded_file:

    if uploaded_file.name.endswith("csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)

    st.success("Arquivo carregado com sucesso!")
    st.dataframe(df.head())

    st.subheader("📈 Estatísticas gerais")
    st.write(df.describe())

    numeric_columns = df.select_dtypes(include=['float64', 'int64']).columns.tolist()

    if numeric_columns:
        st.subheader("📊 Gráficos")

        col1, col2 = st.columns(2)

        with col1:
            st.write("**Histograma**")
            coluna_hist = st.selectbox("Escolha a coluna para o histograma", numeric_columns)
            fig, ax = plt.subplots()
            sns.histplot(df[coluna_hist], kde=True, ax=ax)
            st.pyplot(fig)

        with col2:
            st.write("**Gráfico de dispersão interativo**")
            x_axis = st.selectbox("Eixo x", numeric_columns, index =0)
            y_axis = st.selectbox("Eixo y", numeric_columns, index =1)
            fig2 = px.scatter(df, x=x_axis, y=y_axis, color=numeric_columns[0])
            st.pyplot_chart(fig2)
    
    else:
        st.warning("Nenhuma coluna numérica foi encontrada para gráficos")

else:
    st.info("Faça upload de um arquivo para começar a análise")
    

