# DevSecOps Security Assessment

## Project Overview

This project demonstrates a local DevSecOps security pipeline using Semgrep, Trivy, OWASP ZAP, SBOM generation, and Cosign artifact signing.

The lab uses a deliberately vulnerable Python example for SAST and OWASP Juice Shop as a local test application and container image.

## What is DevSecOps?

DevSecOps integrates security into the software development and delivery lifecycle instead of treating it as a final testing activity. Development, platform/operations, and security teams share responsibility for protecting applications, infrastructure, and data.

Developers write secure code, review changes, fix findings, and avoid committing credentials. Platform and operations teams maintain secure build environments, access controls, deployment configurations, and monitoring. Security teams define policies, review risks, help prioritize vulnerabilities, and guide remediation. All teams collaborate rather than transferring security responsibility to one department.

Security checks can begin when code is committed and a pull request is created. SAST and secret scanning inspect source code. Dependency and container scanning check third-party packages and images during the build. The pipeline generates an SBOM to record software components. Approved artifacts are stored in a registry, signed, and verified before deployment. DAST tests the running application in an authorized environment. Deployment policies can prevent untrusted or vulnerable artifacts from reaching production.

A security finding is an observation that needs investigation; it does not automatically mean a release must stop. A build gate is an enforced policy that can fail a pipeline or block deployment. A risk exception is a formally approved, time-limited decision to accept a known risk when immediate remediation is not practical.

Teams should validate possible false positives before suppressing them and record the reason, reviewer, and evidence. Accepted risks need an accountable owner, business justification, compensating controls, approval, and expiry date. Remediation SLAs should reflect severity, exploitability, exposure, and business impact. Confirmed secret leakage and failed artifact verification should normally block release.

For audit purposes, retain commit identifiers, pull request approvals, pipeline logs, scan reports, SBOMs, artifact digests, signatures, exception approvals, and remediation records. These records demonstrate what was tested, what was approved, and what was released.

## Lab Environment

- Ubuntu on WSL2 and Docker Desktop
- Semgrep Community Edition
- Trivy
- OWASP ZAP Baseline
- Cosign
- OWASP Juice Shop
- Python sample source files

## Local Pipeline

Run the pipeline from the project root using `make all`.

Stages:
1. Semgrep scans Python source using a custom SQL injection rule.
2. Trivy scans the Juice Shop image and creates JSON and table reports.
3. Trivy generates a CycloneDX SBOM.
4. OWASP ZAP runs a passive baseline scan against local Juice Shop.
5. Cosign signs the SBOM using a local lab key.
6. Cosign verifies the SBOM signature using the public key.

## Results and Remediation

- **Semgrep:** Detected one potential SQL injection in `app/vulnerable.py`. `app/secure.py` demonstrates parameterized SQL. The custom rule detected the vulnerable example but not the secure example.
- **Trivy:** Generated image scan reports. The upstream Juice Shop image report includes a HIGH-severity private-key pattern finding. This is from the third-party image, not a credential belonging to this project.
- **Filesystem scan:** No secrets were detected, but dependency manifests and supported configuration files were absent for some scanner types. This is not a complete clean vulnerability scan.
- **SBOM:** Generated CycloneDX 1.7 inventory with 609 components at scan time. An SBOM is an inventory, not a vulnerability report.
- **ZAP:** Scanned 116 URLs: 62 PASS, 6 WARN, and 0 FAIL. Warnings require review and are not automatically confirmed exploitable vulnerabilities.
- **Cosign:** Local signing and verification succeeded. Transparency-log verification was skipped, so this is a local lab demonstration only.

## Security Policy

See [docs/decision-table.md](docs/decision-table.md) for BLOCK, WARN, and REQUIRE EXCEPTION decisions.

## Evidence

- `evidence/` contains Semgrep, Trivy, ZAP, and Cosign outputs.
- `sbom/` contains the CycloneDX SBOM.
- `cosign/` contains the public verification key. The private key is excluded from Git.

## Limitations and Production Improvements

This is a local demonstration, not a production deployment pipeline. Semgrep currently records findings but does not enforce a severity-based gate. Trivy scans the upstream Juice Shop image rather than a custom application image. ZAP uses passive baseline testing; active scans require explicit authorization. Local Cosign signing with transparency verification skipped is not suitable for production.

Production adoption should include protected key management or keyless signing, verified identities, transparency and provenance checks, deployment admission policies, dependency manifests, centralized evidence retention, branch protection, security approvals, remediation SLAs, and documented exception handling.

## Safety

Only scan systems you own or have explicit permission to test. Juice Shop is hosted locally for this assessment and must not be exposed publicly.

Security ownership continues after deployment. Operations teams monitor application behaviour, logs, and alerts, while developers investigate defects and security teams review emerging threats. Lessons from incidents should feed back into secure coding standards, pipeline rules, and future releases.

## Remediation Examples

See [docs/remediation-examples.md](docs/remediation-examples.md) for two before-and-after examples:

1. SQL injection prevention using parameterized queries, validated with the custom Semgrep rule.
2. Container privilege reduction by switching from the default root user to a dedicated non-root user. This configuration example still requires independent image-scan and runtime validation.

## Assessment Exercises

| Exercise | Topic | Documentation |
|---|---|---|
| 1 | DevSecOps CI/CD, SAST, image scanning, SBOM, DAST and Cosign | [Project Overview](README.md) |
| 2 | PKI, OpenBao and Dynamic Database Credentials | [Exercise 2](exercise-2/README.md) |
| 3 | Python Security Scanning Gate and Unit Tests | [Exercise 3](exercise-3/README.md) |
| 4 | MITRE Caldera Research and Safe ATT&CK Ability Mapping | [Exercise 4](exercise-4/README.md) |
| 5 | Kubernetes Security Hardening, RBAC and Policy Validation | [Exercise 5](exercise-5/README.md) |
| 6 | Secure AI-Enabled Kubernetes Platform Architecture | [Architecture](exercise-6/architecture.md) · [Diagram](exercise-6/architecture-diagram.md) |
| 7 | AI Security Tools, Threat Scenarios and Test Planning | [Exercise 7](exercise-7/README.md) |

## Additional Documentation

- [Security Decision Table](docs/decision-table.md)
- [Security Remediation Examples](docs/remediation-examples.md)
- [AI Assistance Declaration](docs/ai-assistance.md)
