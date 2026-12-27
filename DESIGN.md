# Incident Courtroom — Design Document

## 1. Overview
Incident Courtroom is a lightweight, read-only LLM-based incident diagnosis agent built for **Level 1: Detection and Root Cause Diagnosis** (IITM FedEx SMART Center Hackathon). Given an alert signal and a scenario folder containing logs, change events, dependency maps, and metrics, the agent gathers evidence iteratively and produces a structured, evidence-cited verdict (`incident=True/False`, root cause, confidence score, causal chain, and competing suspects).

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
| `s1` | Schema Drift | `source_api` v2 renamed `cust_id` → `customer_id`, breaking transform | `True` (conf=0.7) |
| `s2` | IAM Permission | Removal of `storage.objectCreator` caused `403` errors in ingest | `True` (conf=0.7) |
| `s3` | False Alarm | Scheduled holiday closure of partner offices reduced source data | `False` (conf=0.5) |
| `s4` | Rate Limiting | Parallel workers spiked `4 → 40`, causing `429` errors from `source_api` | `True` (conf=0.55) |
| `s5` | Custom (Extensibility) | Expired API key (`billing_key_v1`) caused `401` without code changes | `True` (conf=0.7) |

## 4. Safety & Reproducibility
- **Zero Side Effects**: All tools are strictly read-only.
- **Data Masking**: Emails and tokens are masked (`<EMAIL>`, `<MASKED>`) prior to LLM calls.
- **No Hard-Coding**: Adding `s5` required zero edits to `agent.py`.
- **Secrets Hygiene**: API keys are passed exclusively via environment variables (`LLM_API_KEY`, `LLM_MODEL`) and never committed to source control.## Level 2
Diagnosis -> gate on verdict and confidence (false alarm: no action; below 0.5: escalate) -> model proposes two options -> package checker (all fields filled, known evidence IDs, 3 tries) -> JSON and HTML package -> stop.
The human decision is a separate command. It records reviewer, comment, time and the package hash. No code path executes a remediation.
Risks: a proposed fix can be wrong or unsafe despite passing the checker, so human review is required.
