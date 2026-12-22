"""Say in plain words what a ruleset file enforces."""
import json


def explain(ruleset):
    rules = {rule["type"]: rule.get("parameters", {}) for rule in ruleset["rules"]}
    lines = []
    if ruleset["enforcement"] != "active":
        lines.append("WARNING: not active, nothing is enforced")
    if "deletion" not in rules:
        lines.append("WARNING: the branch can be deleted")
    if "non_fast_forward" not in rules:
        lines.append("WARNING: force push is allowed")
    review = rules.get("pull_request")
    if not review or review["required_approving_review_count"] < 1:
        lines.append("WARNING: no review is required")
    else:
        lines.append(f"reviews needed: {review['required_approving_review_count']}")
        if not review["dismiss_stale_reviews_on_push"]:
            lines.append("WARNING: an approval survives new commits")
    checks = rules.get("required_status_checks", {}).get("required_status_checks", [])
    lines.append("checks needed: " + ", ".join(c["context"] for c in checks) if checks
                 else "WARNING: no check is required")
    return lines


if __name__ == "__main__":
    with open("ruleset.json", encoding="utf-8") as file:
        ruleset = json.load(file)
    print("\n".join(explain(ruleset)))
    print("--- after a careless edit")
    ruleset["rules"] = [r for r in ruleset["rules"] if r["type"] != "required_status_checks"]
    ruleset["enforcement"] = "evaluate"
    print("\n".join(explain(ruleset)))
