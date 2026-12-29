# Incident Courtroom
Read-only incident diagnosis: competing suspects, an evidence ledger, a citation checker and computed confidence.

## Run (Python 3.10+, no packages)
    python make_scenarios.py && python agent.py scenarios/*          # rules-only baseline
    # PowerShell: $env:LLM_API_KEY="..."; $env:LLM_MODEL="..."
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

## Level 2: remediation and approval
    python level2.py --llm scenarios/*                      # diagnose, recommend, stop at the gate
    python level2.py --decide reports/s1.approval.json      # a person approves or rejects

## One command (needs Docker)
    docker build -t court . && docker run court             # tests and no-model run

Knockout test: each package names the single exhibits the confidence depends on, for the reviewer to verify first.
Packages hold options with risks, impact, validation, rollback, cited and missing evidence. Nothing is ever applied.
The checker confirms fields are filled and IDs exist, not that a fix is correct.

## Declaration
- Model: gemini-flash-lite-latest (Google Gemini API, OpenAI-compatible endpoint). The alias can change over time.
- Config: temperature 0, no seed, up to 8 investigation steps and 3 package attempts.
- Prompts: `SYSTEM` in agent.py and in level2.py.
- Tokens and tool calls: recorded per run in reports/*.json and *.approval.json.
- Services: Google Gemini API, GitHub. AI assistance: Claude (code, documents, slides).
