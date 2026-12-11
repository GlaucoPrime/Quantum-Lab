"""Quantum Lab — aplicação principal Streamlit para hospedagem no Render."""
import streamlit as st

st.set_page_config(
    page_title="Quantum Lab",
    page_icon="⚛️",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.title("⚛️ Quantum Lab")
st.subheader("Laboratório interativo de computação quântica")

st.markdown(
    """
Bem-vindo ao **Quantum Lab**. Explore os fundamentos da computação quântica
por meio de experimentos interativos, sem precisar escrever código.

Use o menu lateral para acessar os módulos:

- **Introdução aos qubits:** bits, qubits e superposição.
- **Portas quânticas:** experimente X, H, Z e CNOT.
- **Construtor de circuitos:** monte circuitos com até cinco qubits e execute-os.
- **Emaranhamento:** crie estados de Bell e observe as correlações.
- **Medição quântica:** compare distribuições obtidas com diferentes quantidades de medições.

Os experimentos são executados por simulação com **Qiskit Aer**.
"""
)

col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Qubits suportados", "1–5")
with col2:
    st.metric("Simulador", "Qiskit Aer")
with col3:
    st.metric("Medições disponíveis", "100–5.000")

st.info(
    "Selecione um dos módulos no menu lateral. Os resultados dos experimentos "
    "podem ser exportados nos formatos disponibilizados em cada módulo."
)

st.caption("Quantum Lab — aplicação educacional de computação quântica.")
