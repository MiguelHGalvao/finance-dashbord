"""Visualização pública isolada: exclusivamente valores inventados e leitura."""
import pandas as pd
import streamlit as st

import ui


def dados_demo() -> pd.DataFrame:
    df = pd.DataFrame([
        ("DEMO-A", "Ação fictícia", 120, 20.00, 24.00),
        ("DEMO-B", "Fundo fictício", 80, 30.00, 28.00),
        ("DEMO-C", "ETF fictício", 40, 45.00, 51.00),
    ], columns=["Ativo fictício", "Categoria", "Quantidade", "Custo unitário", "Preço simulado"])
    df["Investido"] = df["Quantidade"] * df["Custo unitário"]
    df["Valor simulado"] = df["Quantidade"] * df["Preço simulado"]
    return df


def render():
    ui.cabecalho("Demonstração do dashboard", "Carteira simulada · somente leitura")
    st.info("Todos os ativos, preços e quantidades abaixo são fictícios. Não há consulta a carteiras privadas, cotações externas ou IA.")
    df = dados_demo()
    investido = df["Investido"].sum()
    atual = df["Valor simulado"].sum()
    ui.kpis([
        ("Patrimônio simulado", ui.brl(atual), "Valor hipotético"),
        ("Custo simulado", ui.brl(investido), "Dados fictícios"),
        ("Variação simulada", ui.brl(atual-investido), f"{ui.num((atual-investido)/investido*100)}%", "pos" if atual >= investido else "neg"),
    ])
    st.bar_chart(df.set_index("Ativo fictício")[["Investido", "Valor simulado"]])
    st.dataframe(df, hide_index=True)
