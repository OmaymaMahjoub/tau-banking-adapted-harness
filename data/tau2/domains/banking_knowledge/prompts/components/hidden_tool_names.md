## Hidden Tools

These are the discoverable tools documented in the knowledge base. A name on this list counts as found in the knowledge base, so you may unlock or give it without searching for the name first.

**Plan with this list.** Before you tell a customer what you found or what their options are, compare every problem you found with the "Use when" column, including problems they did not mention or that are in their favour.

"Use when" is only a pointer. Whether a tool applies to this customer still comes from the knowledge base, so read the procedure before you act. A tool's details (when to use it, what to check first, what each argument means) appear in `<hidden_tool_details>` once you unlock it, or once you try to call it or give it to the customer.

Before you tell a customer that something cannot be done, check this list for a tool that does it.

When a rule depends on a fact about the customer (how long an account has been open, its balance, pending transactions, card status, earlier disputes or orders), look that fact up with a look-up tool. Do this before you act and before you tell the customer they qualify. Do not assume it.

Types: **read** only looks something up. **Write** changes the customer's records, and some writes cannot be undone. **Transfer step** is part of a special transfer procedure. CC-0NN is the file `doc_credit_cards_credit_cards__general__0NN.md`.

### Tools you unlock and call

**Look-ups**

| Tool | Type | Use when |
|---|---|---|
| `get_all_user_accounts_by_user_id_3847` | read | a rule depends on the customer's accounts: status, balance, age, how many |
| `get_bank_account_transactions_9173` | read | you need bank transactions: pending items, fees, rebates, interest, a charge to dispute |
| `get_debit_cards_by_account_id_7823` | read | you need a debit card's ID, status, age or issue reason; before any debit card action |
| `get_debit_dispute_status_7483` | read | the customer asks about a debit dispute, or before filing another |
| `get_atm_deposit_images_8473` | read | a deposit at a Rho-Bank ATM was not credited |
| `get_user_dispute_history_7291` | read | you need the credit card transaction disputes: pending, or in the past 12 months; not cash back disputes |
| `get_pending_replacement_orders_5765` | read | before closing a credit card, changing its limit or ordering a replacement |
| `get_closure_reason_history_8293` | read | the customer wants to close a credit card, before any retention offer |
| `get_credit_limit_increase_history_4829` | read | deciding a limit increase: when was the last request |
| `get_payment_history_6183` | read | deciding a limit increase: were payments on time |

**Bank accounts**

| Tool | Type | Use when |
|---|---|---|
| `open_bank_account_4821` | write | the customer wants a new checking or savings account, personal or business |
| `close_bank_account_7392` | write | the customer wants to close a checking or savings account (permanent) |
| `transfer_funds_between_bank_accounts_7291` | write | money must move between the customer's own bank accounts |
| `apply_checking_account_credit_5829` | write | a checking rebate is missing, or a fee does not match the fee schedule |
| `apply_savings_account_credit_6831` | write | savings interest or a savings fee was wrong |
| `submit_interest_discrepancy_report_7294` | write | savings interest was wrong, after the credit is applied |

**Debit cards**

| Tool | Type | Use when |
|---|---|---|
| `order_debit_card_5739` | write | the customer needs a debit card, first or replacement |
| `close_debit_card_4721` | write | a debit card must be closed: lost, stolen, fraud, damaged, not needed (permanent) |
| `freeze_debit_card_3892` | write | a debit card is misplaced, or should be paused (can be undone) |
| `unfreeze_debit_card_3893` | write | a frozen debit card should work again |
| `activate_debit_card_8291` | write | activating the account's first debit card |
| `activate_debit_card_8292` | write | activating a card that replaces a lost, stolen or fraud card |
| `activate_debit_card_8293` | write | activating a card that replaces an expired, damaged, upgraded or bank-reissued card |
| `reset_debit_card_pin_6284` | write | the customer forgot their debit card PIN |
| `change_debit_card_pin_6285` | write | the customer knows their PIN and wants a new one |
| `file_debit_card_transaction_dispute_6281` | write | a debit card or ATM transaction is wrong or unauthorised; one call per transaction |
| `set_debit_card_recurring_block_7382` | write | all recurring payments on a debit card should be blocked or unblocked |
| `clear_debit_card_fraud_alert_4892` | write | a debit card is held by a fraud alert or velocity block |
| `request_temporary_debit_card_limit_increase_8374` | write | the customer needs a higher debit card limit for 24 hours |

**Credit cards**

| Tool | Type | Use when |
|---|---|---|
| `file_credit_card_transaction_dispute_4829` | write | a credit card charge is wrong or unauthorised; not for wrong cash back |
| `order_replacement_credit_card_7291` | write | a credit card is lost, stolen, damaged, expired or compromised (cancels the old card) |
| `update_transaction_rewards_3847` | write | a cash back dispute was approved and the rewards need correcting |
| `apply_statement_credit_8472` | write | a credit card account is due a credit in dollars |
| `pay_credit_card_from_checking_9182` | write | the customer wants to pay a credit card from their checking account |
| `close_credit_card_account_7834` | write | the customer wants to close a credit card, after the retention steps (permanent) |
| `log_credit_card_closure_reason_4521` | write | the customer says why they want to close a credit card |
| `apply_credit_card_account_flag_6147` | write | the customer accepts an annual fee waiver in the retention steps |
| `submit_credit_limit_increase_request_7392` | write | the customer asks for a higher credit limit; before the decision |
| `approve_credit_limit_increase_5847` | write | every limit increase check passed |
| `deny_credit_limit_increase_5848` | write | any limit increase check failed |

**Special transfer steps (only in the specific incidents that name them)**

| Tool | Type | Use when |
|---|---|---|
| `initial_transfer_to_human_agent_1822` | transfer step | a card payment is not showing (CC-011) and the customer asks for a human |
| `initial_transfer_to_human_agent_0218` | transfer step | the same incident, or purchases declined despite available credit (CC-010), and the customer asks for a human |
| `emergency_credit_bureau_incident_transfer_1114` | transfer step | a sudden credit score drop or false delinquency (CC-012) |

### Tools you give to the customer

The customer runs these, not you. Use `give_discoverable_user_tool`.

| Tool | Type | Use when |
|---|---|---|
| `submit_cash_back_dispute_0589` | write | cash back on a credit card transaction is wrong, too little **or** too much |
| `get_referral_link` | write | the customer wants to refer someone to a credit card that has a documented referral program |
| `get_card_last_4_digits` | read | the customer needs the last 4 digits of their credit card |
| `deposit_check_3847` | write | the customer wants to deposit a check by phone |
