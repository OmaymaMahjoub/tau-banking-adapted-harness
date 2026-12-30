# What we changed from the baseline

The brief is in [PACK.md](PACK.md) and the setup is in [README.md](README.md). This page covers our changes, what happened on DEV, and what is still open.

## Read these first

| Page | What it covers |
|---|---|
| [τ-Banking harness explainer](https://claude.ai/artifact/EcQYZcMvRHrvzq5m39rhCs) | How the benchmark works, how a run is graded, and our plan before the session |
| [DEV baseline failure analysis](https://claude.ai/artifact/T2GX4ei7ydoCzhGxThR464) | Why 13 of the 24 baseline tasks failed, task by task |

Both pages discuss expected answers, so they are for people only. They must never become agent input.

## The idea

In most failures the agent had already found the right document, but applied it badly or acted too early. So the harness does two things:

1. **Shows a rule when it matters,** instead of putting everything in the prompt.
2. **Checks an action before it runs.** A draft that fails a check is held, and the agent decides again. The number of holds is limited, so checks cannot block a conversation.

## What we added

| Part | What it does | Where |
|---|---|---|
| Transfer rules | One page with every rule on transferring to a human, with its source document. Loaded when a transfer comes up | `prompts/components/human_transfer.md` |
| Hidden tools | The agent sees the tool names from the start. The details of a tool load when it is about to be used | `prompts/components/hidden_tool_names.md`, `hidden_tool_details.md` |
| Code checks | Before medium and high-risk actions: is the customer verified, were the look-ups done, are the IDs real? | `src/tau2/agent/action_checks.py`, `tool_risk.json` |
| Model review | A second model call reviews high-risk actions, and replies that make a claim | `src/tau2/agent/model_review.py` |
| Agent | Brings these together | `src/tau2/agent/on_demand_agent.py` |
| Maintenance | Reports when a source document changed after the rules were written | `maintenance/` |

`prompts/` and `tool_risk.json` are in `data/tau2/domains/banking_knowledge/`.

The baseline agent and its prompt are unchanged. The new agent comes in four versions, each adding one step, so the steps can be compared:

| `--agent` | Loads rules on demand | Code checks | Reviews high-risk actions | Reviews replies |
|---|---|---|---|---|
| `on_demand_agent` | ✓ | | | |
| `on_demand_checks_agent` | ✓ | ✓ | | |
| `on_demand_review_agent` | ✓ | ✓ | ✓ | |
| `on_demand_verified_agent` (default in `run.sh`) | ✓ | ✓ | ✓ | ✓ |

## Results: full DEV run (24 tasks, one run each)

New agent: `on_demand_verified_agent`, with every check on, at commit `769bc98`, run on 2026-12-30. Results and readable traces are in [results/dev-sonnet55-on-demand-verified](results/dev-sonnet55-on-demand-verified/traces/index.md); the baseline's are in [baseline/dev-sonnet55-terminal](baseline/dev-sonnet55-terminal/traces/index.md). Both folders contain expected answers, so they must never become agent input.

| | Baseline | New agent |
|---|---|---|
| All 24 tasks | 11 (46%) | **13 (54%)** |
| Without the 4 tasks whose answer key is wrong | 11 of 20 (55%) | **13 of 20 (65%)** |
| Cost of the run | $49.92 | $52.90 |

**What changed**

| Task | Baseline | New agent | What we saw |
|---|---|---|---|
| 014, letter about an offer | ❌ | ✅ | The baseline setup also passes this one sometimes (2 of 4 runs) |
| 078, lost wallet | ❌ | ✅ | Failed earlier without verification, passes with it. One run each |
| 081, stolen wallet | ❌ | ✅ | Also passed in an earlier run with verification: 2 of 2 |
| 099, refer a friend's business | ❌ | ✅ | Also passed in an earlier run with verification: 2 of 2 |
| 048, closing four cards | ✅ | ❌ | Closed one extra card. The agent asked again about it, and this time the customer said to close it |
| 075, lowest ATM fees abroad | ✅ | ❌ | Agent mistake: picked Purple without mentioning a $2.50 fee that was in its search results |

- **Passed both times (9):** 016, 018, 024, 028, 057, 072, 074, 098, 101.
- **Failed both times (9):**

| Task | Why it still fails |
|---|---|
| 026, 082, 083, 084 | The answer key is wrong. In 083 the agent also froze a card without asking the customer |
| 070, 071 | Questionable key: it wants an account for companies under 4 years old, but the customer doesn't know the company's age. In 071 the agent also switched savings account without explaining why |
| 066, 087 | Debatable. 066: no credit card application, and a different closure reason. 087: hands a fraud case to a human (2 of 2 runs), while the key wants a dispute filed |
| 015 | Agent mistake: asked for identity checks before giving a referral link, although none are needed. Our note saying so loads only when the tool is about to be used |

**How far to trust this:** a lead of 2 tasks with one run per task could be chance. The new setup also gives the agent a writable workspace, while the baseline's is read-only, so the gain may not come only from our rules and checks.

## Can we trust the grader?

- **The grading code: yes.** Re-running its database check on all 24 baseline runs gave the same results.
- **The answer keys: not always.** Four are wrong (026, 082, 083, 084). We report those separately and do not tune the agent to match them.

## Still open

1. **Repeat the 6 tasks that changed** (014, 048, 075, 078, 081, 099), a few runs each, to see which gains and losses are real.
2. **Run the evaluation set in full (TEST, 37 tasks).** Once, with everything frozen first.
3. **Knowledge stacking in the state.** Today every message and tool result is appended and sent again each turn, so the state only grows. The idea is to change the skeleton: a fixed template with slots (customer, open requests, rules in use, actions done) that we update instead of append to.
4. **A checker for the grader.** Check that it works properly. Example: in 026 the key expects 1,500 points, but the bank's rounding rule gives 1,499.
