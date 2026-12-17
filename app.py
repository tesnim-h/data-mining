"""DataMining - point d'entree Streamlit.

L'application est ecrite en HTML/CSS/JavaScript (web/index.html) : tous les
algorithmes (KNN, Naive Bayes, C4.5, CART) tournent dans le navigateur.
Ce fichier se contente de l'afficher en pleine page dans Streamlit.
L'ancienne version Python (scikit-learn) est dans app_classique.py.
"""
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="DataMining", page_icon="📊", layout="wide",
                   initial_sidebar_state="collapsed")

st.markdown(
    """
    <style>
      header[data-testid="stHeader"], footer, #MainMenu,
      [data-testid="stSidebar"], [data-testid="stToolbar"] {display: none !important;}
      .block-container, [data-testid="stMainBlockContainer"] {padding: 0 !important; max-width: 100% !important;}
      [data-testid="stAppViewContainer"] > .main, [data-testid="stMain"] {padding: 0 !important;}
      iframe {display: block; width: 100%; height: 100vh !important; border: 0;}
    </style>
    """,
    unsafe_allow_html=True,
)

html = (Path(__file__).parent / "web" / "index.html").read_text(encoding="utf-8")
components.html(html, height=900, scrolling=True)
