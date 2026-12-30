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

## Results so far (DEV, targeted reruns)

"Verification" means the code checks and model reviews. We added it after the on-demand rules, so some tasks have only been run without it.

| Task | Baseline setup | New agent, **before** verification | New agent, **with** verification | What we saw |
|---|---|---|---|---|
| 081, stolen wallet | ❌ 0 of 2 | not run | ✅ 1 of 1 | Now transfers on the 4th request, as the policy says; the baseline did so on the 3rd |
| 099, refer a friend's business | ❌ 0 of 1 | ✅ 1 of 1 | ✅ 1 of 1 | Now does the account look-up the baseline skipped |
| 014, letter about an offer | 2 of 4 | ✅ 1 of 1 | not run | Refused a transfer once, then made it with the right reason code. The baseline is unstable here, so one pass proves little |
| 026, wrong cashback | ❌ 0 of 2 | 🟡 0 of 2 | not run | Now finds the tool it missed. One run failed only because of the wrong answer key |
| 078, lost wallet | ❌ 0 of 1 | ❌ 0 of 1 | **not run** | Ends with the right cards closed or frozen. The key also wants two cards frozen and unfrozen first |
| 087, three declined cards | ❌ 0 of 1 | not run | ❌ 0 of 1 | Transfers a fraud case, which document 039 supports. The key wants a dispute filed instead |

- **Now passing:** 081, 099 and 014.
- **Still failing:** 087 fails even with verification. 078 failed before verification existed, so we don't yet know whether verification helps it.
- **Not tried with the new agent:** the other 7 baseline failures (015, 066, 070, 071, 082, 083, 084) and the 11 tasks the baseline passes.

These are one or two runs per task, so they are early signs, not a score. The new setup also gives the agent a writable workspace, while the baseline's is read-only. "Before verification" is `on_demand_agent`; "with verification" is `on_demand_verified_agent`.

## Can we trust the grader?

- **The grading code: yes.** Re-running its database check on all 24 baseline runs gave the same results.
- **The answer keys: not always.** Four are wrong (026, 082, 083, 084). We report those separately and do not tune the agent to match them.

## Still open

1. **Run DEV in full (24 tasks) with verification on.** This gives the first real score, shows whether most of the failed tasks improve, and checks that we broke none of the 11 tasks the baseline passes.
2. **Run the evaluation set in full (TEST, 37 tasks).** Once, with everything frozen first.
3. **Knowledge stacking in the state.** Today every message and tool result is appended and sent again each turn, so the state only grows. The idea is to change the skeleton: a fixed template with slots (customer, open requests, rules in use, actions done) that we update instead of append to.
4. **A checker for the grader.** Check that it works properly. Example: in 026 the key expects 1,500 points, but the bank's rounding rule gives 1,499.
