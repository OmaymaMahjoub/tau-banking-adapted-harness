"""Flag when prompts/components/human_transfer.md may be out of date.

Compares every knowledge base document that mentions transfers or escalation,
plus the policy header, with the versions reviewed when the rules were written.

    python adapted-harness/maintenance/check_transfer_rules.py           # report, exit 1 if stale
    python adapted-harness/maintenance/check_transfer_rules.py --accept  # after reviewing the rules
"""

import hashlib
import json
import re
import sys
from pathlib import Path

DOMAIN = Path(__file__).parents[2] / "data/tau2/domains/banking_knowledge"
REVIEWED = Path(__file__).with_name("transfer_rules_sources.json")
PATTERN = re.compile(
    r"transfer_to_human|initial_transfer|incident_transfer|escalat|supervisor"
    r"|manager approval|security team|to a human"
    r"|(?:human|live) (?:agent|specialist|representative)",
    re.IGNORECASE,
)


def current_sources() -> dict[str, str]:
    """Hash each document that mentions a transfer, and the policy header."""
    header = DOMAIN / "prompts/components/policy_header.md"
    texts = {"policy_header": header.read_text()}
    for path in sorted((DOMAIN / "documents").glob("*.json")):
        content = json.loads(path.read_text())["content"]
        if PATTERN.search(content):
            texts[path.stem] = content
    return {k: hashlib.sha256(v.encode()).hexdigest()[:16] for k, v in texts.items()}


def main() -> int:
    now = current_sources()
    if "--accept" in sys.argv[1:]:
        REVIEWED.write_text(json.dumps(now, indent=2) + "\n")
        print(f"Recorded {len(now)} reviewed sources.")
        return 0
    old = json.loads(REVIEWED.read_text())
    stale = [f"new: {k}" for k in now.keys() - old.keys()]
    stale += [f"gone: {k}" for k in old.keys() - now.keys()]
    stale += [f"changed: {k}" for k in now.keys() & old.keys() if now[k] != old[k]]
    print("\n".join(sorted(stale)) or f"Up to date ({len(now)} sources).")
    return 1 if stale else 0


if __name__ == "__main__":
    sys.exit(main())
