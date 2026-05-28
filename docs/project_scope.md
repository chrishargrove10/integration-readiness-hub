# Project Scope: Integration Readiness Hub

## Version 1 Scope

Version 1 will be a working Streamlit prototype using mock customer data and local JSON files.

The app will allow a user to select a customer scenario, review source system fields, compare them against a target product schema, identify missing required fields, preview a REST-style JSON payload, and generate a readiness score with implementation risks.

## Core Workflow

1. User selects a mock customer scenario.
2. App displays the source system and integration goal.
3. App loads available source fields.
4. App compares source fields against required target fields.
5. App calculates field coverage and setup completeness.
6. App generates a readiness score.
7. App displays missing fields, risk flags, and next steps.
8. App creates a sample readiness report.

## Version 1 Data Sources

- `data/sample_customer_scenarios.json`
- `data/source_system_fields.json`
- `data/target_product_schema.json`

## Version 1 Technical Stack

- Python
- Streamlit
- JSON
- pandas
- pytest
- PostgreSQL later in the project

## Planned Future Enhancements

- Store scenarios and results in PostgreSQL
- Add SQL analysis for readiness trends
- Add a product metrics dashboard
- Add report export functionality
- Add a lightweight API-style architecture
- Add a Postman collection if useful

## Recruiter-Relevant Skills

- Product requirements
- Customer onboarding workflows
- API and JSON understanding
- Field mapping logic
- Data validation
- Technical discovery
- Implementation readiness
- Product metrics