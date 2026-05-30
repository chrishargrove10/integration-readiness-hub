# Integration Readiness Hub

Integration Readiness Hub is a technical product prototype that helps B2B SaaS customers assess whether they are ready to begin an integration before implementation kickoff.

The app lets a user select a mock customer scenario, compare available source system fields against a target product schema, calculate an integration readiness score, flag implementation risks, preview a REST-style JSON payload, and generate a customer-facing readiness report.

## Why This Project Exists

B2B SaaS integrations often slow down when customer data, field mappings, authentication details, and ownership are unclear at kickoff. This can create extra meetings, support tickets, delayed implementation timelines, and poor handoffs between sales, customer success, implementation, product, and technical teams.

This project explores how a self-service readiness tool could help teams identify integration gaps earlier and reduce onboarding friction.

## Features

- Select from mock customer integration scenarios
- Display source system details and available fields
- Compare source fields against a target product schema
- Identify mapped fields, missing required fields, and optional gaps
- Calculate a readiness score from field coverage and setup completeness
- Explain how the readiness score is calculated
- Display product-style readiness metrics
- Generate implementation risk flags
- Preview a REST-style JSON payload
- Generate a customer-facing readiness report
- Download the readiness report as a Markdown file

## Tech Stack

- Python
- Streamlit
- pandas
- JSON
- Git

## Product Scenario

The mock product, Acme CustomerOps, helps customer-facing teams monitor account health, onboarding risk, renewals, and support signals.

The app evaluates whether a customer's source system has the required data and setup details needed to begin an integration with Acme CustomerOps.

Mock source systems include:

- Salesforce
- HubSpot
- Zendesk

## How the Readiness Score Works

The score starts at 100 and subtracts points for common implementation gaps:

- Missing required field: -25 points each
- Missing optional field: -5 points each
- Authentication not confirmed: -20 points
- Missing business owner: -10 points
- Missing technical owner: -10 points

Status thresholds:

- Ready: 85 or higher
- Needs Review: 65 to 84
- Blocked: below 65

## Example Output

For a blocked integration scenario, the app may generate risk flags such as:

- Authentication method has not been confirmed.
- Required field missing: primary_owner_email
- Optional field not mapped: subscription_tier
- Optional field not mapped: renewal_date

It also generates a REST-style payload preview, such as:

```json
{
  "external_customer_id": "ZD-55210",
  "customer_name": "CivicBridge Services",
  "support_risk_signal": 18
}
```

## How to Run Locally

Create and activate a virtual environment:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

Run the Streamlit app:

```powershell
streamlit run app/main.py
```

Then open the local URL shown in the terminal, usually:

```text
http://localhost:8501
```

## Project Structure

```text
integration-readiness-hub/
  app/
    main.py
  data/
    sample_customer_scenarios.json
    source_system_fields.json
    target_product_schema.json
  docs/
    product_brief.md
    project_scope.md
    sample_readiness_report.md
  reports/
  sql/
  tests/
  README.md
  requirements.txt
```

## Portfolio Relevance

This project demonstrates product thinking, customer onboarding awareness, API and JSON fluency, field mapping logic, readiness scoring, technical communication, and implementation handoff design.

It is meant to support roles such as:

- Solution Consultant
- Solutions Engineer
- Technical Customer Success Manager
- Implementation Consultant
- Associate Product Manager
- Product Operations Analyst

## Notes

This is a portfolio prototype using mock data. It does not connect to live Salesforce, HubSpot, Zendesk, or customer systems.SS