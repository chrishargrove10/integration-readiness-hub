import streamlit as st

st.set_page_config(
    page_title="Integration Readiness Hub",
    page_icon="🔌",
    layout="wide",
)

st.title("Integration Readiness Hub")

st.write(
    "A technical product prototype for helping B2B SaaS customers assess "
    "integration readiness before implementation."
)

st.subheader("Prototype Goals")

st.markdown(
    """
    - Capture integration setup details
    - Check required fields and API assumptions
    - Generate a readiness score
    - Flag implementation risks
    - Produce a customer-facing readiness report
    """
)