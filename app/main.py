import json
from pathlib import Path

import pandas as pd
import streamlit as st


BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"


def load_json_file(file_name):
    """Load a JSON file from the data folder."""
    file_path = DATA_DIR / file_name
    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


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

scenarios = load_json_file("sample_customer_scenarios.json")
source_fields = load_json_file("source_system_fields.json")
target_schema = load_json_file("target_product_schema.json")

scenario_names = [scenario["customer_name"] for scenario in scenarios]

selected_customer = st.selectbox(
    "Select a customer scenario",
    scenario_names,
)

selected_scenario = next(
    scenario for scenario in scenarios if scenario["customer_name"] == selected_customer
)

source_system = selected_scenario["source_system"]
available_fields = source_fields.get(source_system, [])
required_target_fields = target_schema["required_fields"]

st.subheader("Customer Scenario")

col1, col2 = st.columns(2)

with col1:
    st.write(f"**Customer:** {selected_scenario['customer_name']}")
    st.write(f"**Industry:** {selected_scenario['industry']}")
    st.write(f"**Source System:** {selected_scenario['source_system']}")
    st.write(f"**Target Product:** {selected_scenario['target_product']}")

with col2:
    st.write(f"**Business Owner:** {selected_scenario['business_owner']}")
    st.write(f"**Technical Owner:** {selected_scenario['technical_owner']}")
    st.write(f"**Auth Method:** {selected_scenario['auth_method']}")
    st.write(f"**Refresh Frequency:** {selected_scenario['refresh_frequency']}")

st.write("**Integration Goal:**")
st.info(selected_scenario["integration_goal"])

st.subheader("Available Source Fields")

source_df = pd.DataFrame(available_fields)
st.dataframe(source_df, use_container_width=True)

st.subheader("Target Product Schema")

target_df = pd.DataFrame(required_target_fields)
st.dataframe(target_df, use_container_width=True)