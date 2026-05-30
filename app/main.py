import json
from datetime import datetime
from pathlib import Path

import pandas as pd
import streamlit as st


BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"


FIELD_MATCHES = {
    "Salesforce": {
        "external_customer_id": "account_id",
        "customer_name": "account_name",
        "subscription_tier": "plan_type",
        "renewal_date": "renewal_date",
        "primary_owner_email": "account_owner_email",
    },
    "HubSpot": {
        "external_customer_id": "company_id",
        "customer_name": "company_name",
        "primary_owner_email": "primary_contact_email",
    },
    "Zendesk": {
        "external_customer_id": "organization_id",
        "customer_name": "organization_name",
        "support_risk_signal": "open_ticket_count",
    },
}


def load_json_file(file_name):
    """Load a JSON file from the data folder."""
    file_path = DATA_DIR / file_name
    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def build_field_mapping(source_system, available_fields, target_fields):
    """Compare source fields against target schema requirements."""
    source_lookup = {field["field_name"]: field for field in available_fields}
    system_matches = FIELD_MATCHES.get(source_system, {})

    mapping_results = []

    for target_field in target_fields:
        target_name = target_field["target_field"]
        matched_source_name = system_matches.get(target_name)
        matched_source = source_lookup.get(matched_source_name)

        if matched_source:
            status = "Mapped"
            sample_value = matched_source["sample_value"]
            source_type = matched_source["data_type"]
        else:
            status = "Missing Required" if target_field["required"] else "Optional Missing"
            sample_value = None
            source_type = None

        mapping_results.append(
            {
                "target_field": target_name,
                "target_label": target_field["label"],
                "required": target_field["required"],
                "expected_type": target_field["expected_type"],
                "matched_source_field": matched_source_name,
                "source_type": source_type,
                "sample_value": sample_value,
                "status": status,
            }
        )

    return mapping_results


def calculate_readiness_score(mapping_results, selected_scenario):
    """Calculate a simple readiness score based on field coverage and setup details."""
    score = 100
    risks = []

    missing_required = [
        item for item in mapping_results if item["status"] == "Missing Required"
    ]

    optional_missing = [
        item for item in mapping_results if item["status"] == "Optional Missing"
    ]

    score -= len(missing_required) * 25
    score -= len(optional_missing) * 5

    if selected_scenario["auth_method"] == "Not Confirmed":
        score -= 20
        risks.append("Authentication method has not been confirmed.")

    if not selected_scenario["business_owner"]:
        score -= 10
        risks.append("Business owner is not assigned.")

    if not selected_scenario["technical_owner"]:
        score -= 10
        risks.append("Technical owner is not assigned.")

    for item in missing_required:
        risks.append(f"Required field missing: {item['target_field']}")

    for item in optional_missing:
        risks.append(f"Optional field not mapped: {item['target_field']}")

    score = max(score, 0)

    if score >= 85:
        status = "Ready"
    elif score >= 65:
        status = "Needs Review"
    else:
        status = "Blocked"

    return score, status, risks


def build_payload_preview(mapping_results):
    """Create a REST-style JSON payload preview from mapped fields."""
    payload = {}

    for item in mapping_results:
        if item["status"] == "Mapped":
            payload[item["target_field"]] = item["sample_value"]

    return payload


def build_readiness_metrics(mapping_results, risk_flags):
    """Summarize field coverage and readiness risk metrics."""
    total_fields = len(mapping_results)
    mapped_fields = len([item for item in mapping_results if item["status"] == "Mapped"])
    missing_required = len(
        [item for item in mapping_results if item["status"] == "Missing Required"]
    )
    optional_missing = len(
        [item for item in mapping_results if item["status"] == "Optional Missing"]
    )

    required_fields = [item for item in mapping_results if item["required"]]
    mapped_required_fields = [
        item for item in required_fields if item["status"] == "Mapped"
    ]

    if total_fields > 0:
        field_coverage = round((mapped_fields / total_fields) * 100)
    else:
        field_coverage = 0

    if required_fields:
        required_coverage = round(
            (len(mapped_required_fields) / len(required_fields)) * 100
        )
    else:
        required_coverage = 0

    return {
        "total_fields": total_fields,
        "mapped_fields": mapped_fields,
        "missing_required": missing_required,
        "optional_missing": optional_missing,
        "field_coverage": field_coverage,
        "required_coverage": required_coverage,
        "risk_count": len(risk_flags),
    }


def build_readiness_report(
    selected_scenario,
    readiness_score,
    readiness_status,
    risk_flags,
    payload_preview,
):
    """Build a customer-facing readiness report as Markdown text."""
    generated_at = datetime.now().strftime("%Y-%m-%d %H:%M")

    if risk_flags:
        risk_section = "\n".join([f"- {risk}" for risk in risk_flags])
    else:
        risk_section = "- No major risks detected."

    payload_section = json.dumps(payload_preview, indent=2)

    report_parts = [
        "# Integration Readiness Report",
        "",
        f"Generated: {generated_at}",
        "",
        "## Customer Summary",
        "",
        f"Customer: {selected_scenario['customer_name']}",
        f"Industry: {selected_scenario['industry']}",
        f"Source System: {selected_scenario['source_system']}",
        f"Target Product: {selected_scenario['target_product']}",
        "",
        "## Integration Goal",
        "",
        selected_scenario["integration_goal"],
        "",
        "## Ownership and Setup",
        "",
        f"Business Owner: {selected_scenario['business_owner']}",
        f"Technical Owner: {selected_scenario['technical_owner']}",
        f"Authentication Method: {selected_scenario['auth_method']}",
        f"Refresh Frequency: {selected_scenario['refresh_frequency']}",
        f"Implementation Timeline: {selected_scenario['implementation_timeline']}",
        "",
        "## Readiness Summary",
        "",
        f"Readiness Score: {readiness_score}/100",
        f"Status: {readiness_status}",
        "",
        "## Risk Flags",
        "",
        risk_section,
        "",
        "## REST-Style Payload Preview",
        "",
        "```json",
        payload_section,
        "```",
        "",
        "## Recommended Next Steps",
        "",
        "1. Review all missing required fields before implementation kickoff.",
        "2. Confirm authentication method and required system permissions.",
        "3. Validate field mappings with the business and technical owners.",
        "4. Confirm the expected refresh frequency and implementation timeline.",
        "5. Use this report as an internal handoff artifact before kickoff.",
    ]

    return "\n".join(report_parts)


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

mapping_results = build_field_mapping(
    source_system,
    available_fields,
    required_target_fields,
)

readiness_score, readiness_status, risk_flags = calculate_readiness_score(
    mapping_results,
    selected_scenario,
)

payload_preview = build_payload_preview(mapping_results)
readiness_metrics = build_readiness_metrics(mapping_results, risk_flags)

readiness_report = build_readiness_report(
    selected_scenario,
    readiness_score,
    readiness_status,
    risk_flags,
    payload_preview,
)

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

st.subheader("Readiness Summary")

metric_col1, metric_col2, metric_col3 = st.columns(3)

metric_col1.metric("Readiness Score", f"{readiness_score}/100")
metric_col2.metric("Status", readiness_status)
metric_col3.metric("Risk Flags", len(risk_flags))

if readiness_status == "Ready":
    st.success("This integration appears ready for implementation kickoff.")
elif readiness_status == "Needs Review":
    st.warning("This integration has some gaps that should be reviewed before kickoff.")
else:
    st.error("This integration has blockers that should be resolved before kickoff.")

with st.expander("How this score is calculated"):
    st.write(
        "The readiness score starts at 100 and subtracts points for missing fields, "
        "unconfirmed authentication, and missing ownership details."
    )

    st.markdown(
        """
        - Missing required field: **-25 points each**
        - Missing optional field: **-5 points each**
        - Authentication not confirmed: **-20 points**
        - Missing business owner: **-10 points**
        - Missing technical owner: **-10 points**
        """
    )

    st.write(
        "Status thresholds: **Ready** is 85 or higher, **Needs Review** is 65 to 84, "
        "and **Blocked** is below 65."
    )

st.subheader("Product Metrics")

product_col1, product_col2, product_col3, product_col4 = st.columns(4)

product_col1.metric(
    "Field Coverage",
    f"{readiness_metrics['field_coverage']}%",
)

product_col2.metric(
    "Required Coverage",
    f"{readiness_metrics['required_coverage']}%",
)

product_col3.metric(
    "Mapped Fields",
    f"{readiness_metrics['mapped_fields']}/{readiness_metrics['total_fields']}",
)

product_col4.metric(
    "Missing Required",
    readiness_metrics["missing_required"],
)

st.subheader("Field Mapping Results")

mapping_df = pd.DataFrame(mapping_results)
st.dataframe(mapping_df, use_container_width=True)

st.subheader("Risk Flags")

if risk_flags:
    for risk in risk_flags:
        st.write(f"- {risk}")
else:
    st.write("No major risks detected.")

st.subheader("REST-Style Payload Preview")

st.json(payload_preview)

st.subheader("Customer-Facing Readiness Report")

st.text_area(
    "Generated report",
    readiness_report,
    height=400,
)

safe_customer_name = selected_scenario["customer_name"].lower().replace(" ", "_")

st.download_button(
    label="Download Readiness Report",
    data=readiness_report,
    file_name=f"{safe_customer_name}_integration_readiness_report.md",
    mime="text/markdown",
)

with st.expander("Available Source Fields"):
    source_df = pd.DataFrame(available_fields)
    st.dataframe(source_df, use_container_width=True)

with st.expander("Target Product Schema"):
    target_df = pd.DataFrame(required_target_fields)
    st.dataframe(target_df, use_container_width=True)