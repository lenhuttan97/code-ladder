from plan import PLAN, review

print("the plan in this lesson:", review(PLAN) or "no problems found")
draft = {"goal": "hiểu agent", "new_terms": ["agent", "tool", "loop", "context", "token", "MCP"]}
for problem in review(draft):
    print(" -", problem)
