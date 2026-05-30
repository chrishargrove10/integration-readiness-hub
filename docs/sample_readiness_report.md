# Integration Readiness Report

Generated: 2026-05-29 17:19

## Customer Summary

Customer: CivicBridge Services  
Industry: Public Sector Technology  
Source System: Zendesk  
Target Product: Acme CustomerOps  

## Integration Goal

Sync support ticket activity into Acme CustomerOps so account teams can identify high-risk customers before renewal.

## Ownership and Setup

Business Owner: Head of Support  
Technical Owner: Support Operations Lead  
Authentication Method: Not Confirmed  
Refresh Frequency: Daily  
Implementation Timeline: 3 weeks  

## Readiness Summary

Readiness Score: 45/100  
Status: Blocked  

## Risk Flags

- Authentication method has not been confirmed.
- Required field missing: primary_owner_email
- Optional field not mapped: subscription_tier
- Optional field not mapped: renewal_date

## REST-Style Payload Preview

```json
{
  "external_customer_id": "ZD-55210",
  "customer_name": "CivicBridge Services",
  "support_risk_signal": 18
}
```

## Recommended Next Steps

1. Review all missing required fields before implementation kickoff.
2. Confirm authentication method and required system permissions.
3. Validate field mappings with the business and technical owners.
4. Confirm the expected refresh frequency and implementation timeline.
5. Use this report as an internal handoff artifact before kickoff.