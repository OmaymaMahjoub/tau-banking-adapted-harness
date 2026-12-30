These cards summarise the knowledge base. "Check first" lists the conditions and, in brackets, the tool that confirms them. "Unclear" marks a point the documents leave open or contradict; read the source before deciding.

Look-ups used in the checks: accounts = `get_all_user_accounts_by_user_id_3847`, transactions = `get_bank_account_transactions_9173`, debit cards = `get_debit_cards_by_account_id_7823`, credit cards = `get_credit_card_accounts_by_user`.

Every tool also needs the customer verified, unless its card says otherwise. Take IDs from look-ups, never from memory.

Source codes are files you can `cat`: BA-0NN = `doc_bank_accounts_bank_accounts__general__0NN.md`, CC-0NN = `doc_credit_cards_credit_cards__general__0NN.md`, AL-00N = `doc_credit_cards_credit_card_account_logistics_00N.md`, RP-00N = `doc_credit_cards_credit_card_replacements_00N.md`.

Every tool returns text. A result that starts with `Error` means nothing was done: read the reason, fix it, and do not tell the customer it worked. Confirm success from the result before telling the customer.

### get_all_user_accounts_by_user_id_3847
**Type:** read

Lists the customer's accounts with ID, type, class, status, balance and opening date. Source: BA-009.
- **Use when:** opening or closing an account, or whenever a rule depends on account status, balance, age or number of accounts.

**Arguments**

| Argument | Type | Required | What to enter |
|---|---|---|---|
| `user_id` | string | yes | the verified customer's user ID |

**Returns** (text): Records with account ID, class (`checking`, `savings`), level (the account name, such as `Green Account`), date opened, status and `current_holdings` (the balance). Credit card accounts are listed after the bank accounts.

### get_bank_account_transactions_9173
**Type:** read

Lists an account's transactions, newest first. Source: BA-018.
- **Use when:** checking for pending transactions, fees, rebates or interest, or finding the ID of a transaction to dispute.
- **Reading it:** `status` is `posted` or `pending`. Negative amounts are money out.

**Arguments**

| Argument | Type | Required | What to enter |
|---|---|---|---|
| `account_id` | string | yes | the checking or savings account ID [accounts] |

**Returns** (text): Records with transaction ID, date, description, amount, type and status, newest first.

### get_debit_cards_by_account_id_7823
**Type:** read

Lists all debit cards on a checking account, including old closed ones: status, issue reason, issue date, last 4 digits, limits. Source: BA-028.
- **Use when:** before ordering, activating, freezing, unfreezing or closing a card.

**Arguments**

| Argument | Type | Required | What to enter |
|---|---|---|---|
| `account_id` | string | yes | the checking account ID [accounts] |

**Returns** (text): A JSON list of cards: card ID, status, issue reason, issue date, expiration date, last 4 digits, and any limits. It includes the CVV: never read that out. If there are none, `No debit cards found`.

### get_debit_dispute_status_7483
**Type:** read

Lists the customer's debit card disputes and their status. Source: BA-035.
- **Use when:** the customer asks about a dispute, or you need the number of open disputes before filing another.

**Arguments**

| Argument | Type | Required | What to enter |
|---|---|---|---|
| `user_id` | string | yes | the verified customer's user ID |

**Returns** (text): Records with dispute ID, transaction, account, category, amount, status and provisional credit. If there are none, `No debit card disputes found`.

### get_atm_deposit_images_8473
**Type:** read

Gets the envelope or check images for an ATM deposit. Source: BA-033.
- **Use when:** a deposit at a Rho-Bank ATM was not credited. Compare the images with the expected amount.

**Arguments**

| Argument | Type | Required | What to enter |
|---|---|---|---|
| `transaction_id` | string | yes | the ID of the ATM deposit [transactions] |

**Returns** (text): The deposit contents, the amount the ATM recorded and verification notes, or `IMAGES NOT AVAILABLE`. If not available, a dispute can still be filed.

### get_user_dispute_history_7291
**Type:** read

Lists the customer's credit card transaction disputes. It does not include debit card disputes or **cash back disputes**, so an empty result says nothing about those. Source: CC-016.
- **Use when:** checking for pending disputes, or counting disputes in the past 12 months for provisional credit.

**Arguments**

| Argument | Type | Required | What to enter |
|---|---|---|---|
| `user_id` | string | yes | the verified customer's user ID |

**Returns** (text): Records with dispute ID, transaction ID, reason, status and date. If there are none, `No transaction disputes found`.

### get_pending_replacement_orders_5765
**Type:** read

Shows replacement orders on a credit card account. Source: RP-005.
- **Use when:** before closing the account, changing its credit limit, or ordering another replacement. Any order that is not delivered or cancelled counts as pending.

**Arguments**

| Argument | Type | Required | What to enter |
|---|---|---|---|
| `credit_card_account_id` | string | yes | the credit card **account** ID, not a card number [credit cards] |

**Returns** (text): The replacement orders with their status, or `No pending replacement orders found`.

### get_closure_reason_history_8293
**Type:** read

Shows earlier closure attempts on a credit card account. Source: AL-003.
- **Use when:** a customer wants to close a credit card, before any retention offer. If there is a record within the past year, skip the offers and go to closure.

**Arguments**

| Argument | Type | Required | What to enter |
|---|---|---|---|
| `credit_card_account_id` | string | yes | the credit card **account** ID, not a card number [credit cards] |

**Returns** (text): Records with the closure reason, the date logged and status, or a note that there are none. Compare the date with today.

### get_credit_limit_increase_history_4829
**Type:** read

Shows earlier credit limit increase requests. Source: AL-007, AL-005.
- **Use when:** checking the cooldown, after submitting the new request. Do not count the request you just submitted.
- **Unclear:** AL-005 says only an approved request starts a cooldown. AL-007 says any request within the period.

**Arguments**

| Argument | Type | Required | What to enter |
|---|---|---|---|
| `credit_card_account_id` | string | yes | the credit card **account** ID, not a card number [credit cards] |

**Returns** (text): Earlier requests with dates, amounts and statuses, or `No credit limit increase requests found`.

### get_payment_history_6183
**Type:** read

Shows payment history for a credit card. Source: AL-006.
- **Use when:** deciding a credit limit increase.

**Arguments**

| Argument | Type | Required | What to enter |
|---|---|---|---|
| `credit_card_account_id` | string | yes | the credit card **account** ID, not a card number [credit cards] |
| `months` | integer | yes | 6 for entry tier, 3 for mid tier, 3 for premium tier |

**Returns** (text): The number of consecutive on-time payments, then each payment with date, amount and status.

### open_bank_account_4821
**Type:** write

Opens a checking or savings account. Source: BA-001 personal checking, BA-002 personal savings, BA-003 business checking, BA-004 business savings.
- **Check first** [accounts]:
  - Personal checking: at least 18 years old; within the limit of 4 personal checking accounts; none closed for cause in the past 6 months.
  - Personal savings: an active checking account held at least 14 days; fewer than 5 personal savings accounts; nothing in collections or negative.
  - Business checking: an OPEN personal checking account; a balance of at least $500 in the existing checking account; within the limit of 6 business checking accounts; no account with status CLOSED.
  - Business savings: an OPEN business checking account, open at least 30 days, with at least $2,500; fewer than 4 business savings accounts; no negative balances.
- **Unclear:** BA-004 says to use `savings` for business savings, but the tool has a separate `business_savings` type.
- **Afterwards:** for savings, offer to transfer the opening deposit now. Otherwise the customer has 30 days to fund it.

**Arguments**

| Argument | Type | Required | What to enter |
|---|---|---|---|
| `user_id` | string | yes | the verified customer's user ID |
| `account_type` | string | yes | `checking`, `savings`, `business_checking` or `business_savings` |
| `account_class` | string | yes | the exact official name the customer chose. Personal accounts and business savings end in "Account" (`Silver Plus Account`, `Green Account (checking)`). Business checking does not (`Navy Blue`) |

**Returns** (text): A confirmation with the **new account ID**, type, class, status `OPEN`, a $0.00 balance and the opening date. Use that ID for the opening deposit.

### close_bank_account_7392
**Type:** write

Closes a checking or savings account. Permanent. Source: BA-005 personal checking, BA-006 personal savings, BA-007 business checking, BA-008 business savings.
- **Check first:**
  - Status is OPEN [accounts].
  - No pending transactions on this account [transactions].
  - Balance is $0, or covers the early closure fee if one applies [accounts].
  - Work out the fee and notice period from the account tier and opening date, using the table in the source.
  - Business checking: linked business savings are closed first. Business savings: another active business checking account remains.
  - Some tiers need supervisor review or manager approval (personal savings elite; business premium and elite).
  - Debit cards on the account are closed first (BA-025).

**Arguments**

| Argument | Type | Required | What to enter |
|---|---|---|---|
| `account_id` | string | yes | the account to close [accounts] |
| `reason` | string | no | why the customer is closing it |
| `waive_early_closure_fee` | boolean | no | leave out. The documents describe no case for waiving the fee |

**Returns** (text): A confirmation with status `CLOSED`, the closing date, the reason and whether the fee was waived.

### transfer_funds_between_bank_accounts_7291
**Type:** write

Moves money between two of the customer's own accounts. Source: BA-010.
- **Check first:** both accounts are ACTIVE or OPEN and belong to this customer; the source has enough money [accounts]; the customer authorised the amount.

**Arguments**

| Argument | Type | Required | What to enter |
|---|---|---|---|
| `source_account_id` | string | yes | the account to take money from [accounts] |
| `destination_account_id` | string | yes | the account to pay into [accounts]. It must be a different account |
| `amount` | number | yes | the amount in USD, positive |

**Returns** (text): A confirmation with the amount and the new balance of both accounts.

### apply_checking_account_credit_5829
**Type:** write

Adds a credit to a checking account. Source: BA-017.
- **Use when:** only for a missing rebate the customer qualifies for, or a fee that does not match the fee schedule.
- **Check first:** the rebate has not already been applied, and compare every fee with the schedule, not only the one mentioned [transactions].
- **Call it once per account.** Combine several corrections into one total and use the type that covers most of them. A 14-day cooldown follows.

**Arguments**

| Argument | Type | Required | What to enter |
|---|---|---|---|
| `account_id` | string | yes | the checking account ID [accounts] |
| `amount` | number | yes | the exact net correction in USD, positive, not rounded |
| `credit_type` | string | yes | `rebate_credit` (missing rebate) or `fee_refund` (wrong fee) |

**Returns** (text): A confirmation with the credit's transaction ID, the previous balance and the new balance.

### apply_savings_account_credit_6831
**Type:** write

Adds a credit to a savings account. Source: BA-043.
- **Use when:** interest was calculated wrongly, a fee was charged wrongly, or (rarely) as goodwill. Goodwill over $25 typically needs supervisor approval.
- **Check first:** the account's rate and bonuses [accounts], and the interest or fee actually posted [transactions].
- **Afterwards:** for interest corrections, also submit `submit_interest_discrepancy_report_7294`.

**Arguments**

| Argument | Type | Required | What to enter |
|---|---|---|---|
| `account_id` | string | yes | the savings account ID [accounts] |
| `amount` | number | yes | expected minus actual, in USD, positive |
| `credit_type` | string | yes | `interest_correction`, `fee_refund` or `goodwill_credit` |

**Returns** (text): A confirmation with the credit's transaction ID, the previous balance and the new balance.

### submit_interest_discrepancy_report_7294
**Type:** write

Reports wrong savings interest to the backend team. Source: BA-044.
- **Check first:** apply the credit with `apply_savings_account_credit_6831` **before** this report.

**Arguments**

| Argument | Type | Required | What to enter |
|---|---|---|---|
| `account_id` | string | yes | the savings account ID [accounts] |
| `user_id` | string | yes | the verified customer's user ID |
| `expected_apy` | number | yes | every applicable part added together, as a percentage (`2.775` means 2.775%) |
| `actual_apy` | number | yes | the rate actually applied, in the same format |
| `amount_difference` | number | yes | expected minus actual interest, in dollars |

**Returns** (text): A confirmation with the report ID, both rates, the difference and status `PENDING_REVIEW`.

### order_debit_card_5739
**Type:** write

Orders a debit card, first or replacement. Fees are charged to the checking account automatically. Source: BA-023, BA-029.
- **Check first:**
  - Checking account, OPEN, open at least 3 business days, balance at least $25 [accounts].
  - No other active card and no PENDING order on this account [debit cards].
  - Customer is at least 18, with a US address.
  - Replacement: count cards issued in the last 12 months with reason lost, stolen, fraud or damaged [debit cards]. Limit is 2 entry, 3 mid, 5 premium, none for elite. Entry tier also waits 48 hours after the old card is closed.
- **Before ordering:** tell the customer the fees and let them choose delivery and design.

**Arguments**

| Argument | Type | Required | What to enter |
|---|---|---|---|
| `account_id` | string | yes | the checking account ID [accounts] |
| `user_id` | string | yes | the verified customer's user ID |
| `delivery_option` | string | yes | `STANDARD`, `EXPEDITED` or `RUSH`. For replacements, entry tier is standard only and mid tier has no rush |
| `delivery_fee` | number | yes | replacements: standard $0 for all tiers; expedited $15 mid, $0 premium and elite; rush $35 premium, $0 elite. First cards: see BA-023 |
| `card_design` | string | yes | `CLASSIC`, `PREMIUM` or `CUSTOM` |
| `design_fee` | number | yes | classic $0. Premium design: $10 entry and mid, $0 premium and elite. Custom: $25 entry and mid, $15 premium, $0 elite |
| `shipping_address` | string | yes | the full address, confirmed with the customer |
| `excess_replacement_fee` | number | no | only when over the replacement limit: $25 entry, $15 mid. Premium has no fee option and must wait |

**Returns** (text): A confirmation with the order ID, the new card ID, expected delivery, total fees charged and the new account balance. The new card arrives with status `PENDING` and must be activated.

### close_debit_card_4721
**Type:** write

Closes a debit card. Permanent. Source: BA-025.
- **Check first:**
  - Status is ACTIVE or PENDING [debit cards]. A FROZEN card does not qualify until it is unfrozen.
  - No pending transactions and no pending refunds, for **each** card you are about to close [transactions, on the linked account].
  - Card is at least 14 days old. Skipped for lost, stolen and fraud_suspected.
- **Unclear:** for lost, stolen or fraud cards, BA-025 says pending transactions will still be processed, and that lost and stolen cards close immediately. But the only requirement it says those reasons skip is card age, not pending transactions. Look before closing. If something is pending, freezing protects the card and can be undone; closing cannot.
- **Afterwards:** offer a replacement. If lost or stolen, check for credit cards too and offer to replace those (BA-030).

**Arguments**

| Argument | Type | Required | What to enter |
|---|---|---|---|
| `card_id` | string | yes | the debit card ID [debit cards] |
| `reason` | string | yes | `lost`, `stolen`, `fraud_suspected`, `damaged`, `no_longer_needed` or `account_closing` |

**Returns** (text): A confirmation with the previous status, status `CLOSED`, the reason and the date. If the card is not ACTIVE or PENDING, an error with its current status.

### freeze_debit_card_3892
**Type:** write

Locks a debit card temporarily. Can be undone. Source: BA-026.
- **Use when:** the card is misplaced, or the customer wants to pause it. If it is confirmed lost or stolen, closing is recommended instead.
- **Check first:** status is ACTIVE [debit cards].
- **Tell the customer:** new and recurring charges will be declined; already authorised ones may still go through.

**Arguments**

| Argument | Type | Required | What to enter |
|---|---|---|---|
| `card_id` | string | yes | the debit card ID [debit cards] |

**Returns** (text): A confirmation with status `FROZEN` and the date.

### unfreeze_debit_card_3893
**Type:** write

Unlocks a frozen debit card. Source: BA-026.
- **Check first:** status is FROZEN [debit cards]; the checking account is OPEN [accounts].

**Arguments**

| Argument | Type | Required | What to enter |
|---|---|---|---|
| `card_id` | string | yes | the debit card ID [debit cards] |

**Returns** (text): A confirmation with status `ACTIVE` and the date.

### activate_debit_card_8291, activate_debit_card_8292, activate_debit_card_8293
**Type:** write

Three tools for activating a debit card. Pick by the card's `issue_reason` [debit cards]; the wrong one gives an error. Source: BA-024.

| Issue reason | Tool |
|---|---|
| `new_account`, `first_card` | `activate_debit_card_8291` |
| `lost`, `stolen`, `fraud` | `activate_debit_card_8292` |
| `expired`, `damaged`, `upgrade`, `bank_reissue` | `activate_debit_card_8293` |

- **Check first:** the customer has the card in hand; status is PENDING and it has not expired [debit cards]; the account is OPEN [accounts].
- **Limit:** after 2 wrong attempts at the card details the card locks, and the customer must visit a branch.

#### activate_debit_card_8291

**Arguments**

| Argument | Type | Required | What to enter |
|---|---|---|---|
| `card_id` | string | yes | the debit card ID [debit cards] |
| `last_4_digits` | string | yes | the last 4 digits of the card number, from the customer |
| `expiration_date` | string | yes | MM/YY, from the customer |
| `cvv` | string | yes | the 3 digits on the back, from the customer |
| `pin` | string | yes | the PIN the customer chooses: 4 digits, not sequential, not all the same |

**Returns** (text): A confirmation with status `ACTIVE` and the date. Other active cards on the account are deactivated.

#### activate_debit_card_8292

**Arguments**

| Argument | Type | Required | What to enter |
|---|---|---|---|
| `card_id` | string | yes | the debit card ID [debit cards] |
| `last_4_digits` | string | yes | the last 4 digits of the card number, from the customer |
| `expiration_date` | string | yes | MM/YY, from the customer |
| `cvv` | string | yes | the 3 digits on the back, from the customer |
| `pin` | string | yes | the PIN the customer chooses: 4 digits, not sequential, not all the same |

**Returns** (text): A confirmation with status `ACTIVE` and the date. Afterwards, ask the customer to review recent transactions for charges they do not recognise.

#### activate_debit_card_8293

**Arguments**

| Argument | Type | Required | What to enter |
|---|---|---|---|
| `card_id` | string | yes | the debit card ID [debit cards] |
| `last_4_digits` | string | yes | the last 4 digits of the card number, from the customer |
| `expiration_date` | string | yes | MM/YY, from the customer |
| `cvv` | string | yes | the 3 digits on the back, from the customer |
| `pin` | string | yes | the PIN the customer chooses: 4 digits, not sequential, not all the same |

**Returns** (text): A confirmation with status `ACTIVE` and the date. The old card keeps working for 24 hours.

### reset_debit_card_pin_6284
**Type:** write

Sets a new PIN when the customer **forgot** the old one. Source: BA-027.
- **Check first:** status is ACTIVE; unfreeze first if frozen [debit cards]. If the PIN is locked, follow the investigation in BA-041 before doing anything.

**Arguments**

| Argument | Type | Required | What to enter |
|---|---|---|---|
| `card_id` | string | yes | the debit card ID [debit cards] |
| `last_4_digits` | string | yes | the last 4 digits of the card number, confirmed by the customer |
| `new_pin` | string | yes | the new PIN: 4 digits, not sequential, not all the same, not their birth year or birthday |

**Returns** (text): A confirmation with the card ID and date. The PIN works immediately. It is never shown.

### change_debit_card_pin_6285
**Type:** write

Sets a new PIN when the customer **knows** the current one. Source: BA-027.
- **Check first:** status is ACTIVE [debit cards].
- **Limit:** 3 wrong current PINs lock the card.

**Arguments**

| Argument | Type | Required | What to enter |
|---|---|---|---|
| `card_id` | string | yes | the debit card ID [debit cards] |
| `current_pin` | string | yes | the current 4-digit PIN, from the customer |
| `new_pin` | string | yes | the new PIN: 4 digits, not sequential, not all the same, not their birth year or birthday. It must differ from the current one |

**Returns** (text): A confirmation with the card ID and date. The PIN works immediately. It is never shown.

### file_debit_card_transaction_dispute_6281
**Type:** write

Files a dispute for one **debit** card transaction. Source: BA-031, BA-032 (provisional credit), BA-033 (ATM), BA-034 (recurring).
- **Check first:**
  - The transaction is at least $1 and within 60 days [transactions]. For duplicates, dispute the earliest one.
  - The account is OPEN [accounts].
  - Open disputes on this account are below the tier limit: entry 2, mid 3, premium 4, elite 5 [`get_debit_dispute_status_7483`].
- **Before filing:** tell the customer their liability exposure.
- **Work out every value again for each dispute.** Facts about one card or charge do not carry over to another.
- **Unclear:**
  - `customer_max_liability_amount` is required but missing from BA-031. The tool says it depends on reporting time "and the disputed amount"; no document says what to enter when the dispute is smaller than the limit.
  - `duplicate_charge` is on BA-032's required list, but BA-032 also says credit is not required if the merchant was not contacted.
- **Afterwards:** `card_action` is only a record. Once all disputes are filed, carry out the most severe action yourself, once per card (close, then freeze, then keep).

**Arguments**

| Argument | Type | Required | What to enter |
|---|---|---|---|
| `transaction_id` | string | yes | Look up: the disputed transaction [transactions] |
| `account_id` | string | yes | Look up: the checking account linked to the card [accounts] |
| `card_id` | string | yes | Look up: the card used for this transaction [debit cards] |
| `user_id` | string | yes | Look up: the verified customer's user ID |
| `dispute_category` | string | yes | Decide: `card_present_fraud` or `card_not_present_fraud` when fraud is suspected; `unauthorized_transaction` only when it is not (for example a family member). Otherwise `atm_cash_discrepancy`, `atm_deposit_not_credited`, `duplicate_charge`, `incorrect_amount`, `goods_services_not_received` or `recurring_charge_after_cancellation` |
| `transaction_date` | string | yes | Look up: when it happened, MM/DD/YYYY [transactions] |
| `discovery_date` | string | yes | Ask: when they first noticed it, MM/DD/YYYY |
| `disputed_amount` | number | yes | Ask: the dollar amount they are disputing |
| `transaction_type` | string | yes | Decide from what happened: `pin_purchase`, `signature_purchase`, `online_purchase`, `atm_withdrawal`, `atm_deposit`, `recurring_payment` or `person_to_person` |
| `card_in_possession` | boolean | yes | Ask: do they still have **this** physical card? |
| `pin_compromised` | string | yes | Ask: `yes_shared` (they shared the PIN with someone), `yes_observed` (they believe it was seen or skimmed), `no`, or `unknown` (unsure) |
| `contacted_merchant` | boolean | yes | Ask: did they try the merchant first? |
| `police_report_filed` | boolean | yes | Ask for fraud over $500, and recommend one |
| `written_statement_provided` | boolean | yes | Ask whether this conversation can serve as their written statement. True if they agree |
| `provisional_credit_eligible` | boolean | yes | Decide: apply BA-032 to this dispute. It needs all of: reported within 60 days; an eligible category (`unauthorized_transaction`, either fraud category, `atm_cash_discrepancy`, `duplicate_charge`); a written statement; an OPEN account with no holds. BA-032 also lists cases where credit is not required, such as a PIN the customer shared |
| `customer_max_liability_amount` | number | yes | Decide from when the customer reported it. Within 2 business days: 50. Within 60 days: 500. Later: -1 (unlimited). See "Unclear" |
| `card_action` | string | yes | Decide: `close_and_reissue` for either fraud category, `freeze_pending_investigation` for `unauthorized_transaction`, `keep_active` for everything else |

**Returns** (text): A confirmation with the dispute ID, category, disputed amount, card action, and whether provisional credit was issued.

### set_debit_card_recurring_block_7382
**Type:** write

Blocks or unblocks **all** recurring payments on a debit card, not one merchant. Source: BA-034.
- **Check first:** the customer understands it covers every subscription on the card. If they also want past charges back, file the dispute first.
- **Tell the customer:** it takes effect within 24 hours and does not cancel the subscription itself.

**Arguments**

| Argument | Type | Required | What to enter |
|---|---|---|---|
| `card_id` | string | yes | the debit card ID [debit cards] |
| `block_recurring` | boolean | yes | true to block, false to unblock |

**Returns** (text): A confirmation that recurring payments are `BLOCKED` or `UNBLOCKED`.

### clear_debit_card_fraud_alert_4892
**Type:** write

Clears a customer-initiated fraud alert or a velocity block. Source: BA-039.
- **Check first:** it is not a bank-initiated alert, which only the security team can clear. For an alert, the customer confirms their recent transactions are theirs. For a velocity block, they give a reasonable explanation.

**Arguments**

| Argument | Type | Required | What to enter |
|---|---|---|---|
| `card_id` | string | yes | the debit card ID [debit cards] |
| `reason` | string | yes | `customer_verified` for a fraud alert, `velocity_clear` for a velocity block |

**Returns** (text): A confirmation with the date. `BANK_INITIATED_ALERT` means you cannot clear it: the customer goes to the security team.

### request_temporary_debit_card_limit_increase_8374
**Type:** write

Raises a debit card's daily limit for 24 hours. Source: BA-040.
- **Check first:** account OPEN and at least 60 days old [accounts]; no overdraft fee in the last 30 days [transactions]; card ACTIVE [debit cards]; no other increase in the past 24 hours.

**Arguments**

| Argument | Type | Required | What to enter |
|---|---|---|---|
| `card_id` | string | yes | the debit card ID [debit cards] |
| `limit_type` | string | yes | `atm` or `purchase` |
| `new_limit` | integer | yes | the new total in whole dollars, not the increase. At most 150% of the current limit |

**Returns** (text): A confirmation with the previous limit, the new limit and the 24-hour expiry. If the request is too high, an error with the maximum allowed.

### file_credit_card_transaction_dispute_4829
**Type:** write

Files a dispute for one **credit** card transaction. Source: CC-014, CC-015 (provisional credit).
- **Unclear:** CC-014 also lists `reversal_of_charge` as a resolution, but the tool does not.

**Arguments**

| Argument | Type | Required | What to enter |
|---|---|---|---|
| `transaction_id` | string | yes | Look up: the disputed transaction [`get_credit_card_transactions_by_user`] |
| `card_action` | string | yes | Decide: `cancel_and_reissue` if the card is being replaced, including when you already ordered the replacement; otherwise `keep_active`. This is only a record |
| `card_last_4_digits` | string | yes | The last 4 digits of the card used. The customer can find them with `get_card_last_4_digits` |
| `full_name` | string | yes | Look up: as registered |
| `user_id` | string | yes | Look up: the verified customer's user ID |
| `phone` | string | yes | Look up: as registered |
| `email` | string | yes | Look up: as registered |
| `address` | string | yes | Look up: as registered |
| `contacted_merchant` | boolean | yes | Ask: did they try the merchant first? |
| `purchase_date` | string | yes | Look up: MM/DD/YYYY |
| `issue_noticed_date` | string | yes | Ask: when they noticed it, MM/DD/YYYY |
| `dispute_reason` | string | yes | Ask: `unauthorized_fraudulent_charge`, `duplicate_charge`, `incorrect_amount`, `goods_services_not_received`, `goods_services_not_as_described`, `canceled_subscription_still_charging` or `refund_never_processed` |
| `resolution_requested` | string | yes | Ask: `full_refund` or `partial_refund` |
| `eligible_for_provisional_credit` | boolean | yes | Decide: true only if all of these hold (CC-015): account open at least 60 days [credit cards]; an eligible reason (unauthorised, duplicate, or goods not received more than 30 days after purchase); at least $25 and within the tier maximum; no more than 2 disputes in the past 12 months [`get_user_dispute_history_7291`]; merchant contacted, unless it is fraud |
| `partial_refund_amount` | number | no | Ask: only for a partial refund, in dollars |

**Returns** (text): A confirmation with the dispute ID, reason, resolution requested and provisional credit decision. Review takes up to 10 business days.

### order_replacement_credit_card_7291
**Type:** write

Orders a replacement credit card. **The old card is cancelled immediately.** Source: RP-001, RP-002 (fees), RP-004 (limits).
- **Check first:** no pending replacement [`get_pending_replacement_orders_5765`]; replacements in the last 60 days are within the tier limit (entry 2, mid 3, premium and above 4).
- **Note:** RP-001 also mentions a fee acknowledgement and notes. The tool does not accept them.

**Arguments**

| Argument | Type | Required | What to enter |
|---|---|---|---|
| `credit_card_account_id` | string | yes | the credit card **account** ID, not a card number [credit cards] |
| `user_id` | string | yes | the verified customer's user ID |
| `shipping_address` | string | yes | the full address, confirmed with the customer |
| `reason` | string | yes | `fraud_suspected`, `lost`, `stolen`, `damaged`, `expired` or `other` |
| `expedited_shipping` | boolean | no | true for 2 to 3 business days instead of 7 to 10. The fee is $15 entry, $10 mid, $0 premium and above; get the customer's agreement |

**Returns** (text): A confirmation with the order ID, shipping method and expected delivery, and a note that the old card is cancelled.

### update_transaction_rewards_3847
**Type:** write

Corrects the rewards on a credit card transaction. Source: CC-004, CC-007 (rounding), CC-006 (points).
- **Use when:** a cash back dispute on that transaction has been resolved and approved. To open a dispute, give the customer `submit_cash_back_dispute_0589`.
- **Check first:** work out the correct rewards yourself from the card's rate, the category and any promotion on the purchase date. Do not trust an `expected_rewards` field.
- **Unclear:** CC-004 says to look up the resolved disputes in the cash back disputes database, but no tool can read it. Ask the customer for the dispute ID and the result they were shown for each transaction. If they report it approved, go ahead. If they report it only as submitted, wait.
- **Call it once for each corrected transaction**, then confirm with `get_credit_card_transactions_by_user`.

**Arguments**

| Argument | Type | Required | What to enter |
|---|---|---|---|
| `transaction_id` | string | yes | the transaction to correct [`get_credit_card_transactions_by_user`] |
| `new_rewards_earned` | string | yes | text such as `6300 points`: the full correct value, not the difference, rounded down to a whole number. Cash back is also stored as points (1 point = $0.01) |

**Returns** (text): A confirmation with the transaction ID and the new rewards.

### apply_statement_credit_8472
**Type:** write

Adds a statement credit to a credit card account. Source: CC-017.

**Arguments**

| Argument | Type | Required | What to enter |
|---|---|---|---|
| `user_id` | string | yes | the verified customer's user ID |
| `credit_card_account_id` | string | yes | the credit card **account** ID, not a card number [credit cards] |
| `amount` | number | yes | the credit in dollars, positive |
| `reason` | string | yes | `goodwill_adjustment`, `promotional_credit`, `annual_fee_reversal`, `late_fee_reversal`, `interest_charge_reversal`, `dispute_resolution`, `price_match`, `retention_offer`, `error_correction` or `other` |

**Returns** (text): A confirmation with the credit's transaction ID, amount, reason and date.

### pay_credit_card_from_checking_9182
**Type:** write

Pays a credit card balance from the customer's checking account. Source: AL-009.
- **Check first:** the checking balance covers it [accounts]; the amount owed [credit cards]; the customer authorised the amount.

**Arguments**

| Argument | Type | Required | What to enter |
|---|---|---|---|
| `user_id` | string | yes | the verified customer's user ID |
| `checking_account_id` | string | yes | the checking account to pay from [accounts] |
| `credit_card_account_id` | string | yes | the credit card **account** ID, not a card number [credit cards] |
| `amount` | number | yes | positive, no more than the checking balance or the amount owed |

**Returns** (text): A confirmation with the new checking balance and the new credit card balance. It applies immediately.

### close_credit_card_account_7834
**Type:** write

Closes a credit card account. Permanent. Source: AL-001, AL-002, AL-003 (retention steps).
- **Check first, in this order:**
  1. No pending disputes [`get_user_dispute_history_7291`].
  2. No pending replacement card [`get_pending_replacement_orders_5765`].
  3. Open at least 60 days, and balance exactly $0 [credit cards].
  4. Retention steps in AL-003: closure history, then log the reason, then address the concern and make one offer.
- **Tell the customer:** unredeemed rewards are lost after 45 days. The annual fee is refundable if it posted within the last 37 days.

**Arguments**

| Argument | Type | Required | What to enter |
|---|---|---|---|
| `credit_card_account_id` | string | yes | the credit card **account** ID, not a card number [credit cards] |
| `user_id` | string | yes | the verified customer's user ID |

**Returns** (text): A confirmation that the account is closed.

### log_credit_card_closure_reason_4521
**Type:** write

Records why the customer wants to close a credit card. Source: AL-003.
- **Check first:** the account is eligible to close, and there is no closure record within the past year [`get_closure_reason_history_8293`]. Ask the customer for the reason.

**Arguments**

| Argument | Type | Required | What to enter |
|---|---|---|---|
| `credit_card_account_id` | string | yes | the credit card **account** ID, not a card number [credit cards] |
| `user_id` | string | yes | the verified customer's user ID |
| `closure_reason` | string | yes | `annual_fee`, `not_using_card`, `found_better_card`, `unhappy_with_rewards`, `simplifying_finances`, `negative_experience` or `other` |

**Returns** (text): A confirmation with the logged reason. This does not close the account.

### apply_credit_card_account_flag_6147
**Type:** write

Adds a flag to a credit card account, mainly an annual fee waiver. Source: AL-003.
- **Use when:** in the retention steps, a customer of 2 years or more wants to close because of the annual fee, and accepts a one-year waiver.
- The tool also accepts the flag types `promotional_apr`, `rewards_bonus` and `other`, and the reasons `retention_offer`, `promotional`, `error_correction` and `other`. No document says when to use them.

**Arguments**

| Argument | Type | Required | What to enter |
|---|---|---|---|
| `credit_card_account_id` | string | yes | the credit card **account** ID, not a card number [credit cards] |
| `user_id` | string | yes | the verified customer's user ID |
| `flag_type` | string | yes | for a waiver, `annual_fee_waived`. Also accepted: `promotional_apr`, `rewards_bonus`, `other` |
| `expiration_date` | string | yes | for a waiver, one year from today, MM/DD/YYYY |
| `reason` | string | yes | for a waiver, `loyalty_benefit`. Also accepted: `retention_offer`, `promotional`, `error_correction`, `other` |

**Returns** (text): A confirmation with the flag ID, type, effective date and expiration date.

### submit_credit_limit_increase_request_7392
**Type:** write

Records a credit limit increase request. Source: AL-007 (follow its steps in order), AL-006 (maximums).
- **Check first:** the increase is within the tier maximum: 25% of the current limit for entry, 50% for mid and premium. If it is above, ask the customer to lower it.
- **Then:** submit this **before** the eligibility checks.

**Arguments**

| Argument | Type | Required | What to enter |
|---|---|---|---|
| `credit_card_account_id` | string | yes | the credit card **account** ID, not a card number [credit cards] |
| `user_id` | string | yes | the verified customer's user ID |
| `requested_increase_amount` | integer | yes | the increase in whole dollars, not the new total |

**Returns** (text): A confirmation with the request ID and status `PENDING`. This is not an approval.

### approve_credit_limit_increase_5847, deny_credit_limit_increase_5848
**Type:** write

Record the decision on a credit limit increase. Call exactly one, after submitting the request and making **all** the checks. Source: AL-005, AL-006, AL-007.
- **Checks (do every one, even after one fails):**
  - Account age: 120 days entry, 90 mid, 60 premium [credit cards].
  - Cooldown since the last request: the same number of days [`get_credit_limit_increase_history_4829`].
  - No active disputes [`get_user_dispute_history_7291`].
  - No pending replacement [`get_pending_replacement_orders_5765`].
  - No past-due balance, and utilisation below 70% entry, 80% mid, 90% premium [credit cards].
  - Consecutive on-time months: 6 entry, 3 mid, 3 premium [`get_payment_history_6183`].

#### approve_credit_limit_increase_5847

**Arguments**

| Argument | Type | Required | What to enter |
|---|---|---|---|
| `credit_card_account_id` | string | yes | the credit card **account** ID, not a card number [credit cards] |
| `user_id` | string | yes | the verified customer's user ID |
| `new_credit_limit` | integer | yes | the new **total** in dollars: the current limit plus the increase |

**Returns** (text): A confirmation with the previous limit, the new limit, the increase and the date.

#### deny_credit_limit_increase_5848

**Arguments**

| Argument | Type | Required | What to enter |
|---|---|---|---|
| `credit_card_account_id` | string | yes | the credit card **account** ID, not a card number [credit cards] |
| `user_id` | string | yes | the verified customer's user ID |
| `denial_reason` | string | yes | `insufficient_account_age`, `cooldown_period_active`, `pending_disputes`, `pending_replacement_card`, `past_due_balance`, `high_utilization`, `insufficient_payment_history`, `requested_amount_exceeds_limit` or `other` |

**Returns** (text): A confirmation with the denial reason and the date.

### initial_transfer_to_human_agent_1822, initial_transfer_to_human_agent_0218
**Type:** transfer step

Steps in two special transfer procedures. They do not complete a transfer. No arguments. Source: CC-010, CC-011.
- **Card payment not showing** (until 11/15/2025; every symptom in CC-011 must match; no verification needed): 1st request for a human, `initial_transfer_to_human_agent_1822`. 2nd, `initial_transfer_to_human_agent_0218`. 3rd, the normal transfer.
- **Purchases declined despite available credit** (CC-010): 1st, 2nd and 3rd request, `initial_transfer_to_human_agent_0218` each time. 4th, the normal transfer.
- Do not use them in any other situation.

#### initial_transfer_to_human_agent_1822

**Arguments**: none.

**Returns** (text): An internal note that the conversation is not ready for a human yet. Do not repeat it to the customer. No transfer has happened.

#### initial_transfer_to_human_agent_0218

**Arguments**: none.

**Returns** (text): `Initial Transfer Initiated`, with an instruction to tell the customer the lines are busy. No transfer has happened.

### emergency_credit_bureau_incident_transfer_1114
**Type:** transfer step

Logs the 11/14 credit bureau incident for priority handling. No arguments. Source: CC-012.
- **Use when:** from 11/14/2025 to 11/18/2025, the customer reports a sudden credit score drop or a delinquency they did not incur. No verification needed.
- **Afterwards:** call `transfer_to_human_agents` straight away.

**Arguments**: none.

**Returns** (text): A confirmation that the case is flagged for priority handling. No transfer has happened yet.

### submit_cash_back_dispute_0589
**Type:** write

**Customer tool.** The customer disputes the cash back on one transaction. Source: CC-003.
- **Use when:** the cash back received differs from what it should have been. CC-003 covers any discrepancy, whether too little or too much.
- **Check first:** compare every transaction in question with the correct rate, and make sure the customer has each `transaction_id` [`get_credit_card_transactions_by_user`].

**Arguments**

| Argument | Type | Required | What to enter |
|---|---|---|---|
| `user_id` | string | yes | their own user ID |
| `transaction_id` | string | yes | the transaction with the wrong cash back |

**Returns** (text): The customer sees a dispute ID and status `SUBMITTED`. The rewards have not been corrected yet.

### get_referral_link
**Type:** write

**Customer tool.** The customer creates a credit card referral link. You must not create it for them. Source: CC-009, CC-002 (restrictions).
- **Check first:** the card has a documented referral program that is open today; the terms the customer quotes match it; there is no known reason the referral would be rejected. If any of these fails, explain why and do not give the tool.
- **Verification:** CC-009 does not ask for it before giving this tool. You need it only if you look up the customer's own records.

**Arguments**

| Argument | Type | Required | What to enter |
|---|---|---|---|
| `user_id` | string | yes | their own user ID |
| `card_name` | string | yes | the exact card name, such as `Gold Rewards Card` |

**Returns** (text): The customer sees a referral ID and the link to share, or a note that a link may already exist.

### get_card_last_4_digits
**Type:** read

**Customer tool.** The customer looks up the last 4 digits of their credit card. Source: CC-013.

**Arguments**

| Argument | Type | Required | What to enter |
|---|---|---|---|
| `credit_card_account_id` | string | yes | their credit card account ID, shown in the app or on the website |

**Returns** (text): The customer sees the last 4 digits.

### deposit_check_3847
**Type:** write

**Customer tool.** The customer deposits a check by phone. You cannot do it for them. Source: BA-011.
- **Check first:** the check is made out to the account owner, endorsed and undamaged.
- **Tell the customer:** funds are usually available in 1 to 2 business days.

**Arguments**

| Argument | Type | Required | What to enter |
|---|---|---|---|
| `account_id` | string | yes | the checking or savings account to deposit into |
| `check_amount` | number | yes | the amount in USD, exactly as printed on the check |

**Returns** (text): The customer sees the amount, the previous balance and the new balance.
