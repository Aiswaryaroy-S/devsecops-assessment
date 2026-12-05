# Exercise 7 – AI Security Testing in CI/CD

## 1. Objective

Integrate AI security testing into the software delivery lifecycle to identify vulnerabilities before AI-enabled applications reach production.

The proposed workflow combines traditional DevSecOps controls with AI-specific security evaluations.

## 2. Proposed Pipeline Architecture

Developer
   |
   v
GitHub Pull Request
   |
   v
Source Code and Configuration Review
   |
   v
Traditional Security Scanning
   |
   +--> SAST
   +--> SCA
   +--> Secret Scanning
   +--> Container Scanning
   |
   v
AI Security Testing
   |
   +--> Promptfoo Evaluation
   +--> garak Vulnerability Scanning
   +--> PyRIT Red-Team Assessment
   |
   v
Security Results Evaluation
   |
   +--> Critical Findings: Block Release
   +--> High Findings: Review and Remediate
   +--> Accepted Findings: Document Exception
   |
   v
Build and Sign Approved Artefacts
   |
   v
Deployment Approval
   |
   v
Production Deployment
   |
   v
Runtime Monitoring and Incident Response

## 3. CI/CD Integration Strategy

### 3.1 Source Code Validation

- Validate application source code.
- Review changes to prompts and system instructions.
- Scan dependencies for known vulnerabilities.
- Detect exposed API keys and credentials.
- Validate configuration and infrastructure manifests.

### 3.2 AI Security Evaluation

Use Promptfoo to execute repeatable prompt and application security tests.

Recommended checks:
- Prompt injection resistance.
- Sensitive information disclosure.
- Unsafe output handling.
- Excessive tool permissions.
- Unexpected model behaviour.

Use garak for additional model vulnerability scanning against authorised endpoints.

Use PyRIT for scheduled, deeper red-team assessments and multi-turn testing.

### 3.3 Security Release Gates

| Finding severity | Recommended action |
|---|---|
| Critical | Block release and require remediation |
| High | Require security review and documented approval |
| Medium | Assign remediation owner and due date |
| Low | Track in the security backlog |
| Informational | Record for future review |

Severity should consider exploitability, application context, data sensitivity and business impact.

### 3.4 Artefact Security

- Generate an SBOM.
- Scan container images.
- Sign approved container images using Cosign.
- Verify image signatures before deployment.
- Use immutable image digests.
- Retain scan reports and build evidence.

## 4. Example GitHub Actions Workflow

The following is an illustrative workflow template. It requires an authorised test target, configured provider credentials and a valid Promptfoo configuration before execution.

It has not been executed or validated in this research exercise.

Example file: .github/workflows/ai-security.yml

```yaml
name: AI Security Testing

on:
  pull_request:
  workflow_dispatch:

permissions:
  contents: read

jobs:
  ai-security:
    runs-on: ubuntu-latest

    steps:
      - name: Checkout repository
        uses: actions/checkout@v4

      - name: Setup Node.js
        uses: actions/setup-node@v4
        with:
          node-version: '22'

      - name: Install Promptfoo
        run: npm install --global promptfoo

      - name: Run AI security evaluation
        env:
          OPENAI_API_KEY: ${{ secrets.OPENAI_API_KEY }}
        run: promptfoo eval -c promptfooconfig.yaml

      - name: Generate evaluation report
        if: always()
        run: promptfoo eval -c promptfooconfig.yaml --output ai-security-results.json
```

### Production Considerations

- Pin GitHub Actions to reviewed commit SHAs.
- Use protected environments and restricted secrets.
- Do not expose credentials to untrusted pull-request code.
- Use an isolated test target.
- Review third-party provider data handling.
- Upload reports using approved artifact-retention policies.
- Define explicit failure thresholds and security approvals.

## 5. Security Evidence and Reporting

Retain:
- Pipeline execution status.
- Tool versions and configuration.
- AI security test results.
- Vulnerability findings.
- Remediation records.
- Approval and exception records.
- Final deployment verification.

Reports should avoid storing unnecessary sensitive prompts, credentials or personal information.

## 6. Continuous Monitoring

After deployment:
- Monitor application authentication and authorisation events.
- Review AI tool execution and privileged actions.
- Detect suspicious prompt patterns.
- Monitor dependency and container vulnerabilities.
- Review model and configuration changes.
- Conduct periodic AI security reassessments.

## 7. Benefits

- Earlier detection of AI-specific vulnerabilities.
- Repeatable security testing.
- Better visibility into model and application risks.
- Consistent release security requirements.
- Improved auditability.
- Reduced likelihood of insecure AI application deployments.

## 8. Limitations

- Automated tools cannot detect every AI security vulnerability.
- Model behaviour may change across versions.
- Some tests require external inference services.
- False positives and false negatives are possible.
- Human security review remains necessary.
- CI/CD integration must protect secrets and test data.

## 9. Conclusion

Integrating AI security testing into CI/CD extends traditional DevSecOps practices to cover generative AI risks.

Combining automated evaluation, vulnerability scanning, red-team exercises, supply-chain security and runtime monitoring provides a layered approach to securing AI-enabled applications.

## 10. References

1. Promptfoo documentation: https://www.promptfoo.dev/docs/
2. Promptfoo red-team documentation: https://www.promptfoo.dev/docs/red-team/
3. Microsoft PyRIT: https://github.com/microsoft/PyRIT
4. NVIDIA garak: https://github.com/NVIDIA/garak
5. GitHub Actions documentation: https://docs.github.com/en/actions
6. OWASP GenAI Security Project: https://genai.owasp.org/
