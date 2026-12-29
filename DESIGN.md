# Incident Courtroom — Design Document

## 1. Overview
Incident Courtroom is a lightweight, read-only LLM-based incident diagnosis agent built for **Level 1 (detection and root cause) and Level 2 (remediation and approval)** (IITM FedEx SMART Center Hackathon). Given an alert signal and a scenario folder containing logs, change events, dependency maps, and metrics, the agent gathers evidence iteratively and produces a structured, evidence-cited verdict (`incident=True/False`, root cause, confidence score, causal chain, and competing suspects).

## 2. Architecture
1. **Input Signal (`signal.json`)**: Incoming alert summary triggering investigation.
2. **Read-Only Tool Registry**:
   - `deps`: Service dependency graph (`deps.jsonl`)
   - `changes`: Recent config, deploy, IAM, and key-rotation events (`changes.jsonl`)
   - `logs`: Filtered application/runtime log entries (`logs.jsonl`)
   - `metrics`: Time-series metrics (`metrics.csv`)
3. **Iterative Reasoning Loop (`agent.py`)**:
   - Masks sensitive fields (emails, tokens, keys) before calling the LLM API.
   - Uses Google Gemini (`gemini-flash-lite-latest`) via OpenAI-compatible endpoint.
   - Evaluates competing hypotheses with explicit `for` and `against` evidence citations (`E1`, `E2`, `E3`, ...).
   - Outputs structured JSON and human-readable HTML reports to `reports/`.
4. **Rules-Only Fallback**: Runs deterministically without an API key for offline verification.

## 3. Verification Scenarios
| Scenario | Type | Expected Root Cause / Outcome | Verdict |
|---|---|---|---|
| `s1` | Schema Drift | `source_api` v2 renamed `cust_id` → `customer_id`, breaking transform | `True` |
| `s2` | IAM Permission | Removal of `storage.objectCreator` caused `403` errors in ingest | `True` |
| `s3` | False Alarm | Scheduled holiday closure of partner offices reduced source data | `False` |
| `s4` | Rate Limiting | Parallel workers spiked `4 → 40`, causing `429` errors from `source_api` | `True` |
| `s5` | Custom (Extensibility) | Expired API key (`billing_key_v1`) caused `401` without code changes | `True` |

## 4. Safety & Reproducibility
- **Zero Side Effects**: All tools are strictly read-only.
- **Data Masking**: Emails and tokens are masked (`<EMAIL>`, `<MASKED>`) prior to LLM calls.
- **No Hard-Coding**: Adding `s5` required zero edits to `agent.py`.
- **Secrets Hygiene**: API keys are passed exclusively via environment variables (`LLM_API_KEY`, `LLM_MODEL`) and never committed to source control.

## Level 2
Diagnosis -> inconclusive or confidence below 0.5: escalate; false alarm: no action -> model proposes two options -> checker (all fields filled, known evidence IDs) -> JSON and HTML package -> stop.
The human decision is a separate command recording reviewer, comment, time and package hash. No code path executes a remediation.

## Limits
Simulated data in a fixed folder format. Verdicts and confidence vary between runs. Masking is pattern-based and does not catch names or addresses. A fix that passes the checker can still be wrong.
