import streamlit as st

import ui
from security import app_mode

st.set_page_config(page_title="Plataforma de Análise Financeira", page_icon="assets/logo.png", layout="wide")
ui.carregar_css()
st.logo("assets/logo.png")

try:
    mode = app_mode()
except ValueError:
    st.error("Configuração inválida. Contate o administrador.")
    st.stop()

# O estado da sessão de um modo não é reutilizado pelo outro.
if st.session_state.get("_app_mode") != mode:
    st.session_state.clear()
    st.session_state["_app_mode"] = mode

if mode == "demo":
    # Dependências da aplicação privada não são importadas neste ramo.
    from views import demo

    st.navigation([st.Page(demo.render, title="Demonstração", default=True)]).run()
elif ui.autenticado():
    from views import aportes, ativo, carteira, comparador, guia, ia

    if st.sidebar.button("Sair", key="_logout"):
        st.session_state.clear()
        st.rerun()

    st.navigation(
        [
            st.Page(carteira.render, title="Carteira", url_path="carteira", icon=":material/account_balance_wallet:", default=True),
            st.Page(ativo.render, title="Valuation", url_path="valuation", icon=":material/query_stats:"),
            st.Page(comparador.render, title="Comparador", url_path="comparador", icon=":material/compare_arrows:"),
            st.Page(aportes.render, title="Aportes", url_path="aportes", icon=":material/savings:"),
            st.Page(ia.render, title="Análise com IA", url_path="ia", icon=":material/auto_awesome:"),
            st.Page(guia.render, title="Guia", url_path="guia", icon=":material/menu_book:"),
        ]
    ).run()
