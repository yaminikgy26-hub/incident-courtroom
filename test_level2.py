import json, level2
rep = {"is_incident": True, "confidence": 0.7, "root_cause": "x", "evidence": {"E1": {"source": "logs", "data": "d"}}}
good = {"options": [{f: ["E1"] if f == "evidence" else "y" for f in level2.FIELDS}]}
bad = {"options": [{"action": "y"}]}
assert level2.build(rep, lambda s, u: (good, 1))["status"] == "AWAITING_HUMAN_APPROVAL"
assert level2.build(rep, lambda s, u: (bad, 1))["status"] == "ESCALATE_TO_HUMAN"
assert level2.build({**rep, "is_incident": False}, None)["status"] == "NO_ACTION_PROPOSED"
assert level2.build({**rep, "confidence": 0.2}, None)["status"] == "ESCALATE_TO_HUMAN"
assert level2.build(rep, lambda s, u: (good, 1))["changes_applied"] is False
assert level2.page("t", level2.build(rep, lambda s, u: (good, 1)))
k = {**rep, "suspects": [{"for": ["E1"]}]}
assert level2.keystones(k) == ["E1"]
print("level 2 tests passed")
