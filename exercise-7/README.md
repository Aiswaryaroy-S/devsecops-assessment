# AI Security Assessment

## 1. Project Overview

This exercise explores security risks in AI-enabled applications and demonstrates how AI security testing can be integrated into DevSecOps workflows.

The documentation covers AI security testing tools, common threat scenarios, OWASP and MITRE ATLAS mappings, and CI/CD integration.

## 2. Tools Covered

- Promptfoo
- Microsoft PyRIT
- NVIDIA garak

## 3. Documentation

| File | Description |
|---|---|
| tool-comparison.md | Comparison of AI security testing tools |
| ai-threat-scenarios.md | Common AI security threats |
| owasp-mitre-mapping.md | OWASP and MITRE ATLAS mapping |
| ai-security-cicd.md | AI security integration into CI/CD |

## 4. Test Environment

- Operating System: Ubuntu Linux (WSL)
- Node.js: v22.22.2
- npm: 10.9.7
- Promptfoo: 0.127.0
- Python: 3.14.4

## 5. Test Execution

A local Promptfoo smoke test was executed using the Echo provider.

Configuration:

`promptfooconfig.yaml`

Command:

```bash
promptfoo eval -c exercise-7/promptfooconfig.yaml --output exercise-7/evidence/promptfoo-smoke-test.json
```

## 6. Test Results

- Total test cases: 1
- Passed: 1
- Failed: 0
- Errors: 0
- Result: Successful

The generated JSON evidence was validated using Python's JSON parser.

## 7. Evidence

- `evidence/promptfoo-smoke-test.json` – Promptfoo smoke-test output.

## 8. Limitations

The Echo provider returns the prompt content rather than generating responses from a real AI model.

Therefore, this smoke test validates Promptfoo configuration execution and report generation only. It does not demonstrate actual LLM security testing, prompt-injection detection, or model vulnerability assessment.

No live PyRIT or garak scans were performed.

## 9. Conclusion

This exercise documents AI security risks and demonstrates a basic Promptfoo evaluation workflow.

Further testing with a real AI model and dedicated adversarial test cases is required for a complete AI security assessment.
