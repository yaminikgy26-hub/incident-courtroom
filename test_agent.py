from agent import *
ev = Evidence("scenarios/s2")
ev.read("logs")
assert "abc123" not in str(ev.items) and "ops@" not in str(ev.items)
assert check(ev, {"is_incident": True, "causal_chain": [{"step": "x", "evidence": ["E99"]}]})
replies = iter([{"action": "read", "source": "changes"}, {"action": "verdict", "is_incident": True,
  "causal_chain": [{"step": "x", "evidence": ["E1"]}], "suspects": [{"for": ["E1"]}]}])
v, _ = investigate(ev, {}, ask=lambda s, u: (next(replies), 0))
assert v["is_incident"]
print("all tests passed")
