# DevSecOps Security Decision Table

| Decision | Conditions | Pipeline action | Approval / follow-up |
|---|---|---|---|
| BLOCK | Critical or High severity issue with credible exploitability and an exposed affected component | Fail the build or block deployment | Remediate and rerun the relevant security scan |
| BLOCK | Confirmed secret or private key exposed in source, logs, or an artifact | Stop the pipeline; revoke and rotate the credential | Security team validates rotation and checks for misuse |
| BLOCK | Artifact signature verification fails, or the artifact identity/digest does not match | Reject the artifact; do not deploy | Investigate signing identity, integrity, and provenance |
| BLOCK | Mandatory security policy is violated, such as an unapproved base image or prohibited license | Fail the policy gate | Correct the violation or request a formal exception |
| WARN | Medium or Low severity issue with limited exposure or no known practical exploit path | Allow pipeline to continue with a recorded finding | Assign an owner and track remediation |
| WARN | Scanner reports a possible false positive that has not yet been validated | Record the finding; do not silently suppress it | Security reviewer validates and documents the result |
| WARN | Informational DAST finding or missing recommended security header | Continue with a tracked improvement | Application owner assesses relevance and priority |
| REQUIRE EXCEPTION | A confirmed risk cannot be fixed before a justified release deadline | Hold deployment until a time-bound exception is approved | Document business justification, compensating controls, owner, approver, and expiry date |
| REQUIRE EXCEPTION | A vulnerable dependency must temporarily remain because no compatible fix is available | Require documented risk acceptance before release | Security and service owner approve; monitor for an available fix |

## Decision principles

- Severity alone is not enough: consider exploitability, exposure, affected component, and available fixes.
- Confirmed leaked secrets and failed artifact verification are blocking conditions.
- False positives must be validated and documented before suppression.
- Exceptions must be time-bound, approved by an authorized risk owner, and reviewed before expiry.
- Remediation SLAs should be defined by the organization according to severity and exposure.
- Preserve scan reports, commit IDs, build IDs, SBOMs, signatures, approvals, and remediation evidence for audits.
