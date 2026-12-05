# Exercise 7 – OWASP and MITRE ATLAS Threat Mapping

## 1. Introduction

This document maps five AI security threat scenarios to the OWASP Top 10 for LLM Applications 2025 and relevant MITRE ATLAS attack behaviours.

OWASP provides application-focused vulnerability categories, while MITRE ATLAS provides a knowledge base of adversarial tactics and techniques targeting AI systems.

The mapping is intended for security assessment and defensive planning. It is not a claim that every scenario has been experimentally validated.

## 2. OWASP LLM Top 10 Mapping

| Threat scenario | OWASP 2025 category | Identifier |
|---|---|---|
| Prompt Injection | Prompt Injection | LLM01 |
| Sensitive Information Disclosure | Sensitive Information Disclosure | LLM02 |
| Supply Chain Vulnerabilities | Supply Chain | LLM03 |
| Insecure Output Handling | Improper Output Handling | LLM05 |
| Excessive Agency | Excessive Agency | LLM06 |

## 3. MITRE ATLAS Mapping

### 3.1 Prompt Injection

Relevant adversarial behaviours:
- Direct prompt injection through user input.
- Indirect prompt injection through retrieved documents.
- Jailbreak attempts to bypass model restrictions.
- Attempts to extract system instructions.

Relevant ATLAS techniques:
- AML.T0051 – LLM Prompt Injection.
- AML.T0054 – LLM Jailbreak.
- AML.T0056 – Extract LLM System Prompt.
- AML.T0057 – LLM Data Leakage.

Defensive measures:
- Input and retrieved-content screening.
- Instruction separation.
- AI guardrails.
- Restricted tool permissions.
- Security event monitoring.

### 3.2 Sensitive Information Disclosure

Relevant adversarial behaviours:
- Attempts to extract confidential information.
- Unauthorised access to protected data.
- Exposure of sensitive information through model responses.

Defensive measures:
- Data minimisation.
- Role-based access control.
- Retrieval authorisation.
- Output filtering.
- Sensitive data redaction and monitoring.

### 3.3 Supply Chain Vulnerabilities

Relevant adversarial behaviours:
- Compromised third-party dependencies.
- Untrusted model artefacts.
- Malicious or tampered AI components.
- Risks involving external datasets and packages.

Defensive measures:
- Trusted model and package sources.
- Dependency and container scanning.
- SBOM generation.
- Artefact signing and verification.
- Version pinning and provenance validation.

### 3.4 Insecure Output Handling

Relevant adversarial behaviours:
- Manipulation of generated content.
- Unsafe downstream processing of model output.
- Attempts to exploit applications consuming untrusted AI-generated content.

Defensive measures:
- Output validation and sanitisation.
- Context-aware encoding.
- Parameterised database queries.
- Sandboxing.
- Application security testing.

### 3.5 Excessive Agency

Relevant adversarial behaviours:
- Misuse of connected tools.
- Unauthorised operations through AI agents.
- Abuse of excessive permissions.
- Unintended execution of high-impact actions.

Defensive measures:
- Least-privilege access.
- Tool allowlists.
- Human approval for sensitive actions.
- Execution limits.
- Audit logging and monitoring.

## 4. OWASP and MITRE Relationship

| Security area | OWASP focus | MITRE ATLAS focus | Defensive priority |
|---|---|---|---|
| Prompt Injection | LLM01 | Adversarial input manipulation | Input screening and guardrails |
| Information Disclosure | LLM02 | Data extraction and leakage behaviours | Access control and data protection |
| Supply Chain | LLM03 | AI component and supply-chain compromise | Provenance and dependency security |
| Output Handling | LLM05 | Adversarial use of model-generated content | Output validation |
| Excessive Agency | LLM06 | Misuse of AI tools and capabilities | Permission restrictions |

MITRE ATLAS behaviours are not always a one-to-one match with OWASP categories. The mapping should be reviewed against the current ATLAS knowledge base when developing a formal threat model.

## 5. Recommended Security Assessment Workflow

1. Identify the AI application, model, data sources and connected tools.
2. Identify relevant OWASP LLM vulnerability categories.
3. Review applicable MITRE ATLAS attack behaviours.
4. Define safe test cases using synthetic data.
5. Perform authorised testing in an isolated environment.
6. Record observations and supporting evidence.
7. Assign risk levels and remediation owners.
8. Retest after implementing security controls.

## 6. Research Limitations

- The mapping is based on documented threat categories and behaviours.
- No live adversarial testing against an AI model was performed.
- MITRE ATLAS techniques are not asserted for scenarios without sufficient evidence.
- OWASP categories and MITRE techniques evolve over time.
- Organisations should adapt the mapping to their application architecture and threat model.

## 7. References

1. OWASP GenAI Security Project – LLM Top 10 2025:
   https://genai.owasp.org/llm-top-10/

2. MITRE ATLAS:
   https://atlas.mitre.org/

3. MITRE ATLAS Knowledge Base:
   https://atlas.mitre.org/matrices/

4. Microsoft Security – Prompt Injection and MITRE ATLAS mapping:
   https://learn.microsoft.com/en-us/security/zero-trust/catalog-ai-attack-techniques/prompt-injection/

5. NIST AI Risk Management Framework:
   https://www.nist.gov/itl/ai-risk-management-framework
