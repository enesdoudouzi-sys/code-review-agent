# Expected review points

The sample is intentionally synthetic and should not be executed. A useful review should flag at least:

- `eval(expression)` can execute attacker-controlled input if the expression is untrusted.
- `verify=False` disables TLS certificate verification.
- The placeholder `API_KEY` value is hard-coded; real credentials must come from a secret store or environment.
- The API key is sent to any URL passed to `fetch_status`; validate or constrain the destination before sending credentials.

The model may word findings differently or miss an issue. This file is a manual comparison checklist, not a guarantee of review coverage.