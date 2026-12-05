# Exercise 7 – AI Security Tools Comparison

## 1. Introduction

This research compares three open-source tools used for testing the security and reliability of generative AI applications:

1. Microsoft PyRIT
2. NVIDIA garak
3. Promptfoo

The tools support different testing approaches. Tool selection depends on application architecture, test coverage, integration requirements and data privacy.

## 2. Tool Comparison

| Criteria | PyRIT | garak | Promptfoo |
|---|---|---|---|
| Developer | Microsoft AI Red Team | NVIDIA | Promptfoo |
| Licence | MIT | Apache 2.0 | MIT |
| Primary purpose | AI red teaming framework | LLM vulnerability scanner | LLM evaluation and red teaming |
| Main capabilities | Automated and multi-turn attacks, human-led testing, scoring | Probes, detectors, vulnerability scanning | Prompt testing, security plugins, red teaming, evaluations |
| Testing scope | Models and AI applications | Models and LLM-backed applications | Prompts, agents, RAG and AI applications |
| Automation | Yes | Yes | Yes |
| CI/CD integration | Possible through scripts and pipelines | CLI-based automation | Built-in CLI and CI/CD support |
| Reporting | Conversation records, scores and results | Scan reports and findings | Evaluation and red-team reports |

## 3. Individual Tool Analysis

### 3.1 Microsoft PyRIT

PyRIT stands for Python Risk Identification Tool for generative AI.

Capabilities:
- Automated AI red-team assessments.
- Single-turn and multi-turn attack strategies.
- Human-led testing through CoPyRIT.
- Custom targets, datasets, converters and scoring methods.
- Supports different model providers and custom endpoints.

Limitations:
- Requires configuration and understanding of attack strategies.
- Results need human review and interpretation.
- Testing records may contain sensitive prompts and model responses.
- Persistent memory storage requires suitable access controls.

Data considerations:
PyRIT supports in-memory, SQLite and Azure SQL storage. Test conversations and scores are stored in its memory system. Protect stored results and avoid using confidential production data in an unauthorised test environment.

### 3.2 NVIDIA garak

garak is a generative AI red-teaming and assessment kit.

Capabilities:
- Scans LLMs for unwanted behaviour.
- Uses probes to generate test inputs.
- Uses detectors to identify suspicious responses.
- Covers prompt injection, data leakage, jailbreaks and other weaknesses.
- Supports multiple model and API providers.

Limitations:
- Findings depend on available probes and detectors.
- False positives and false negatives are possible.
- Some application-specific business logic needs separate testing.
- Requires a reachable model or application endpoint.

Data considerations:
Prompts and responses may contain sensitive information. Review the configured model provider, endpoint and report storage before running scans.

### 3.3 Promptfoo

Promptfoo is an open-source CLI and library for evaluating and red-teaming LLM applications.

Capabilities:
- Tests prompts, models, agents and RAG applications.
- Supports automated red-team plugins.
- Evaluates outputs using configurable assertions.
- Supports multiple model providers.
- Integrates with CI/CD pipelines and GitHub Actions.

Limitations:
- Test quality depends on the configured target and attack-generation provider.
- Some security plugins and strategies require hosted inference.
- Custom assertions and scripts execute with the local user's permissions and must be treated as trusted code.
- Automated results require manual review.

Data considerations:
Target evaluation runs locally, but configured model providers receive the requests sent to them. Hosted generation, grading, sharing and cloud features may transmit test information externally. Review data flows and disable unnecessary telemetry or remote features where required.

## 4. Strengths and Limitations Summary

| Tool | Main strength | Main limitation |
|---|---|---|
| PyRIT | Flexible, extensible red-team workflows and multi-turn testing | More configuration and specialist knowledge |
| garak | Dedicated vulnerability scanning with a broad probe collection | Findings depend on probe and detector coverage |
| Promptfoo | Straightforward application testing and CI/CD integration | Some test-generation and grading workflows may use external services |

## 5. Recommendation

For a development team building an AI-enabled application:

- Use Promptfoo for repeatable application-level security tests in CI/CD.
- Use garak for focused vulnerability scanning against approved model endpoints.
- Use PyRIT for deeper red-team exercises, custom attack scenarios and multi-turn assessments.

These tools complement one another. They should not be treated as replacements for secure application design, access control, manual security reviews or runtime monitoring.

## 6. Safe Testing and Privacy Requirements

- Test only systems that the organisation owns or has explicitly authorised.
- Prefer a local or isolated test environment.
- Use synthetic prompts and non-sensitive test data.
- Never include production credentials, personal data or confidential customer information in test prompts.
- Use scoped API credentials and restrict their permissions.
- Protect reports, logs and stored conversations.
- Review external data transfers before enabling hosted test generation or grading.
- Record tool versions, configurations, test scope and limitations.

## 7. Research Status

This comparison is based on official project repositories and documentation.

No live PyRIT, garak or Promptfoo security scan has been performed as part of this research document.

## 8. References

1. PyRIT repository: https://github.com/microsoft/PyRIT
2. PyRIT documentation: https://microsoft.github.io/PyRIT/
3. garak repository: https://github.com/NVIDIA/garak
4. garak documentation: https://docs.garak.ai/
5. Promptfoo repository: https://github.com/promptfoo/promptfoo
6. Promptfoo documentation: https://www.promptfoo.dev/docs/
7. Promptfoo data handling: https://www.promptfoo.dev/docs/red-team/troubleshooting/data-handling/
8. Promptfoo security policy: https://github.com/promptfoo/promptfoo/blob/main/SECURITY.md
