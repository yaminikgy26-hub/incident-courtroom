# Incident Courtroom
Read-only incident diagnosis: competing suspects, an evidence ledger, a citation checker and computed confidence.

## Run (Python 3.10+, no packages)
    python make_scenarios.py && python agent.py scenarios/*          # rules-only baseline
    export LLM_API_KEY=... LLM_MODEL=...   # Gemini by default; set LLM_BASE_URL for others
    python agent.py --llm scenarios/*                                # agent mode
Reports (JSON with reasoning trace, and HTML) are written to reports/.

## How it works
Signal -> read-only tools -> evidence IDs -> suspects for/against -> citation check -> confidence.
- No write tools exist. Logs are treated as untrusted data.
- Emails, secrets and long numbers are masked.
- The checker confirms cited IDs exist, not that they logically prove the claim.

## Limits
Data is simulated. Rules-only mode is a weak baseline. Masking is pattern-based.

## Declaration
Model, version, tokens: fill in after your runs. Temperature 0. AI assistance used: Claude.
