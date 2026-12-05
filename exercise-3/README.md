# Exercise 3 – Trivy Scan Gate Helper

## Purpose
A Python utility that reads Trivy JSON vulnerability reports, generates a Markdown summary, and applies a configurable severity-based security gate.

## Inputs
- Trivy JSON vulnerability report.
- Severity threshold: UNKNOWN, LOW, MEDIUM, HIGH, or CRITICAL.
- Optional `--require-fix` flag.

## Outputs
- Markdown vulnerability summary.
- Severity-wise finding counts.
- Gate-triggering findings.
- Exit code: 0 = PASS, 1 = gate triggered, 2 = input or processing error.

## Assumptions and Scope
- Input follows Trivy JSON report structure.
- Evaluates vulnerabilities only, not misconfigurations, secrets, or licenses.
- `--require-fix` checks for a non-empty FixedVersion.
- A suggested fix does not mean the vulnerability has been remediated.
- The utility does not modify images or install patches.

## Example Usage

Default CRITICAL gate:

    python3 exercise-3/scan_gate.py --input evidence/trivy-image.json --output exercise-3/scan-summary.md

CRITICAL findings with available fixes:

    python3 exercise-3/scan_gate.py --input evidence/trivy-image.json --output exercise-3/scan-summary-fixed.md --fail-on CRITICAL --require-fix

Run tests:

    python3 -m unittest discover -s exercise-3 -p 'test_*.py'

## Test Results
Five tests passed:
1. CRITICAL vulnerability triggers the gate.
2. Empty vulnerability list passes the gate.
3. Invalid JSON is rejected.
4. HIGH threshold includes HIGH and CRITICAL findings.
5. `--require-fix` gates only findings with a non-empty FixedVersion.

## Production Improvements
- Add misconfiguration and secret scanning support.
- Integrate with CI/CD pipelines.
- Add approved exception policies with expiry.
- Support JSON and CSV output.
- Add stricter schema validation and CI artifact publishing.

## Security Considerations
Uses Python standard-library modules and requires no credentials or external services. Synthetic data is used in tests. Reports must be reviewed before production deployment decisions.
