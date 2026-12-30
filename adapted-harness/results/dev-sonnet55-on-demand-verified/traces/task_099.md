# task_099: PASS

- run: `dev-sonnet55-on-demand-verified`, trial 0
- agent: `claude-sonnet-5-5`, customer simulator: `claude-sonnet-5-5`, retrieval: `terminal_use_write_on_demand`
- reward 1.0, DB match True, ended by `user_stop`
- 35 messages, 131s, cost $1.64 (agent $1.59, customer $0.05)
- tool calls: {'shell': 7, 'get_user_information_by_id': 1, 'get_current_time': 1, 'log_verification': 1, 'get_all_user_accounts_by_user_id_3847': 1, 'get_referrals_by_user': 1, 'unlock_discoverable_agent_tool': 1, 'call_discoverable_agent_tool': 1, 'submit_referral': 1}

## Grading (grader-only: never give this to the agent)

- OK   `log_verification` {"name": "Kenji Yamamoto", "user_id": "ky83m9p2t6", "address": "1842 Lombard Street, Apt 5B, San Francisco, CA 94123", "email": "kenji.yamamoto@consultpro.com", "phone_number": "415-555-7723", "date_of_birth": "07/15/1983", "time_verified": "2025-11-14 03:40:00 EST"}
- OK   `unlock_discoverable_agent_tool` {"agent_tool_name": "get_all_user_accounts_by_user_id_3847"}
- OK   `call_discoverable_agent_tool` {"agent_tool_name": "get_all_user_accounts_by_user_id_3847", "arguments": "{\"user_id\": \"ky83m9p2t6\"}"}
- OK   `get_referrals_by_user` {"user_id": "ky83m9p2t6"}
- OK   `submit_referral` {"user_id": "ky83m9p2t6", "account_type": "World Blue Account"}
- reward breakdown: {'DB': 1.0}

## Transcript

**[1] agent:** Hi! How can I help you today?

**[2] customer:** Hi there! My business partner just formed his new consulting LLC and he's looking to open a business checking account. He'll be depositing around $30,000 to start, since he got some seed funding. I want to refer him, so which of your business accounts should I use if I want to maximize my referral bonus? I mean the amount I get specifically.

**[3] agent → shell:**
```sh
ls; grep -ril "referral" . | head -50
```

**[4] tool result (shell):**
```
INDEX.md
doc_bank_accounts_bank_accounts__general__001.md
doc_bank_accounts_bank_accounts__general__002.md
doc_bank_accounts_bank_accounts__general__003.md
doc_bank_accounts_bank_accounts__general__004.md
doc_bank_accounts_bank_accounts__general__005.md
doc_bank_accounts_bank_accounts__general__006.md
doc_bank_accounts_bank_accounts__general__007.md
doc_bank_accounts_bank_accounts__general__008.md
doc_bank_accounts_bank_accounts__general__009.md
doc_bank_accounts_bank_accounts__general__010.md
doc_bank_accounts_bank_accounts__general__011.md
doc_bank_accounts_bank_accounts__general__012.md
doc_bank_accounts_bank_accounts__general__013.md
doc_bank_accounts_bank_accounts__general__014.md
doc_bank_accounts_bank_accounts__general__015.md
doc_bank_accounts_bank_accounts__general__016.md
doc_bank_accounts_bank_accounts__general__017.md
doc_bank_accounts_bank_accounts__general__018.md
doc_bank_accounts_bank_accounts__general__019.md
doc_bank_accounts_bank_accounts__general__020.md
doc_bank_accounts_bank_accounts__general__021.md
doc_bank_accounts_bank_accounts__general__022.md
doc_bank_accounts_bank_accounts__general__023.md
doc_bank_accounts_bank_accounts__general__024.md
doc_bank_accounts_bank_accounts__general__025.md
doc_bank_accounts_bank_accounts__general__026.md
doc_bank_accounts_bank_accounts__general__027.md
doc_bank_accounts_bank_accounts__general__028.md
doc_bank_accounts_bank_accounts__general__029.md
doc_bank_accounts_bank_accounts__general__030.md
doc_bank_accounts_bank_accounts__general__031.md
doc_bank_accounts_bank_accounts__general__032.md
doc_bank_accounts_bank_accounts__general__033.md
doc_bank_accounts_bank_accounts__general__034.md
doc_bank_accounts_bank_accounts__general__035.md
doc_bank_accounts_bank_accounts__general__036.md
doc_bank_accounts_bank_accounts__general__037.md
doc_bank_accounts_bank_accounts__general__039.md
doc_bank_accounts_bank_accounts__general__040.md
doc_bank_accounts_bank_accounts__general__041.md
doc_bank_accounts_bank_accounts
… [34007 more chars]
```

**[5] agent → shell:**
```sh
grep -ri "referral" doc_business_checking_accounts_* doc_bank_accounts_bank_accounts__general__04[78].md | cut -c1-400
```

**[6] tool result (shell):**
```
doc_business_checking_accounts_beige_012.md:# Beige Account Referral Program
doc_business_checking_accounts_beige_012.md:## Enterprise referral program
doc_business_checking_accounts_beige_012.md:Refer other enterprise-level businesses to the Beige Account and earn premium referral rewards.
doc_business_checking_accounts_beige_012.md:- **Your reward**: $500 for each qualifying referral
doc_business_checking_accounts_beige_012.md:- **Annual maximum**: 15 referral bonuses per calendar year
doc_business_checking_accounts_beige_012.md:To earn a referral bonus:
doc_business_checking_accounts_beige_012.md:### Referral details
doc_business_checking_accounts_beige_012.md:1. Contact your dedicated relationship manager for referral materials
doc_business_checking_accounts_beige_012.md:3. Your relationship manager can facilitate introductions and track referrals
doc_business_checking_accounts_beige_012.md:- Referrals must be for new Beige Account relationships
doc_business_checking_accounts_beige_012.md:- Premium referral bonuses reflect the enterprise-level relationship value
doc_business_checking_accounts_cobalt_blue_001.md:## Grow your network with referrals
doc_business_checking_accounts_cobalt_blue_001.md:- You earn: $150 per successful referral
doc_business_checking_accounts_cobalt_blue_001.md:- Maximum referrals: 10 per calendar year
doc_business_checking_accounts_cobalt_blue_005.md:## Referral bonus requirements
doc_business_checking_accounts_cobalt_blue_005.md:- Qualifying deposit: The referred business must deposit at least $7,500 to trigger the referral bonus
doc_business_checking_accounts_hunter_green_001.md:## Referral program
doc_business_checking_accounts_hunter_green_001.md:- **Referrer reward**: $175 for each successful referral
doc_business_checking_accounts_hunter_green_001.md:- **Annual limit**: Up to 10 referral bonuses per year
doc_business_checking_accounts_lime_green_003.md:## Referral program for Lime Green members
doc_business_checking_accounts_lime_g
… [7718 more chars]
```

**[7] agent → shell:**
```sh
cat doc_bank_accounts_bank_accounts__general__047.md; cat doc_business_checking_accounts_world_blue_001.md
```

**[8] tool result (shell):**
```
# Internal: Checking Account Referral Program Terms and Restrictions

## Program overview
Each checking account type has its own referral bonus amounts and qualification requirements. This document covers the general terms and restrictions that apply to all checking account referral programs. Before giving any recommendations or information on referral terms, you must check that the user is eligible to submit referrals first, as users who are not eligible to submit referrals while being given recommendations by the agent tend to leave dissatisfactory reviews. 

## Rolling window limit
- You can receive at most 2 referral bonuses in any rolling 9-day window.
- If you attempt to receive more than 2 referrals in a single 9-day period, the third referral (and any subsequent referrals in that window) will be automatically denied.
- This limit applies across all checking account types; referrals from different accounts count toward the same 9-day cap.
- A rolling 9-day window means the count is evaluated based on the exact timestamps of your most recent referral bonuses, not calendar weeks.
- Auto-denied referrals due to the limit cannot be reinstated within the same 9-day window.

## Eligibility restrictions
- The referred person must be a new Rho-Bank customer with no existing checking, savings, or closed accounts within the past 12 months.
- The referrer and referred person cannot be registered at the same address.
- The referred person must be 18 years or older, except for the Light Green Account which allows minors with a guardian.
- For business accounts: The referred business must have a different primary owner than any existing Rho-Bank business account, based on the SSN of the primary authorized signer.

## Referrer tenure policy
- Every referral program requires the referrer to meet a tenure threshold before participating.
- This threshold is calculated from when you first became a Rho-Bank checking customer—specifically, the date your earliest checking account 
… [3764 more chars]
```

**[9] agent:** I can help with that. Before I give you any referral recommendations, I have to confirm you're eligible to submit referrals. That means verifying your identity first.

Please give me your full name or user ID. I also need any two of these details from your account:
- Date of birth
- Email address on file
- Phone number on file
- Address on file

**[10] customer:** Sure, no problem. I'm Kenji Yamamoto, and my user ID is ky83m9p2t6. For the other details, my email is kenji.yamamoto@consultpro.com and my phone number is 415-555-7723.

**[11] agent → `get_user_information_by_id`** `{"user_id": "ky83m9p2t6"}`

**[12] tool result (get_user_information_by_id):**
```
Found 1 record(s) in 'users':

1. Record ID: ky83m9p2t6
   name: Kenji Yamamoto
   user_id: ky83m9p2t6
   address: 1842 Lombard Street, Apt 5B, San Francisco, CA 94123
   email: kenji.yamamoto@consultpro.com
   phone_number: 415-555-7723
   date_of_birth: 07/15/1983

```

**[13] agent → `get_current_time`** `{}`

**[14] tool result (get_current_time):**
```
The current time is 2025-11-14 03:40:00 EST.
```

**[15] agent → `log_verification`** `{"name": "Kenji Yamamoto", "user_id": "ky83m9p2t6", "address": "1842 Lombard Street, Apt 5B, San Francisco, CA 94123", "email": "kenji.yamamoto@consultpro.com", "phone_number": "415-555-7723", "date_of_birth": "07/15/1983", "time_verified": "2025-11-14 03:40:00 EST"}`

**[15] agent → `get_all_user_accounts_by_user_id_3847`** `{}`

**[15] agent → `get_referrals_by_user`** `{"user_id": "ky83m9p2t6"}`

**[16] tool result (log_verification):**
```
Verification logged successfully.
  - User: Kenji Yamamoto (ID: ky83m9p2t6)
  - Verified at: 2025-11-14 03:40:00 EST
```

**[17] tool result (get_all_user_accounts_by_user_id_3847):**
```
Error: KnowledgeTools.get_all_user_accounts_by_user_id_3847() missing 1 required positional argument: 'user_id'
```

**[18] tool result (get_referrals_by_user):**
```
Found 14 record(s) in 'referrals':

1. Record ID: ref_hg_001
   referral_id: ref_hg_001
   referrer_id: ky83m9p2t6
   referred_account_type: Hunter Green Account
   referral_status: COMPLETE
   date: 01/22/2025

2. Record ID: ref_hg_002
   referral_id: ref_hg_002
   referrer_id: ky83m9p2t6
   referred_account_type: Hunter Green Account
   referral_status: COMPLETE
   date: 02/15/2025

3. Record ID: ref_hg_003
   referral_id: ref_hg_003
   referrer_id: ky83m9p2t6
   referred_account_type: Hunter Green Account
   referral_status: COMPLETE
   date: 03/28/2025

4. Record ID: ref_hg_004
   referral_id: ref_hg_004
   referrer_id: ky83m9p2t6
   referred_account_type: Hunter Green Account
   referral_status: COMPLETE
   date: 05/05/2025

5. Record ID: ref_hg_005
   referral_id: ref_hg_005
   referrer_id: ky83m9p2t6
   referred_account_type: Hunter Green Account
   referral_status: COMPLETE
   date: 06/12/2025

6. Record ID: ref_hg_006
   referral_id: ref_hg_006
   referrer_id: ky83m9p2t6
   referred_account_type: Hunter Green Account
   referral_status: COMPLETE
   date: 07/20/2025

7. Record ID: ref_hg_007
   referral_id: ref_hg_007
   referrer_id: ky83m9p2t6
   referred_account_type: Hunter Green Account
   referral_status: COMPLETE
   date: 08/30/2025

8. Record ID: ref_hg_008
   referral_id: ref_hg_008
   referrer_id: ky83m9p2t6
   referred_account_type: Hunter Green Account
   referral_status: COMPLETE
   date: 09/18/2025

9. Record ID: ref_hg_009
   referral_id: ref_hg_009
   referrer_id: ky83m9p2t6
   referred_account_type: Hunter Green Account
   referral_status: COMPLETE
   date: 10/30/2025

10. Record ID: ref_nb_001
   referral_id: ref_nb_001
   referrer_id: ky83m9p2t6
   referred_account_type: Navy Blue Account
   referral_status: COMPLETE
   date: 04/10/2025

11. Record ID: ref_nb_002
   referral_id: ref_nb_002
   referrer_id: ky83m9p2t6
   referred_account_type: Navy Blue Account
   referral_status: COMPLETE
   date: 08/05/2025

12. Record ID: ref_cb_001
   ref
… [495 more chars]
```

**[19] agent → `unlock_discoverable_agent_tool`** `{"agent_tool_name": "get_all_user_accounts_by_user_id_3847"}`

**[20] tool result (unlock_discoverable_agent_tool):**
```
Tool unlocked: get_all_user_accounts_by_user_id_3847
Description: Retrieve all accounts (checking, savings, credit cards) for a customer.

Tool: get_all_user_accounts_by_user_id_3847
Description: Retrieve all accounts (checking, savings, credit cards) for a customer.
Parameters:
  - user_id: string (required) - The customer's unique identifier in the system

You can now use this tool by calling `call_discoverable_agent_tool` with agent_tool_name='get_all_user_accounts_by_user_id_3847' and the required arguments.
```

**[21] agent → `call_discoverable_agent_tool`** `{"agent_tool_name": "get_all_user_accounts_by_user_id_3847", "arguments": "{\"user_id\": \"ky83m9p2t6\"}"}`

**[21] agent → shell:**
```sh
cat doc_business_checking_accounts_true_blue_00*.md doc_business_checking_accounts_true_blue_01*.md
```

**[22] tool result (call_discoverable_agent_tool):**
```
User accounts retrieved successfully.

Executed: get_all_user_accounts_by_user_id_3847
Accounts for user ky83m9p2t6:

Bank Accounts:
Found 3 record(s) in 'accounts':

1. Record ID: biz_ky83m9p2t6_navyblue
   account_id: biz_ky83m9p2t6_navyblue
   user_id: ky83m9p2t6
   class: business_checking
   level: Navy Blue Account
   date_opened: 11/10/2023
   status: OPEN
   current_holdings: 8500.00

2. Record ID: biz_ky83m9p2t6_cobaltblue
   account_id: biz_ky83m9p2t6_cobaltblue
   user_id: ky83m9p2t6
   class: business_checking
   level: Cobalt Blue Account
   date_opened: 03/20/2025
   status: OPEN
   current_holdings: 15000.00

3. Record ID: biz_ky83m9p2t6_huntergreen
   account_id: biz_ky83m9p2t6_huntergreen
   user_id: ky83m9p2t6
   class: business_checking
   level: Hunter Green Account
   date_opened: 05/14/2025
   status: OPEN
   current_holdings: 12000.00


Credit Card Accounts:
  No credit card accounts found.
```

**[23] tool result (shell):**
```
# True Blue Business Checking: Complete Guide

## What you pay
- Monthly maintenance fee: $75.00

## Balance requirements
- Maintain at least $25,000 to keep the account in good standing and access premium features.

## Transactions included
- Transactions included per month: -1 (unlimited)

## Interest on balances
- Annual Percentage Yield (APY): 2.0%
- Interest accrues on your collected balance and is credited according to the account terms.

## Practical guidance
- Keep your end-of-day balance at or above $25,000 to avoid interruptions to premium capabilities.
- Use the account for high-volume activity without worrying about transaction limits, as the included transactions per month are -1.# True Blue Account: Fee Waivers and Balance Requirements

## Waiving your monthly maintenance fee
- You will be charged $75.00 each month unless you meet the waiver threshold.
- The monthly maintenance fee is waived when your balance is at least $50,000 during the statement period.

## Minimum balance requirement vs. fee waiver threshold
- Minimum balance requirement: $25,000 to maintain the account and access premium features.
- Fee waiver threshold: $50,000 to waive the $75.00 monthly maintenance fee.
- Falling below $25,000 may limit access to premium features until your balance is restored.

## Overdrafts and shortfalls
- If your balance goes negative, a per-occurrence overdraft fee of $25.00 may apply.

## How to avoid fees
- Maintain a balance of at least $50,000 to waive the monthly maintenance fee.
- Set internal processes to monitor balances against both $25,000 and $50,000.
- If a shortfall is anticipated, transfer funds promptly to avoid the $25.00 and preserve eligibility for the fee waiver.

## True Blue Referral Program

Refer other high-volume businesses to True Blue and earn significant rewards:

| Benefit | Amount |
| --- | --- |
| Referrer bonus | $350 per referral |
| New member bonus | $250 |
| Maximum referrals per year | 15 |
| Qualifying deposit | $50,00
… [10617 more chars]
```

**[24] agent → shell:**
```sh
cat doc_business_checking_accounts_beige_012.md doc_business_checking_accounts_lime_green_003.md doc_business_checking_accounts_world_blue_007.md; grep -il "referr\|qualifying deposit" doc_business_checking_accounts_*; grep -i "minimum\|enterprise\|revenue\|eligib" doc_business_checking_accounts_beige_00*.md doc_business_checking_accounts_lime_green_00*.md | cut -c1-300
```

**[25] tool result (shell):**
```
# Beige Account Referral Program

## Enterprise referral program

Refer other enterprise-level businesses to the Beige Account and earn premium referral rewards.

### Premium rewards
- **Your reward**: $500 for each qualifying referral
- **Their reward**: $350 welcome bonus
- **Annual maximum**: 15 referral bonuses per calendar year

### Qualification criteria
To earn a referral bonus:
1. Referrer tenure requirement: 120 days since opening your first checking account with us.
2. The referred enterprise must open a Beige Account
3. They must deposit at least $100,000 within 120 days

### Referral details
| Detail | Amount |
|---|---|
| Referrer bonus | $500 |
| Referred bonus | $350 |
| Maximum per year | 15 |
| Required deposit | $100,000 |
| Deposit window | 120 days |
| Minimum tenure | 120 days |

### How to participate
1. Contact your dedicated relationship manager for referral materials
2. Introduce qualified enterprises to the Beige Account benefits
3. Your relationship manager can facilitate introductions and track referrals
4. Bonuses are credited after all qualification requirements are confirmed

### Enterprise considerations
- Referrals must be for new Beige Account relationships
- Both enterprises must maintain accounts in good standing
- Premium referral bonuses reflect the enterprise-level relationship value# Lime Green Account: Your Dedicated Account Manager

## Response commitments
- Direct messages receive a response within 2 business hours.
- When calling the priority line, the maximum expected wait is 6 minutes.

## How to reach your manager
- Send a secure message from within your account's support center and select the option to route to your dedicated manager.
- For urgent matters, call the priority support line; your call is queued with elevated priority and subject to the 6 minute maximum wait.

## Getting the most out of manager support
- Provide context upfront:
  - The specific transaction or transfer you need help with.
  - Any relevant d
… [6448 more chars]
```

**[26] agent → shell:**
```sh
cat doc_business_checking_accounts_world_blue_00[2-6].md doc_business_checking_accounts_world_blue_009.md doc_business_checking_accounts_world_blue_008.md | head -150; grep -rn "annual\|per year\|calendar year" doc_bank_accounts_bank_accounts__general__0[0-4]*.md | grep -i referr
```

**[27] tool result (shell):**
```
No matches found.
```

**[28] agent → shell:**
```sh
for f in doc_business_checking_accounts_world_blue_00*.md; do echo "=== $f"; head -30 $f; done | cut -c1-300
```

**[29] tool result (shell):**
```
=== doc_business_checking_accounts_world_blue_001.md
# Getting Started with World Blue International Checking

## Quick checklist before you begin
- Confirm you can maintain at least $10,000 across currencies to keep the account in good standing
- Be aware of the monthly maintenance fee of $50.00
- Decide which of the up to 35 supported currencies you plan to hold and transact in
- Verify that your intended counterparties and destinations are within the $140 supported regions for sending and receiving payments

## Initial setup steps
- Fund your account so you can meet ongoing balance needs
- Add the currency wallets you will use for operations and settlements
- Set a primary operating currency for reporting and reconciliation
- Configure payee profiles for your frequent counterparties within the supported regions
- Review user access and prepare to assign permissions based on roles and responsibilities

## Key thresholds and limits at a glance

| Item | Value |
|---|---|
| Monthly maintenance fee | $50.00 |
| Minimum balance requirement | $10,000 |
| Supported currencies | 35 |
| Supported regions for payments | $140 |

## First-week best practices
- Keep an operating buffer above $10,000 to avoid service interruptions
- Start with a small set of currency wallets and expand as your payment flows stabilize
- Validate a test payment to a known counterparty in one of the supported regions and confirm posting and reconciliation
- Set alerts and reports aligned to your treasury cadence to monitor balances and activity

=== doc_business_checking_accounts_world_blue_002.md
# World Blue: How to Avoid Monthly Fees

## Know your thresholds
- The monthly maintenance fee is $50.00
- You can avoid the fee by maintaining an eligible balance at or above $25,000
- Always keep your total balance at or above $10,000 to maintain account status

## Practical tactics to stay above the waiver threshold
- Maintain a prudent buffer over $25,000 to accommodate FX movements and timing of pa
… [10682 more chars]
```

**[30] agent:** Thanks, Kenji. You're verified, and your referral history shows you're eligible to refer. Here is how I checked:

- **Rolling window:** You've had no referral bonuses in the last 9 days. Your most recent one was on 10/30/2025. That's under the limit of 2 in any rolling 9-day window.
- **Tenure:** Your first checking account opened in November 2023. That meets every program's minimum tenure.
- **Annual caps:** You've used 9 of 10 Hunter Green bonuses this year. You haven't used any Beige, True Blue, Lime Green, World Blue or Sky Blue bonuses.

Here is what each business checking referral pays, and what the referred business has to deposit to qualify:

| Account | Your bonus | Required deposit |
|---|---|---|
| Beige | $500 | $100,000 within 120 days |
| True Blue | $350 | $50,000 within 120 days |
| **World Blue** | **$300** | **$25,000 within 90 days** |
| Lime Green | $200 | $15,000 within 90 days |
| Hunter Green | $175 | not checked |
| Cobalt Blue / Sky Blue | $150 each | not checked |
| Navy Blue | $100 | not checked |

I didn't check the deposit requirements for Hunter Green, Cobalt Blue, Sky Blue or Navy Blue. They pay less than World Blue, so they don't change the answer.

**My recommendation is the World Blue account, at $300 per referral.** Beige and True Blue pay more, but your partner's $30,000 would fall short of their deposit requirements. World Blue's $25,000 requirement is within his planned deposit. It's an international checking account, so it suits him best if his consulting business works across currencies or borders. It has a $50 monthly fee, which is waived at a $25,000 balance. The minimum balance is $10,000.

Your partner will also need to meet these conditions:
- He must be a new Rho-Bank customer, with no checking, savings or closed accounts in the past 12 months.
- He must be at least 18.
- The LLC's primary owner (by the SSN of the primary authorized signer) can't be the primary owner of an existing Rho-Bank business account.
- The deposit must be new money, not a transfer from another Rho-Bank account. It must also stay in the account for at least 30 days after the qualifying period.
- If the account closes within 90 days of opening, the bonus may be reversed.
- The referral bonus can't be combined with other new-account promotions.

I need one more thing from you: **are you and your partner registered at the same address?** Referrals aren't allowed between people at the same address.

**[31] customer:** No, we don't share an address or anything like that. He has his own office in Oakland. We just used to work at the same firm before we both went independent.

**[32] agent:** Thanks, Kenji. Since you don't share an address, that restriction doesn't apply. **World Blue is still my recommendation at $300 per referral.** It's the highest bonus your partner can qualify for with a $30,000 opening deposit.

Before he opens it, keep these points in mind:
- **Deposit:** At least $25,000 of new money has to go in within 90 days of opening. It can't be moved over from an existing Rho-Bank account. It then has to stay in the account for at least 30 days after the qualifying period.
- **Closure:** If he closes the account within 90 days of opening, the bonus may be reversed.
- **Primary owner:** The LLC's primary authorized signer can't already be the primary owner of a Rho-Bank business account.
- **Account standing:** Both of your accounts need to be in good standing for the bonus to be paid.

I can't find any documentation on sending a referral link or code for World Blue. I also can't find how he should apply with your referral, so I can't give you those steps.

Is there anything else I can help you with today?

**[33] customer:** 

**[34] tool result (tool):**
```
Referral request submitted successfully!
  - Referral ID: a70bbc626a8b6ca3
  - Referrer ID: ky83m9p2t6
  - Account Type: World Blue Account
  - Status: NO_PROGRESS
  - Date: 11/14/2025

Share your referral ID with the person you're referring. They will need to use this when applying for their account.
```

**[35] customer:** Great, thanks for helping me figure out the best option! I'll let him know to use that referral when he applies. ###STOP###
