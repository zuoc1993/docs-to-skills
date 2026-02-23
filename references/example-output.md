# Example: Document to Skill Conversion

Demonstrates the full conversion from a source document to a generated SKILL.md.

## Input Document (excerpt)

A fictional SOP document for "Customer Refund Processing":

```text
Customer Refund Processing Procedure
Version 2.1 — Finance Department

1. Purpose
This document defines the standard procedure for processing customer refund
requests. All support agents must follow this procedure.

2. Definitions
- Refund Window: 30 calendar days from purchase date
- Partial Refund: Refund of a portion of the original payment
- Chargeback: A refund initiated by the payment processor

3. Eligibility Rules
- Product must be within the Refund Window
- Customer must provide proof of purchase (order ID or receipt)
- Digital products are non-refundable after download
- Subscription refunds are prorated to remaining days

4. Process Steps
Step 1: Verify the customer's identity and locate the order
Step 2: Check refund eligibility against Section 3 rules
Step 3: If eligible, determine refund type:
  - Full refund: product returned unused or defective
  - Partial refund: product partially used or subscription
Step 4: Process refund in payment system
  - Credit card: initiate reversal (3-5 business days)
  - PayPal: send refund via PayPal API
  - Store credit: add to customer wallet immediately
Step 5: Send confirmation email to customer
Step 6: Log the refund in the tracking spreadsheet

5. Common Issues
- Expired refund window: Escalate to supervisor
- Missing proof of purchase: Ask customer to check email for order confirmation
- Chargeback already filed: Do NOT process refund (double refund risk)
```

## Extracted Knowledge Structure

### Content Type Analysis

| Signal | Type | Evidence |
|--------|------|----------|
| Definitions section | Concept Knowledge | Terms with explanations |
| Eligibility Rules | Rules/Constraints | "must", conditional logic |
| Process Steps | Workflow | Sequential numbered steps with branches |
| Common Issues | Best Practices | Troubleshooting patterns |

**Primary type**: Workflow skill (process-driven with embedded rules)

### Extracted Components

**Concepts**: Refund Window (30 days), Partial Refund, Chargeback
**Rules**: 4 eligibility rules with conditions
**Workflow**: 6-step process with conditional branches at steps 3 and 4
**Error handling**: 3 common issues with resolution paths

## Generated Output

### SKILL.md

```markdown
---
name: customer-refund-processing
description: Process customer refund requests following standard SOP. Use when handling refund requests, checking refund eligibility, processing payment reversals, or troubleshooting refund issues.
---

# Customer Refund Processing

Standard procedure for processing customer refund requests (v2.1, Finance Dept).

## Key Terms

| Term | Definition |
|------|-----------|
| Refund Window | 30 calendar days from purchase date |
| Partial Refund | Refund of a portion of the original payment |
| Chargeback | Refund initiated by the payment processor |

## Eligibility Rules

ALL must be met:
- Within 30-day Refund Window
- Proof of purchase provided (order ID or receipt)
- NOT a digital product already downloaded
- Subscriptions: prorated to remaining days

## Workflow

1. **Verify identity** and locate order
2. **Check eligibility** against rules above
3. **Determine refund type**:
   - Full: product returned unused or defective
   - Partial: product partially used or subscription proration
4. **Process payment**:
   - Credit card → initiate reversal (3-5 business days)
   - PayPal → send via PayPal API
   - Store credit → add to wallet immediately
5. **Send confirmation** email to customer
6. **Log refund** in tracking spreadsheet

## Troubleshooting

| Issue | Action |
|-------|--------|
| Expired refund window | Escalate to supervisor |
| Missing proof of purchase | Ask customer to check email for order confirmation |
| Chargeback already filed | Do NOT process refund (double refund risk) |
```

### Notes on This Conversion

- **Compression**: 40+ lines of prose reduced to structured tables and lists
- **Preserved**: All eligibility rules, process steps, decision branches, and error handling
- **Removed**: Verbose explanations, section numbers, version metadata (kept as subtitle)
- **Structure**: Single SKILL.md — content fits well under 500 lines
- **Skill type**: Workflow with embedded reference tables
