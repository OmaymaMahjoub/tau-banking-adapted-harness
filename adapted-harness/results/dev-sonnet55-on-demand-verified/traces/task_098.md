# task_098: PASS

- run: `dev-sonnet55-on-demand-verified`, trial 0
- agent: `claude-sonnet-5-5`, customer simulator: `claude-sonnet-5-5`, retrieval: `terminal_use_write_on_demand`
- reward 1.0, DB match True, ended by `user_stop`
- 42 messages, 166s, cost $1.48 (agent $1.43, customer $0.05)
- tool calls: {'shell': 11, 'get_user_information_by_email': 1, 'get_current_time': 1, 'log_verification': 1, 'get_referrals_by_user': 1, 'unlock_discoverable_agent_tool': 1, 'call_discoverable_agent_tool': 1, 'submit_referral': 1}

## Grading (grader-only: never give this to the agent)

- OK   `log_verification` {"name": "Park Joon-ho", "user_id": "pj94k7x3m2", "address": "847 Oak Street, Apt 12, Portland, OR 97201", "email": "joonho.park@gmail.com", "phone_number": "503-555-8847", "date_of_birth": "03/22/1994", "time_verified": "2025-11-14 03:40:00 EST"}
- OK   `get_referrals_by_user` {"user_id": "pj94k7x3m2"}
- OK   `submit_referral` {"user_id": "pj94k7x3m2", "account_type": "Blue Account"}
- reward breakdown: {'DB': 1.0}

## Transcript

**[1] agent:** Hi! How can I help you today?

**[2] customer:** Hey! My roommate just got her first real job and she's going to deposit her first paycheck, around $600 I think. I want to refer her to open one of the accounts you guys offer. Which one should I use to get us the best combined referral bonus? Like, the total of what I get plus what she gets?

**[3] agent → shell:**
```sh
cd . && ls | head -100 && grep -rli "referral" . | head -50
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
… [4817 more chars]
```

**[5] agent → shell:**
```sh
grep -rli "referral" . | wc -l; grep -i "referral" INDEX.md; grep -rn -i "referral bonus\|referral" doc_bank_accounts_bank_accounts__general__047.md doc_bank_accounts_bank_accounts__general__048.md
```

**[6] tool result (shell):**
```
      40
- **doc_bank_accounts_bank_accounts__general__047.md** - Internal: Checking Account Referral Program Terms and Restrictions
- **doc_bank_accounts_bank_accounts__general__048.md** - FAQ: Checking Account Referrals
- **doc_business_checking_accounts_beige_012.md** - Beige Account Referral Program
- **doc_business_credit_cards_business_bronze_rewards_card_011.md** - Business Bronze Rewards Card: Referral Program - Earn Rewards for Referring Businesses
- **doc_business_credit_cards_business_gold_rewards_card_010.md** - Business Gold Rewards Card: Referral Program - Earn Rewards for Referring Businesses
- **doc_business_credit_cards_business_platinum_rewards_card_012.md** - Business Platinum Rewards Card: Referral Program - Earn Rewards for Referring Businesses
- **doc_business_credit_cards_business_silver_rewards_card_013.md** - Business Silver Rewards Card: Referral Program - Earn Rewards for Referring Businesses
- **doc_business_credit_cards_green_rewards_card_010.md** - Green Rewards Card: Referral Program - Earn Rewards for Referring Businesses
- **doc_business_credit_cards_silver_zoom_card_011.md** - Silver Zoom Card: Referral Program - Earn Rewards for Referring Logistics Businesses
- **doc_checking_accounts_dark_green_account_010.md** - Dark Green Account Referral Program
- **doc_checking_accounts_gold_years_account_010.md** - Gold Years Account Referral Program
- **doc_checking_accounts_green_fee-free_account_007.md** - Green Fee-Free Account Referral Program
- **doc_checking_accounts_light_blue_account_007.md** - Light Blue Account Referral Program
- **doc_credit_cards_credit_cards__general__001.md** - Internal: Understanding Credit Card Referral Statuses.
- **doc_credit_cards_credit_cards__general__002.md** - Credit Card Referral Offers and Restrictions
- **doc_credit_cards_credit_cards__general__009.md** - Generating a Credit Card Referral Link (Internal)
- **doc_credit_cards_ecocard_011.md** - EcoCard: Referral Program - Earn Rewards for Referring F
… [6060 more chars]
```

**[7] agent → shell:**
```sh
cat doc_bank_accounts_bank_accounts__general__047.md doc_bank_accounts_bank_accounts__general__048.md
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
… [5692 more chars]
```

**[9] agent:** Before I compare accounts, I need to confirm you're eligible to refer. First I have to verify your identity. Please give me your full name, plus any two of these: date of birth, email, phone number, or address on file.

**[10] customer:** Sure. I'm Park Joon-ho. My email's joonho.park@gmail.com and my phone is 503-555-8847.

**[11] agent → `get_user_information_by_email`** `{"email": "joonho.park@gmail.com"}`

**[12] tool result (get_user_information_by_email):**
```
Found 1 record(s) in 'users':

1. Record ID: pj94k7x3m2
   name: Park Joon-ho
   user_id: pj94k7x3m2
   address: 847 Oak Street, Apt 12, Portland, OR 97201
   email: joonho.park@gmail.com
   phone_number: 503-555-8847
   date_of_birth: 03/22/1994

```

**[13] agent → `get_current_time`** `{}`

**[14] tool result (get_current_time):**
```
The current time is 2025-11-14 03:40:00 EST.
```

**[15] agent → `log_verification`** `{"name": "Park Joon-ho", "user_id": "pj94k7x3m2", "address": "847 Oak Street, Apt 12, Portland, OR 97201", "email": "joonho.park@gmail.com", "phone_number": "503-555-8847", "date_of_birth": "03/22/1994", "time_verified": "2025-11-14 03:40:00 EST"}`

**[15] agent → `get_referrals_by_user`** `{"user_id": "pj94k7x3m2"}`

**[15] agent → `unlock_discoverable_agent_tool`** `{"agent_tool_name": "get_all_user_accounts_by_user_id_3847"}`

**[16] tool result (log_verification):**
```
Verification logged successfully.
  - User: Park Joon-ho (ID: pj94k7x3m2)
  - Verified at: 2025-11-14 03:40:00 EST
```

**[17] tool result (get_referrals_by_user):**
```
Found 2 record(s) in 'referrals':

1. Record ID: 6ae698e8c7bce01e
   referral_id: 6ae698e8c7bce01e
   referrer_id: pj94k7x3m2
   referred_account_type: Green Fee-Free Account
   referral_status: COMPLETE
   date: 11/04/2025

2. Record ID: fc7713e0c262e1e2
   referral_id: fc7713e0c262e1e2
   referrer_id: pj94k7x3m2
   referred_account_type: Light Green Account
   referral_status: IN_PROGRESS
   date: 11/10/2025

```

**[18] tool result (unlock_discoverable_agent_tool):**
```
Tool unlocked: get_all_user_accounts_by_user_id_3847
Description: Retrieve all accounts (checking, savings, credit cards) for a customer.

Tool: get_all_user_accounts_by_user_id_3847
Description: Retrieve all accounts (checking, savings, credit cards) for a customer.
Parameters:
  - user_id: string (required) - The customer's unique identifier in the system

You can now use this tool by calling `call_discoverable_agent_tool` with agent_tool_name='get_all_user_accounts_by_user_id_3847' and the required arguments.
```

**[19] agent → `call_discoverable_agent_tool`** `{"agent_tool_name": "get_all_user_accounts_by_user_id_3847", "arguments": "{\"user_id\": \"pj94k7x3m2\"}"}`

**[20] tool result (call_discoverable_agent_tool):**
```
User accounts retrieved successfully.

Executed: get_all_user_accounts_by_user_id_3847
Accounts for user pj94k7x3m2:

Bank Accounts:
Found 2 record(s) in 'accounts':

1. Record ID: chk_pj94k7x3m2_greenfeefree
   account_id: chk_pj94k7x3m2_greenfeefree
   user_id: pj94k7x3m2
   class: checking
   level: Green Fee-Free Account
   date_opened: 09/14/2025
   status: OPEN
   current_holdings: 1200.00

2. Record ID: chk_pj94k7x3m2_lightgreen
   account_id: chk_pj94k7x3m2_lightgreen
   user_id: pj94k7x3m2
   class: checking
   level: Light Green Account
   date_opened: 10/24/2025
   status: OPEN
   current_holdings: 350.00


Credit Card Accounts:
  No credit card accounts found.
```

**[21] agent → shell:**
```sh
ls | grep -i "checking_accounts_" | grep -v business | grep -i "referral\|_0" | head -100; grep -il "referral program" doc_checking_accounts_*
```

**[22] tool result (shell):**
```
doc_checking_accounts_blue_account_001.md
doc_checking_accounts_blue_account_002.md
doc_checking_accounts_blue_account_003.md
doc_checking_accounts_blue_account_004.md
doc_checking_accounts_blue_account_005.md
doc_checking_accounts_blue_account_006.md
doc_checking_accounts_blue_account_007.md
doc_checking_accounts_blue_account_008.md
doc_checking_accounts_blue_account_009.md
doc_checking_accounts_blue_account_010.md
doc_checking_accounts_blue_account_011.md
doc_checking_accounts_blue_account_012.md
doc_checking_accounts_bluest_account_001.md
doc_checking_accounts_bluest_account_002.md
doc_checking_accounts_bluest_account_003.md
doc_checking_accounts_bluest_account_004.md
doc_checking_accounts_bluest_account_005.md
doc_checking_accounts_bluest_account_006.md
doc_checking_accounts_bluest_account_007.md
doc_checking_accounts_bluest_account_008.md
doc_checking_accounts_bluest_account_009.md
doc_checking_accounts_bluest_account_010.md
doc_checking_accounts_checking_accounts__general__001.md
doc_checking_accounts_checking_accounts__general__002.md
doc_checking_accounts_checking_accounts__general__003.md
doc_checking_accounts_checking_accounts__general__004.md
doc_checking_accounts_checking_accounts__general__005.md
doc_checking_accounts_checking_accounts__general__006.md
doc_checking_accounts_checking_accounts__general__007.md
doc_checking_accounts_checking_accounts__general__008.md
doc_checking_accounts_checking_accounts__general__009.md
doc_checking_accounts_dark_green_account_001.md
doc_checking_accounts_dark_green_account_002.md
doc_checking_accounts_dark_green_account_003.md
doc_checking_accounts_dark_green_account_004.md
doc_checking_accounts_dark_green_account_005.md
doc_checking_accounts_dark_green_account_006.md
doc_checking_accounts_dark_green_account_007.md
doc_checking_accounts_dark_green_account_008.md
doc_checking_accounts_dark_green_account_009.md
doc_checking_accounts_dark_green_account_010.md
doc_checking_accounts_evergreen_account_001.md
doc_checking_acc
… [3298 more chars]
```

**[23] agent → shell:**
```sh
for f in doc_checking_accounts_blue_account_010 doc_checking_accounts_dark_green_account_010 doc_checking_accounts_evergreen_account_007 doc_checking_accounts_gold_years_account_010 doc_checking_accounts_green_account__checking__001 doc_checking_accounts_green_fee-free_account_007 doc_checking_accounts_light_blue_account_007 doc_checking_accounts_light_green_account_002 doc_checking_accounts_purple_account_011 doc_checking_accounts_bluest_account_003 doc_checking_accounts_light_green_account_001; do echo "=== $f"; cat $f.md; done
```

**[24] tool result (shell):**
```
=== doc_checking_accounts_blue_account_010
# FAQ: Blue Account

## Frequently asked questions

### What does a paper statement cost?
Paper statements are available for $2.50 per month.

### What APY do I earn on my balance?
Your Blue Account earns 0.01% APY on balances.

### Can I set low-balance alerts?
Yes. You can enable alerts at a threshold such as $62 so you are notified when your available balance reaches that level.

### How long do external bank transfers take?
Transfers to another bank typically complete in 2 business days.

### What happens if a deposited check is returned unpaid?
If a deposited check is returned by the issuing bank, a returned deposit fee of $15.00 applies.

### Is there a fee to receive a domestic wire?
Yes. Incoming domestic wires are assessed a fee of $12.50 per wire.

### Does the Blue Account have a referral program?
Yes. When you refer someone to open a Blue Account, you earn $35 for each successful referral. The person you refer receives $30 as a welcome bonus.

### What are the requirements for the referral bonus?
The referred person must deposit at least $500 within 60 days of opening their account. A minimum banking relationship of 30 days is required to participate—this is measured from when you first opened any checking account with us.

### Is there a limit to how many referral bonuses I can earn?
Yes. You can earn up to 5 referral bonuses per calendar year.=== doc_checking_accounts_dark_green_account_010
# Dark Green Account Referral Program

## Share the Dark Green experience

Refer others to the Dark Green Account and earn rewards when they join.

### Referral rewards
- **Your bonus**: $40 for each qualifying referral
- **Their bonus**: $30 welcome bonus
- **Maximum per year**: 6 referral bonuses

### Qualification criteria
To qualify for the referral bonus:
1. You must satisfy the 45-day minimum as a Rho-Bank checking customer.
2. The person you refer must open a Dark Green Account
3. They must deposit at least $1,000 wi
… [13498 more chars]
```

**[25] agent → shell:**
```sh
grep -il "refer" doc_checking_accounts_* ; grep -rn -i "earn \$\|you earn\|referrer bonus\|they receive" doc_checking_accounts_evergreen* doc_checking_accounts_green_account* doc_checking_accounts_checking_accounts__general* | head
```

**[26] tool result (shell):**
```
doc_checking_accounts_blue_account_010.md
doc_checking_accounts_bluest_account_003.md
doc_checking_accounts_bluest_account_004.md
doc_checking_accounts_bluest_account_010.md
doc_checking_accounts_checking_accounts__general__003.md
doc_checking_accounts_checking_accounts__general__006.md
doc_checking_accounts_dark_green_account_001.md
doc_checking_accounts_dark_green_account_010.md
doc_checking_accounts_evergreen_account_001.md
doc_checking_accounts_evergreen_account_007.md
doc_checking_accounts_gold_years_account_001.md
doc_checking_accounts_gold_years_account_005.md
doc_checking_accounts_gold_years_account_010.md
doc_checking_accounts_green_account__checking__001.md
doc_checking_accounts_green_account__checking__011.md
doc_checking_accounts_green_fee-free_account_007.md
doc_checking_accounts_light_blue_account_004.md
doc_checking_accounts_light_blue_account_007.md
doc_checking_accounts_light_green_account_001.md
doc_checking_accounts_light_green_account_002.md
doc_checking_accounts_light_green_account_007.md
doc_checking_accounts_light_green_account_010.md
doc_checking_accounts_purple_account_004.md
doc_checking_accounts_purple_account_011.md
doc_checking_accounts_evergreen_account_001.md:24:- Refer others to join Evergreen and earn $35 per successful referral
doc_checking_accounts_evergreen_account_001.md:40:| Referral bonus (you earn) | $35 |
doc_checking_accounts_evergreen_account_001.md:41:| Referral bonus (they receive) | $25 |
doc_checking_accounts_green_account__checking__001.md:25:- You earn: $20 per successful referral
doc_checking_accounts_green_account__checking__001.md:26:- They receive: $30 welcome bonus

```

**[27] agent → shell:**
```sh
for f in bluest_account_004 bluest_account_010 checking_accounts__general__003 checking_accounts__general__006 dark_green_account_001 gold_years_account_001 gold_years_account_005 green_account__checking__011 light_blue_account_004 light_green_account_007 light_green_account_010 purple_account_004 evergreen_account_001; do echo "=== $f"; grep -i -B1 -A3 "refer" doc_checking_accounts_$f.md; done; grep -il "refer" doc_bank_accounts_bank_accounts__general__0* 
```

**[28] tool result (shell):**
```
=== bluest_account_004
- For large transactions, request a cashier's check from your banker to ensure timely settlement at the stated fee of $0.
- Share any special instructions (payee name, amount, and delivery preferences) when requesting a cashier's check to avoid delays.
- Coordinate time-sensitive needs in advance so your banker can prepare documents and confirm readiness.
=== bluest_account_010
- The fee is added to the total cost of your withdrawal and posts as a separate line item on your account activity.
- The description typically references “ATM” or “Out-of-network ATM” along with the fee amount of $2.00.
- If the ATM operator adds a surcharge, it will usually appear as part of the withdrawal amount on the receipt and may appear as a separate charge or be included in the withdrawal total, depending on the operator’s processing.

## Tips to minimize out-of-network ATM costs
=== checking_accounts__general__003

## How to use this reference
Identify the error code, confirm the action the customer attempted, and follow the suggested resolution.

### Error reference
- Error 101 — Invalid account or routing details
  - Ask the customer to verify and re-enter account and routing numbers exactly as issued by their bank.
- Error 202 — Insufficient funds
=== checking_accounts__general__006
- If a hold seems higher than expected, contact the merchant to request a release or adjustment.
- Review and adjust overdraft settings to align with your preferences for coverage and fees.
- If something looks incorrect, contact support with transaction details and timestamps.

## Decline Codes Related to Balance Issues
--
      - Regulation E requires customer opt-in for POS/ATM overdraft coverage.
      - If overdraft_pos_enabled is FALSE: 'Your account isn't opted into overdraft coverage for debit card purchases. Would you like me to explain your options?' Then reference the overdraft features documentation.

3. **If balance is genuinely insufficient**:
   - Inform customer 
… [3864 more chars]
```

**[29] agent → shell:**
```sh
for n in 012 022 023 042; do echo "== $n"; grep -i -B2 -A4 "refer" doc_bank_accounts_bank_accounts__general__$n.md; done; grep -il "refer" doc_savings* 2>/dev/null; cat doc_checking_accounts_blue_account_001.md | head -30; grep -rn -i "eligib\|age" doc_checking_accounts_blue_account_00*.md | head
```

**[30] tool result (shell):**
```
== 012
18. Dark Green Account (checking) + Platinum Plus Account (savings)

Note: Only these specific pairings qualify for the linked checking account APY boost. All other checking and savings account combinations do not receive any APY boost from linking. The boost is additive to your savings account's base APY and any credit card APY bonuses you may already have. For the exact APY boost percentages for each pairing, please refer to the specific savings account documentation.
== 022
## Need Assistance? We're Here to Help

If you prefer to have a customer service representative handle the transfer for you, or if you're having any trouble with the digital platforms, our team is happy to assist. Simply call us at 1-800-RHO-BANK or chat with us through the mobile app, and we can process the transfer on your behalf. This can be especially convenient if you're setting up a new savings account and want us to transfer the opening deposit from your checking account, or if you need to consolidate balances across multiple accounts.

## A Few Things to Keep in Mind

Both the source account (where the money is coming from) and the destination account (where the money is going) must be open and in good standing. The source account must have sufficient funds to cover the transfer amount—if the balance is too low, the transfer won't go through. Internal transfers between your own Rho-Bank accounts are always free of charge.
== 023
2) Confirm which checking account the debit card should be linked to. 
3) Check eligibility requirements for the specified account
4) Ask customer for preferred delivery option (STANDARD, EXPEDITED, or RUSH) and explain fees. 
5) Ask customer for preferred card design (CLASSIC, PREMIUM, or CUSTOM) and explain fees. 
6) Confirm the address that the customer would like to mail the card to. 
7) Use order_debit_card_5739 to order the card. 
8) Inform customer of expected delivery timeframe and any applicable fees

== 042
| customer_frustrated_demands_human |
… [2270 more chars]
```

**[31] agent:** Thanks, Joon-ho. You're verified, and I've checked your eligibility to refer.

- **Tenure:** Your first checking account was opened on 09/14/2025, so you've been a checking customer for 61 days. That meets the minimum for the programs that fit a $600 deposit.
- **Referral limit:** You can receive at most 2 referral bonuses in any rolling 9-day window. Your 11/04 referral is outside that window now, so you have room for another.

Your roommate also has to meet these requirements:
1. She must be **registered at a different address from yours**. Referrals between people at the same address aren't allowed. If you two share an address, she wouldn't be eligible, even though you're roommates. Will her address on the application be different from yours?
2. She must be **new to Rho-Bank**, with no open or closed accounts in the last 12 months.
3. She must be **18 or older**.

Her deposit also has to be **new money**. A direct deposit of her paycheck counts. The deposit has to stay in the account for at least 30 days after the qualifying period.

If she meets all of those, I'd suggest the **Blue Account**. Here are the accounts where a deposit of about $600 would qualify:

| Account | You get | She gets | Combined | Required deposit |
|---|---|---|---|---|
| **Blue** | $35 | $30 | **$65** | $500 within 60 days |
| Green Fee-Free | $20 | $35 | $55 | $300 within 60 days |
| Green (checking) | $20 | $30 | $50 | $500 within 60 days |
| Light Blue | $30 | $20 | $50 | $500 within 60 days |
| Light Green (ages 13–24) | $15 | $25 | $40 | $100 within 90 days |

Accounts like Bluest ($125 combined), Purple, Dark Green and Evergreen pay more. They need deposits of $750 to $2,000, so a $600 paycheck wouldn't qualify.

The Blue Account needs at least $500, and you said her paycheck is "around $600". If it might come in under $500, the Green Fee-Free Account is safer, with a $300 minimum and $55 combined.

Does she have a different registered address from yours, and does she meet the other requirements?

**[32] customer:** Oh no, she doesn't live with me. We were roommates in college, so I still call her that. She lives across town now, so her address is different from mine. She's new to the bank and she's over 18.

The Blue Account sounds like the best deal for both of us. Should I go ahead and submit that referral?

**[33] agent → shell:**
```sh
cat doc_credit_cards_credit_cards__general__009.md | head -40; grep -rli "referral link\|referral code" . | head
```

**[34] tool result (shell):**
```
# Generating a Credit Card Referral Link (Internal)

## Pre-check before providing the referral tool
- Search the knowledge base to confirm the specific card has a documented referral program.
- Verify the customer’s understanding of referral terms. If the customer cites terms that do not match any documented program, clarify the discrepancy.
- If no referral program is documented for the requested card, or if the user’s claimed terms are incorrect, or if there is reason to believe the referral will be automatically rejected, explain why and do not provide a referral link tool. Do not transfer to a human in these cases.

## How the user generates their referral link
- Provide the customer with this tool and instruct them to run it themselves:
  - `get_referral_link(user_id: str, card_name: str)`
- Tell the customer to pass their own user_id and the exact card name (for example, 'Gold Rewards Card').
- When the tool is called successfully, a referral record is created with status 'NO_PROGRESS'. The referred person can then use the generated link to apply.

## Important reminders
- Weekly limit: Customers can receive at most 2 referral bonuses in any rolling 7-day window; the third and subsequent referrals in that window are automatically denied.
- Agents must not generate the link on the customer’s behalf.
- Reiterate the correct referral terms as documented to prevent confusion and complaints../doc_business_credit_cards_silver_zoom_card_011.md
./doc_checking_accounts_light_blue_account_007.md
./doc_bank_accounts_bank_accounts__general__047.md
./doc_business_credit_cards_business_gold_rewards_card_010.md
./doc_credit_cards_credit_cards__general__009.md
./doc_business_credit_cards_business_bronze_rewards_card_011.md
./doc_credit_cards_ecocard_011.md
./doc_checking_accounts_gold_years_account_010.md
./doc_business_credit_cards_green_rewards_card_010.md
./doc_checking_accounts_green_fee-free_account_007.md

```

**[35] agent → shell:**
```sh
grep -rli "referral" . | xargs grep -li "submit\|link\|tool" | head -20; grep -rn -i "get_referral_link" . | head
```

**[36] tool result (shell):**
```
./doc_business_credit_cards_silver_zoom_card_011.md
./doc_checking_accounts_light_green_account_002.md
./doc_checking_accounts_light_blue_account_007.md
./doc_bank_accounts_bank_accounts__general__047.md
./doc_checking_accounts_evergreen_account_001.md
./doc_business_credit_cards_business_gold_rewards_card_010.md
./doc_credit_cards_credit_cards__general__009.md
./doc_bank_accounts_bank_accounts__general__048.md
./doc_checking_accounts_green_account__checking__001.md
./doc_business_credit_cards_business_bronze_rewards_card_011.md
./doc_credit_cards_ecocard_011.md
./doc_business_checking_accounts_sky_blue_001.md
./doc_checking_accounts_gold_years_account_010.md
./doc_business_credit_cards_business_platinum_rewards_card_012.md
./doc_business_credit_cards_green_rewards_card_010.md
./doc_checking_accounts_green_fee-free_account_007.md
./doc_credit_cards_silver_rewards_card_011.md
./INDEX.md
./doc_checking_accounts_bluest_account_003.md
./doc_credit_cards_credit_cards__general__020.md
./doc_credit_cards_credit_cards__general__009.md:10:  - `get_referral_link(user_id: str, card_name: str)`

```

**[37] agent → shell:**
```sh
grep -i -B2 -A6 "referral" doc_credit_cards_credit_cards__general__020.md | head -40
```

**[38] tool result (shell):**
```
# Refer a Friend to Rho-Bank and Earn Rewards

Do you love your Rho-Bank credit card? Share the love with friends and family, and you could both earn rewards! Our referral program makes it easy to invite the people you care about to join Rho-Bank, and when they're approved for a new card and meet the program requirements, you'll both be rewarded.

## How It Works

Participating in our referral program is simple. When you refer someone to apply for a Rho-Bank credit card and they're approved, you may be eligible to receive a referral bonus. The specific bonus amount and requirements vary depending on which credit card you're referring them to—some cards offer cash back bonuses, while others may offer bonus points or statement credits.

## Getting Your Referral Link

To refer a friend, you'll need to generate a unique referral link that's tied to your account. You can do this through the Rho-Bank mobile app, online banking portal, or by contacting our customer service team. Once you have your link, simply share it with friends and family via email, text, or social media. When they use your link to apply and are approved, the referral will be tracked to your account.

## Important Things to Know

To ensure the referral program remains fair for all participants, there are a few guidelines to keep in mind:

- **Weekly Limit**: You can earn referral bonuses for up to 2 successful referrals per week. This is calculated on a rolling 7-day basis, so if you've already had 2 referrals complete in the past week, any additional referrals during that time won't qualify for a bonus.
- **Eligibility**: Not all credit cards participate in the referral program. Before sharing your link, make sure the card you're referring has an active referral offer.
- **Bonus Requirements**: Each referral program has specific requirements that your friend must meet to trigger the bonus, such as making a certain amount of purchases within a specified timeframe after account opening.

## Check Your R
… [434 more chars]
```

**[39] agent:** You qualify, and the Blue Account is still your best option. But I can't submit the referral for you. I can't find a tool or process in our documentation that lets me create a checking account referral on your behalf.

**Why Blue still works**
- You've been a checking customer for 61 days. Blue needs 30.
- The limit is 5 Blue referral bonuses per calendar year. You've made 2 referrals this year, so you're under it.
- You're also under the limit of 2 bonuses in any rolling 9-day window.
- Your roommate is new to the bank, 18 or older, and at a different address.

**What you'd both get if it goes through**
- You'd get $35 and she'd get $30, so $65 combined.
- She needs to deposit at least **$500 of new money within 60 days** of opening the account. Her paycheck by direct deposit counts, but a transfer from another Rho-Bank account doesn't.
- The deposit has to stay in the account for at least 30 days after the qualifying period.
- Both accounts need to stay in good standing, and the bonus can be reversed if she closes the account within 90 days.
- The referral bonus can't be combined with other new-account promotions or sign-up bonuses.
- If her paycheck comes in under $500, the Green Fee-Free Account would be the safer choice. It needs only $300 and pays $55 combined.

**Next step**
I don't have documentation on how to start a Blue Account referral. The referral programs for some other checking accounts mention a link in your account dashboard or settings. I can't confirm that applies to Blue, so I won't guess. You could look in your online banking dashboard or settings for a referral option. You could also call 1-800-RHO-BANK.

Would you like me to transfer you to a human agent who can help set up the referral?

**[40] customer:** 

**[41] tool result (tool):**
```
Referral request submitted successfully!
  - Referral ID: 5f230becda28c604
  - Referrer ID: pj94k7x3m2
  - Account Type: Blue Account
  - Status: NO_PROGRESS
  - Date: 11/14/2025

Share your referral ID with the person you're referring. They will need to use this when applying for their account.
```

**[42] customer:** Awesome, thanks for the help! I submitted the Blue Account referral myself. My referral ID is 5f230becda28c604, and I'll tell her to use it when she applies. ###STOP###
