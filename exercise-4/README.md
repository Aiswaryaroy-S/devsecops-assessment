# Exercise 4 – MITRE Caldera Research and Safe Emulation

## 1. Objective

MITRE Caldera is an adversary-emulation platform based on the MITRE ATT&CK framework. It helps security teams conduct controlled simulations, validate endpoint detections, and improve incident-response processes.

For this assessment, the proposed activity is restricted to benign system discovery in an isolated lab. No credential access, persistence, lateral movement, evasion, destructive actions, or exfiltration will be performed.

## 2. Caldera Architecture and Components

- **Core server:** Hosts the Caldera application, REST API, web interface, operation management, and communication services.
- **Plugins:** Extend the core platform with additional agents, abilities, adversary profiles, planners, and user-interface functionality.
- **Agents:** Lightweight endpoint programs that periodically communicate with the Caldera server and receive authorised operation instructions. Sandcat is a commonly used agent.
- **Abilities:** Individual implementations of ATT&CK techniques. An ability defines its command, supported platform, executor, and optional parser or requirements.
- **Adversary profiles:** Collections of abilities representing a selected set of tactics, techniques, and procedures.
- **Operations:** Execute selected adversary-profile abilities against a chosen group of agents.
- **Planners:** Determine the order in which abilities are considered or executed. Examples include atomic, batch, and buckets.
- **Facts:** Information about a target system, such as its hostname or operating system. Parsers can extract facts from ability output and make them available to later operation steps.

### High-level workflow

1. Start the Caldera core server and enable the required plugins.
2. Connect a disposable lab endpoint using a suitable agent.
3. Select or create benign discovery abilities.
4. Group the abilities into a restricted discovery-only adversary profile.
5. Start an operation against only the authorised lab agent.
6. Review the operation chain, command output, and endpoint telemetry.
7. Stop the agent and clean up the lab.

## 3. Three Benign Discovery Abilities

The following are planned ability behaviours. Their availability and platform-specific executor configuration must be checked in the installed Caldera/Stockpile version before any live execution.

| Planned behaviour | Example Linux command | ATT&CK mapping | Expected detection telemetry |
|---|---|---|---|
| Identify current user | `whoami` or `id` | T1033 – System Owner/User Discovery | Process creation, command-line audit event, username output |
| Identify host and OS | `hostname` and `uname -a` | T1082 – System Information Discovery | Process creation, shell execution, hostname and OS output |
| List running processes | `ps` | T1057 – Process Discovery | Process creation, command-line audit event, process-list output |

These commands are read-only discovery examples. They are not evidence of a completed Caldera operation.

## 4. Detection and Blue-Team Value

An emulation exercise can help defenders:

- Validate whether endpoint monitoring records the relevant process executions.
- Check whether command-line and parent-process information is available.
- Create detection rules for unusual discovery commands and suspicious execution contexts.
- Measure alert quality and reduce false positives.
- Verify that security analysts can investigate and document the activity.
- Identify gaps in logging, endpoint coverage, and incident-response procedures.

A discovery command alone is not proof of malicious activity. Detection should consider parent process, user context, execution source, timing, and surrounding behaviour.

## 5. Deception-Security Use Cases

Discovery activity can also help validate defensive deception controls. For example, a blue team can monitor access to approved decoy host information or synthetic decoy assets and generate alerts when unexpected discovery activity interacts with them.

Deception controls must not expose real credentials or sensitive production information.

## 6. Lab Isolation and Cleanup

### Isolation controls

- Use a disposable local VM or endpoint dedicated to this exercise.
- Keep the Caldera server and agent on an isolated host-only or private lab network.
- Do not expose the Caldera management interface or agent communication endpoint to the public internet.
- Use synthetic lab data and non-production accounts.
- Restrict the operation to the explicitly authorised endpoint.
- Review every selected ability before execution.
- Do not enable unrelated adversary abilities or unrestricted agent bootstrap actions.

### Cleanup

- Stop the operation and terminate the lab agent.
- Remove the agent from the Caldera server.
- Stop the Caldera server and disposable endpoint.
- Remove temporary agent files and lab containers or VM snapshots when no longer required.
- Retain only sanitised evidence such as operation results and detection logs.
- Confirm that no lab credentials or private data are included in the submission.

## 7. Execution Status and Limitations

**Status: Research and operation plan prepared. Live Caldera execution has not been performed.**

The assessment permits a researched operation plan instead of a live demonstration. Before a live run, I would validate the Caldera version, plugin availability, agent compatibility, ability definitions, and network isolation.

The proposed validation would confirm that the three discovery behaviours execute only on the disposable endpoint and that the expected endpoint telemetry is collected.

## 8. References

- MITRE Caldera documentation: https://caldera.readthedocs.io/en/stable/
- Caldera terminology: https://caldera.readthedocs.io/en/stable/Learning-the-terminology.html
- Caldera basic usage: https://caldera.readthedocs.io/en/stable/Basic-Usage.html
- MITRE ATT&CK T1033: https://attack.mitre.org/techniques/T1033/
- MITRE ATT&CK T1082: https://attack.mitre.org/techniques/T1082/
- MITRE ATT&CK T1057: https://attack.mitre.org/techniques/T1057/
