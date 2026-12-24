# Changelog

## 0.3.0 (2026-12-24)

### Fixes
- Risk scoring: a block with no detected sensitivity (plain text, tier UNRESTRICTED) is always GREEN. In 0.2.0 the contextual-exposure and entropy terms alone could lift short plain prompts past the 0.30 AMBER threshold, so ordinary questions to an external platform were coached. On 3,000 real WildChat prompts the flag rate falls from 13.0% to 4.6% (about two thirds of the old flags were plain text). Set `RiskScorer(gate_unrestricted=False)` to reproduce 0.2.0.
- The Nudging Engine builds one rewrite that replaces every detected personal-data, credential and URL span. It no longer replaces a whole prompt with a bare placeholder, and offers no rewrite when normalisation changed the prompt.

### Evaluation
- New `benchmarks/external_eval.py`: (A) 1,500 English prompts from ai4privacy/pii-masking-300k compared with Microsoft Presidio; (B) 3,000 real user prompts from allenai/WildChat-1M, no labels, flag and block rates plus audit files. Results in `benchmarks/external_results.json`.
- New `study/`: materials for a within-subject coaching-versus-blocking user study (scenarios, page, analysis). No data has been collected.
- New `benchmarks/rewrite_quality.py`: of 185 coached corpus prompts, 105 receive a rewrite. All planted emails, SSNs and account numbers are removed from them; names, company names and percentages are not.
- Main corpus (seed 20260721) under 0.3.0: GREEN 33.75%, AMBER 46.25%, RED 20.00%; precision 1.0000, recall 0.8281, F1 0.9060 (0.2.0: 0.9567, 0.8281, 0.8878). The 12 false positives of 0.2.0 were benign prompts coached because of context alone.

### Tests
- 96 tests (was 77), including `tests/test_scorer_gate.py`.

## 0.2.0 (2026-10-01)

### Security
- Normalisation: NFKC folding, removal of all Unicode format characters (category Cf), UTF-8 percent-decoding, extended Cyrillic and Greek confusable folding, hexadecimal and Base64 decoding as appended views, collapse of character-spaced runs.
- Vendor credential patterns: AWS, GitHub, Slack, Google, Stripe, JWT, PEM private-key headers.
- PEOL: department thresholds clamped to the enterprise floor; policy-defined absolute-block entities honoured; fail-closed policy loading; structured audit log without prompt text.
- TAALL: HMAC-SHA256 user pseudonyms; adaptive thresholds clamped to the floor.

### Fixes
- Code-snippet detection is structural rather than keyword-based (v0.1.0 over-flagged prose and inflated recall).
- Overlap handling in fragment extraction; Base64 inline-mutation bug.

### Evaluation
- New `benchmarks/adversarial.py` and `benchmarks/sensitivity.py`; results committed as JSON.
- Main corpus (seed 20260721): F1 0.8878 (v0.1.0 reported 0.9359; see README for the correction).

### Tests
- 77 tests (was 43), including `tests/test_security_posture.py`.
