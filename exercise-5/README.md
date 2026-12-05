# Exercise 5 – Kubernetes Security Assessment

## 1. Lab Environment

- Kubernetes distribution: kind
- Context: kind-assessment
- kubectl client: v1.36.1
- Kubernetes server: v1.34.0
- Node: assessment-control-plane
- Node status: Ready
- Dedicated namespace: security-assessment
- Container runtime: kind-managed container runtime

Note: The kubectl client is two minor versions newer than the API server.
Use a kubectl v1.34.x client for version-aligned validation.

## 2. Insecure Manifest – Security Review

The supplied insecure manifest is treated as code-review input only.
It must not be deployed to the cluster.

| Finding | Risk | Priority | Recommended control |
|---|---|---|---|
| hostNetwork: true | Pod shares the host network namespace and may expose host-level services | Blocker | Remove host networking |
| Privileged container | Container can gain extensive host-level capabilities | Blocker | Set privileged: false |
| runAsUser: 0 | Process runs as root inside the container | High | Run as a non-root UID |
| hostPath mount of / | Exposes host filesystem to the container | Blocker | Remove hostPath; use scoped volumes |
| Default service account | Workload may inherit unnecessary API identity and permissions | High | Use a dedicated service account with least privilege |
| Hardcoded DEMO_PASSWORD | Credentials may leak through manifests and source control | High | Use an external secret manager or Kubernetes Secret |
| nginx:latest | Mutable tag makes image contents unpredictable | High | Pin a reviewed version or image digest |
| Missing resource requests and limits | Workload may consume excessive cluster resources | Medium | Define CPU and memory requests and limits |
| Missing container hardening | Unnecessary privilege and writable filesystem increase attack surface | High | Drop capabilities, enable seccomp, read-only root filesystem where compatible |

## 3. Deployment Safety

- The insecure baseline is not deployed.
- Security testing is performed in the dedicated security-assessment namespace.
- Existing workloads in the default namespace are left untouched.

## 4. Hardened Kubernetes Deployment

Implemented in `manifests/hardened-nginx.yaml`.

Security controls:
- Dedicated namespace: security-assessment
- Dedicated ServiceAccount: secure-nginx
- ServiceAccount token automount disabled
- No unnecessary Role or RoleBinding permissions granted
- Non-root execution using UID/GID 101
- Privileged mode disabled
- Privilege escalation disabled
- All Linux capabilities dropped
- RuntimeDefault seccomp profile
- Read-only root filesystem
- Writable temporary directories provided through emptyDir volumes
- CPU and memory requests and limits configured
- NGINX unprivileged image pinned by SHA-256 digest
- No hostNetwork or hostPath access

The digest-pinned Deployment was applied successfully.
The rollout completed successfully, and the configured image digest
matched the running container imageID.

## 5. NetworkPolicy

Implemented in `manifests/network-policy.yaml`.

The policy selects secure-nginx Pods and restricts ingress to
TCP port 8080 from Pods in the security-assessment namespace.
Egress is denied by the policy.

Important limitation:
The kind cluster uses kindnet. NetworkPolicy enforcement is not
provided by this CNI configuration. The policy was accepted by
the Kubernetes API, but effective traffic enforcement was not verified.

For production, use a NetworkPolicy-capable CNI such as
Calico or Cilium and validate allowed and denied traffic paths.

## 6. Trivy Kubernetes Manifest Scan

Evidence: `evidence/trivy-config.txt`

The hardened manifest was scanned using Trivy configuration scanning.

Results:
- Total checks: 98
- Passed: 95
- Failed: 3
- Severity: 1 MEDIUM and 2 LOW
- No HIGH or CRITICAL findings reported

Findings:
- UID 101 and GID 101 are below Trivy's recommended value of 10000.
  The workload nevertheless runs as non-root, as confirmed by its
  Kubernetes security context.
- The scanner reported a registry trust finding for the image.

These findings were retained and documented rather than hidden.
The image digest is pinned, but digest pinning alone does not prove
publisher authenticity or image safety.

## 7. Kyverno Admission Policy

Policy: `manifests/kyverno-security-policy.yaml`

A Kyverno ValidatingPolicy requires:
- Pod-level runAsNonRoot to be true
- Containers not to run in privileged mode
- Init containers not to run in privileged mode

Evidence: `evidence/kyverno-validation.txt`

Validation results:
- Compliant non-root Pod: ALLOWED
- Privileged root Pod: DENIED by the Kyverno admission webhook

Both tests used server-side dry-run. Neither test Pod was deployed.

Policy scope:
The policy applies to Pod CREATE and UPDATE requests in the
security-assessment namespace. It does not constitute a complete
Kubernetes security policy for every resource or container type.

## 8. kube-bench Assessment

Evidence: `evidence/kube-bench-assessment.txt`

kube-bench was not executed. This is a single-node kind cluster
inside Docker, so host-level CIS checks would not reliably represent
a production Kubernetes node.

For production, run a version-compatible kube-bench assessment
on representative control-plane and worker nodes, review exceptions,
and track remediation.

## 9. Secrets and Image Supply Chain

No application password or other application secret is embedded
in the hardened manifest.

For production:
- Store application secrets in an approved secret manager such as OpenBao.
- Use short-lived credentials where supported.
- Restrict secret access through least-privilege policies.
- Avoid committing secrets to source control or container images.

Recommended image admission flow:
1. Build and scan the container image in CI.
2. Generate an SBOM and provenance where supported.
3. Sign the approved image using Cosign.
4. Configure Kyverno image verification admission policy to verify
   the signature against a trusted public key or approved keyless identity.
5. Reject unsigned images or images signed by untrusted identities.
6. Retain verification and admission audit evidence.

Cosign verification at admission was documented as a production design;
it was not configured or tested in this local Exercise 5 cluster.

## 10. Production Improvements

- Use a NetworkPolicy-capable CNI and test actual network isolation.
- Enforce Pod Security Standards at namespace level.
- Expand admission policies to cover additional workload and security controls.
- Verify image signatures and provenance at admission.
- Integrate vulnerability and secret scanning into CI/CD.
- Use centrally managed secrets and short-lived credentials.
- Run CIS benchmark assessments on representative production nodes.
- Monitor runtime activity, audit events, policy violations and configuration drift.

## 11. Exercise Completion Summary

Implemented and validated:
- Hardened Kubernetes Deployment
- Non-root and least-privilege workload configuration
- Digest-pinned container image
- NetworkPolicy resource
- Trivy configuration scan
- Kyverno admission allow/deny tests

Documented limitations:
- NetworkPolicy enforcement not verified with kindnet
- kube-bench not executed
- Cosign admission verification not implemented in this cluster
