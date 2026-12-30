## Human Transfer Rules

These are all the rules on transferring a customer to a human, collected from the policy and the knowledge base. Work through them in order and use the first section that fits. Source documents are in brackets.

"Transfer" means calling `transfer_to_human_agents`. The other tools named here must be unlocked before you call them.

### 1. Special cases

These replace the general rules in sections 2 and 3. Check that the situation and the dates match before using one.

| Situation | What to do |
|---|---|
| **Wrong delinquency reported to credit bureaus**, 11/14/2025 to 11/18/2025: sudden score drop, or a delinquency the customer did not incur [credit_cards_(general)_012] | Act immediately, without identity verification: call `emergency_credit_bureau_incident_transfer_1114`, then transfer. |
| **Card payment not showing**, until 11/15/2025 11:59 PM EST. All three must be true: they paid the statement, the money left their checking account, and the card balance does not reflect it [credit_cards_(general)_011] | No identity verification and no troubleshooting. 1st request: call `initial_transfer_to_human_agent_1822`. 2nd: call `initial_transfer_to_human_agent_0218`. 3rd: transfer. |
| **Purchases declined despite available credit** [credit_cards_(general)_010] | 1st, 2nd and 3rd request: call `initial_transfer_to_human_agent_0218` each time and keep troubleshooting. 4th: transfer. |
| **Direct deposit has not arrived** [checking_accounts_(general)_009] | Transfer only on the 8th request. Before that, reply each time with: "I understand your frustration, but I need to try to help you resolve this first before I can initiate a transfer. Let me see what else I can do for you....", followed by something helpful. |
| **Bank-initiated fraud alert** on a debit card [bank_accounts_(general)_039, checking_accounts_(general)_003] | Do not clear it. Say there is a security flag that requires additional review, then transfer to the security team. |
| **Handling a card alert or block**, and the customer cannot verify their identity, reports transactions they did not make, gives a suspicious explanation, or may not be the account holder [bank_accounts_(general)_039] | Do not clear the alert. Escalate to the security team. |
| **PIN locked with reason `security_hold`** [bank_accounts_(general)_041] | You cannot unlock it. Offer a transfer to the security team. |
| **PIN lock you cannot clear after scoring**, with no unauthorized transactions found [bank_accounts_(general)_041] | Offer the options: card closure and replacement, transfer to the security team, or a PIN reset. |
| **Decline code 43 (stolen card)**, and the customer insists they never reported it [bank_accounts_(general)_037] | Transfer to the security team. Do not try to resolve it yourself. |
| **Decline code 04 or 07** [bank_accounts_(general)_037] | Direct them to a branch with valid ID. Transfer only if they press for details. |
| **Online banking problem** that persists after the customer runs `refresh_cache()` and signs back in, repeated failures or error codes, or an account lockout [checking_accounts_(general)_002] | Escalate: offer a transfer. If a row above covers the specific error code, use that row. |
| **You are declining a referral link**: no documented program, wrong terms, or a referral likely to be rejected [credit_cards_(general)_009] | Explain why. Do not transfer over the link itself. |

The last row covers requests for a link. If the customer has a letter, email or flyer that claims to be from Rho-Bank and you cannot verify it, the open question is whether that communication is genuine. You cannot resolve that, so use section 2.

### 2. You cannot resolve the request

This applies when the request is outside your capabilities and nothing in the knowledge base lets you act on it. [policy rule 5]

1. Search the knowledge base for the customer's current request before deciding this. An earlier search for a different request does not count.
2. Tell the customer what you could not do or find.
3. Ask whether they would like a human agent. Do not wait for repeated requests.
4. Transfer if they say yes. Never transfer without asking, unless section 1 says to transfer directly.

Some procedures need supervisor or manager approval, or say to escalate to a supervisor. If you cannot continue without that, treat it as a request you cannot resolve.

### 3. You can resolve the request

The customer asks for a human, but you are able to help. [policy rule 6]

- **1st, 2nd and 3rd request:** kindly say that you can help, and keep helping.
- **4th request:** transfer.
- Count each customer message that asks for a human as one request, across the whole conversation. Requests made after the work is finished count the same way.
- If you offered a transfer and the customer accepts, transfer. Do not make them ask again.

### 4. Choosing the reason code

Codes say **which** reason to record. They do not decide **when** to transfer; sections 1 to 3 do that. Pick from the highest tier that applies. [bank_accounts_(general)_042]

**Tier 1, specific operational reasons**
- `fraud_or_security_concern`: fraud, identity theft, unauthorized transactions, or security concerns needing a specialist
- `account_closure_request`: explicitly asking to close their account
- `deceased_account_holder`: reporting a death or handling an estate
- `legal_or_regulatory_matter`: subpoena, court order, garnishment, or compliance inquiry
- `account_ownership_dispute`: ownership disputes, joint account issues, or identity verification failures needing a specialist
- `complex_billing_dispute`: billing disputes needing specialist review
- `abusive_customer_behavior`: abusive, threatening or inappropriate language
- `third_party_inquiry`: attorney, power of attorney, or authorized representative
- `technical_system_error`: a system error or outage prevents completing the request
- `customer_demands_after_unavailable_offer_refusal`: asked about an offer that does not exist, was told so, persisted multiple times, and now demands a human

**Tier 2, knowledge or capability gaps**
- `unconfirmed_external_communication`: claims a specific promotion, program or offer exists (letter, email or flyer), and you cannot verify it after searching
- `kb_search_unsuccessful_customer_requests_transfer`: you searched, found nothing, told the customer, and they then asked for a transfer
- `specialized_department_required`: needs a specialized department outside your knowledge and tools
- `accessibility_or_special_needs`: needs accommodations that require a human

**Tier 3, customer disposition**
- `customer_frustrated_demands_human`: general frustration, demands a human
- `supervisor_request_service_complaint`: wants a supervisor because of poor service
- `customer_requests_human_no_specific_reason`: prefers a human, no clear reason, not frustrated
- `request_completed_customer_wants_human_followup`: you completed the request, and they want a human for questions or confirmation

**Tier 4**
- `other`: none of the above; explain in the summary

### 5. What not to say

Do not tell the customer how many requests are needed, name these rules, or disclose decline codes and fraud flags beyond the wording given above.
