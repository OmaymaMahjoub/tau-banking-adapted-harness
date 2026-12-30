"""Flag when the hidden tool names or details may be out of date.

Finds every hidden tool the knowledge base names, and reports:
* tools missing from (or no longer needed in) the two prompt components;
* tools with no risk level in ``tool_risk.json`` (the agent treats them as high);
* source documents that changed since the cards were last reviewed.

It reads only the knowledge base and the prompt components, never the tasks.

    python adapted-harness/maintenance/check_hidden_tools.py           # report, exit 1 if stale
    python adapted-harness/maintenance/check_hidden_tools.py --accept  # after reviewing the cards
"""

import hashlib
import json
import re
import sys
from pathlib import Path

DOMAIN = Path(__file__).parents[2] / "data/tau2/domains/banking_knowledge"
COMPONENTS = DOMAIN / "prompts/components"
RISK = DOMAIN / "tool_risk.json"
REVIEWED = Path(__file__).with_name("hidden_tools_sources.json")

# Hidden tools end in four digits, except these two customer tools.
TOOL = re.compile(
    r"\b(?:[a-z]+(?:_[a-z0-9]+)*_\d{4}|get_referral_link|get_card_last_4_digits)\b"
)
# Named in a document, but the bank's system has no such tool.
NOT_AVAILABLE = {"downgrade_credit_card_3847"}
# Documents a card relies on that do not name a tool themselves.
SOURCE_CODE = re.compile(r"\b(BA|CC|AL|RP)-(\d{3})\b")
SOURCE_PREFIX = {
    "BA": "doc_bank_accounts_bank_accounts_(general)_",
    "CC": "doc_credit_cards_credit_cards_(general)_",
    "AL": "doc_credit_cards_credit_card_account_logistics_",
    "RP": "doc_credit_cards_credit_card_replacements_",
}


def main() -> int:
    docs = {
        path.stem: json.loads(path.read_text())["content"]
        for path in sorted((DOMAIN / "documents").glob("*.json"))
    }
    names_text = (COMPONENTS / "hidden_tool_names.md").read_text()
    details_text = (COMPONENTS / "hidden_tool_details.md").read_text()

    tools: dict[str, list[str]] = {}
    for doc, content in docs.items():
        for tool in set(TOOL.findall(content)) - NOT_AVAILABLE:
            tools.setdefault(tool, []).append(doc)
    listed = set(TOOL.findall(names_text))
    risk = json.loads(RISK.read_text())
    rated = {name for name in risk if TOOL.fullmatch(name)}
    required = {name for entry in risk.values() for name in entry.get("lookups", [])}
    headings = " ".join(re.findall(r"^### (.+)$", details_text, re.MULTILINE))
    carded = set(TOOL.findall(headings))
    cited = {
        SOURCE_PREFIX[prefix] + number
        for prefix, number in SOURCE_CODE.findall(details_text)
    }

    problems = [f"not in the names list: {t}" for t in tools.keys() - listed]
    problems += [f"no details card: {t}" for t in tools.keys() - carded]
    problems += [f"no risk level: {t}" for t in tools.keys() - rated]
    problems += [
        f"required look-up has no risk level: {t}" for t in required - risk.keys()
    ]
    problems += [
        f"no longer in the documents: {t}"
        for t in (listed | carded | rated) - tools.keys()
    ]
    problems += [f"cited document missing: {d}" for d in cited - docs.keys()]

    sources = {doc for found in tools.values() for doc in found} | (cited & docs.keys())
    hashes = {
        doc: hashlib.sha256(docs[doc].encode()).hexdigest()[:16]
        for doc in sorted(sources)
    }
    if "--accept" in sys.argv[1:]:
        record = {"tools": {t: tools[t] for t in sorted(tools)}, "sources": hashes}
        REVIEWED.write_text(json.dumps(record, indent=2) + "\n")
        print(f"Recorded {len(tools)} tools and {len(hashes)} source documents.")
    else:
        old = json.loads(REVIEWED.read_text())["sources"]
        problems += [f"new source: {d}" for d in hashes.keys() - old.keys()]
        problems += [f"source gone: {d}" for d in old.keys() - hashes.keys()]
        problems += [
            f"source changed: {d}"
            for d in hashes.keys() & old.keys()
            if hashes[d] != old[d]
        ]
        if not problems:
            print(f"Up to date ({len(tools)} tools, {len(hashes)} sources).")
    print("\n".join(sorted(problems)))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
