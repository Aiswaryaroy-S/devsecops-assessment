# Exercise 6 – Secure AI-Enabled Kubernetes Platform Architecture

## 1. Executive Summary

This architecture proposes a secure AI-enabled Kubernetes platform for deploying containerised applications across multiple environments and jurisdictions.

It follows defence-in-depth principles across development, CI/CD, container registries, Kubernetes admission, runtime monitoring and incident response.

Key objectives:
- Prevent vulnerable or untrusted workloads from reaching production.
- Protect secrets, signing identities and sensitive data.
- Apply least privilege to developers, pipelines and workloads.
- Protect AI applications against prompt injection and data leakage.
- Maintain auditable security evidence for ISO 27001, ISO 42001 and SOC 2.

## 2. Proposed Architecture

The platform uses security checks at every stage, from source-code changes to production runtime.

1. Developers submit code through pull requests.
2. CI runs static analysis, dependency, secret and infrastructure scans.
3. Approved builds are containerised and scanned.
4. SBOM and provenance evidence are generated.
5. Cosign signs approved images.
6. Kyverno admission policies validate workload security and image trust before deployment.
7. OpenBao provides secrets and PKI services.
8. Runtime monitoring sends security events to central logging and incident response systems.
9. AI applications undergo additional security testing before release.

### Architecture Diagram
See [architecture diagram](architecture-diagram.md) for the trust-boundary Mermaid diagram.

Developer
  |
  v
Git Repository and Pull Request
  |
  v
CI Security Pipeline
  |
  +--> SAST, SCA, Secret and IaC Scanning
  |
  v
Build Container Image
  |
  v
Image Scanning and SBOM Generation
  |
  v
Cosign Image Signing
  |
  v
Trusted Container Registry
  |
  v
Kubernetes Admission Control
  |
  v
Kyverno Policy and Signature Verification
  |
  v
Production Kubernetes Workloads
  |
  v
Runtime Monitoring --> SIEM --> Incident Response

OpenBao --> Secrets, Certificates and Dynamic Credentials

AI Applications --> AI Security Testing --> Kubernetes
AI Security Events ---------------------------> SIEM

## 3. Security Controls Across the Lifecycle

### Source Code and CI/CD
- Enforce pull-request reviews and branch protection.
- Run SAST to identify insecure coding patterns.
- Run SCA to identify vulnerable third-party dependencies.
- Scan repositories for accidentally committed secrets.
- Scan infrastructure and Kubernetes manifests before deployment.
- Fail builds for critical security findings according to defined risk thresholds.

### Container Supply Chain
- Use trusted and minimal base images.
- Pin production images by immutable digest.
- Scan images for operating-system and application vulnerabilities.
- Generate an SBOM for dependency visibility.
- Sign images using Cosign.
- Verify image signatures and trusted identities before deployment.

### Kubernetes Admission and Runtime
- Enforce non-root execution and prohibit privileged containers.
- Disable unnecessary service-account token mounting.
- Apply least-privilege RBAC.
- Configure resource requests and limits.
- Use seccomp, read-only filesystems and dropped Linux capabilities.
- Apply NetworkPolicies with a CNI that enforces them.
- Monitor workload activity and collect audit logs.

## 4. Secrets, Identity and Trust Boundaries

OpenBao acts as the central secrets and PKI management service.

### Secrets Management
- Store application credentials outside source code and container images.
- Issue dynamic database credentials with short TTLs.
- Revoke credentials when no longer required.
- Rotate static credentials where dynamic credentials are not supported.
- Restrict secret access using role-based policies.
- Avoid exposing secrets in logs, command output and CI artifacts.

### Identity and Access
- Use separate identities for developers, CI pipelines and workloads.
- Apply least privilege to every identity.
- Prefer short-lived credentials over long-lived access keys.
- Use workload identity where supported.
- Audit secret access and privileged operations.

### Trust Boundaries

| Boundary | Security requirement |
|---|---|
| Developer to Git | Authentication, branch protection and code review |
| Git to CI | Restricted pipeline permissions and protected secrets |
| CI to Registry | Authenticated image push and signing |
| Registry to Kubernetes | Image provenance and signature verification |
| Workload to OpenBao | Authenticated, policy-controlled secret access |
| Kubernetes to SIEM | Protected and auditable security-event forwarding |

## 5. AI Application Security

AI-enabled applications introduce additional risks beyond traditional application security.

| Threat | Risk | Recommended control |
|---|---|---|
| Prompt injection | Malicious instructions manipulate model behaviour | Input screening, instruction separation and adversarial testing |
| Sensitive data leakage | Personal or confidential data appears in model output | Data minimisation, access controls and output filtering |
| Unsafe tool execution | Model invokes tools or APIs with excessive permissions | Allowlisted tools, least privilege and human approval for high-impact actions |
| Insecure output handling | Model output is treated as trusted input | Validate and sanitise outputs before execution or rendering |
| Model and dependency risks | Compromised or vulnerable models and libraries | Trusted sources, version pinning, scanning and provenance checks |
| Excessive agency | AI performs unintended high-impact actions | Restricted permissions, rate limits and human oversight |

### AI Security Testing
- Test direct and indirect prompt-injection scenarios.
- Check whether sensitive data can be extracted through prompts.
- Validate model output before passing it to downstream systems.
- Test tool permissions and restrict access to approved operations.
- Record security test results and track remediation.
- Re-test after model, prompt, dependency or configuration changes.

AI systems should use the same secure CI/CD and Kubernetes controls as other applications, with additional AI-specific testing and monitoring.

## 6. Logging, Compliance and Incident Response

### Centralised Logging
Collect security-relevant events from:
- CI/CD pipeline security scans and deployment approvals.
- Container registry image scans and signature verification.
- Kubernetes API audit logs and admission decisions.
- Application authentication and authorisation events.
- OpenBao secret access, certificate issuance and lease revocation.
- AI application prompts, tool activity and security alerts, with sensitive data redacted.

Forward relevant events to a central SIEM platform. Apply access controls, retention policies, time synchronisation and tamper protection.

### Compliance Considerations
- ISO 27001: Information security risk management, access control and operational security.
- ISO 42001: AI management, risk assessment, transparency and lifecycle governance.
- SOC 2: Security, availability, confidentiality and monitoring controls.
- Multiple jurisdictions: Review applicable privacy, data residency, retention and cross-border transfer requirements before deployment.

### Incident Response
1. Detect suspicious activity through alerts and monitoring.
2. Triage the event and determine its scope and impact.
3. Contain affected workloads, identities or credentials.
4. Revoke exposed secrets and rotate affected credentials.
5. Preserve logs and investigation evidence.
6. Remediate the root cause and validate the fix.
7. Restore services safely and document lessons learned.

## 7. Preventive, Detective and Corrective Controls

| Control type | Examples | Purpose |
|---|---|---|
| Preventive | Branch protection, SAST, dependency scanning, secret scanning, admission policies, RBAC and NetworkPolicies | Reduce the chance of security incidents |
| Detective | Runtime monitoring, Kubernetes audit logs, SIEM alerts, vulnerability reports and AI security monitoring | Identify suspicious activity and policy violations |
| Corrective | Patch vulnerable images, revoke credentials, isolate workloads, restore from trusted backups and update policies | Contain incidents and prevent recurrence |

Security controls should be continuously reviewed and tested. Critical findings should block production releases unless an authorised exception is documented with an owner and expiry date.

## 8. First 90-Day Implementation Plan

| Timeline | Priority activities | Expected outcome |
|---|---|---|
| Days 1–30 | Review architecture, identify critical assets, define security policies, enable SAST/SCA/secret scanning and establish vulnerability ownership | Security baseline and visibility |
| Days 31–60 | Introduce image scanning, SBOM generation, Cosign signing, OpenBao integration, Kubernetes hardening and Kyverno admission policies | Secure build and deployment controls |
| Days 61–90 | Integrate runtime monitoring and SIEM, conduct AI security testing, validate incident response and review compliance evidence | Improved detection, response and governance |

### Success Measures
- All production repositories have automated security checks.
- Production images are scanned and have traceable SBOMs.
- Production deployments use approved image digests and signature verification.
- Workloads follow non-root and least-privilege policies.
- Application secrets are centrally managed and auditable.
- Critical security alerts have assigned owners and response procedures.
- AI applications undergo documented security testing before release.

## 9. Key Design Decisions and Limitations

### Key Design Decisions
- Use shift-left security to identify issues before deployment.
- Use OpenBao for centralised secrets and PKI management.
- Use SBOMs and Cosign signatures to improve software supply-chain trust.
- Use Kyverno to enforce Kubernetes admission policies.
- Use least privilege and defence-in-depth across identities and workloads.
- Add AI-specific security testing to the standard application lifecycle.
- Centralise security logs to support monitoring, auditing and incident response.

### Limitations and Production Considerations
- This document describes a proposed architecture, not a fully deployed enterprise platform.
- Local Kubernetes and kind environments do not represent all production control-plane and network-security capabilities.
- NetworkPolicy enforcement depends on the selected CNI plugin.
- Image-signature admission verification requires trusted identity and key-management configuration.
- AI security testing reduces risk but cannot guarantee that all prompt-injection or data-leakage scenarios are prevented.
- Compliance requires organisational processes, evidence and independent assessment, not tools alone.
- Production deployment requires threat modelling, capacity planning, disaster recovery and jurisdiction-specific legal review.

## Conclusion

The proposed architecture combines DevSecOps automation, secrets management, Kubernetes policy enforcement, software supply-chain security, AI risk controls and centralised monitoring. It provides a practical foundation for building and operating secure AI-enabled applications while keeping production controls auditable and continuously improvable.
