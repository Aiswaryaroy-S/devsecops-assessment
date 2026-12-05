#!/usr/bin/env python3

import argparse
import json
import sys
from pathlib import Path

SEVERITY_ORDER = {
    "UNKNOWN": 0,
    "LOW": 1,
    "MEDIUM": 2,
    "HIGH": 3,
    "CRITICAL": 4,
}


def load_report(path):
    try:
        with path.open(encoding="utf-8") as file:
            report = json.load(file)
    except FileNotFoundError:
        raise ValueError(f"Input file not found: {path}")
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid JSON: {exc}")

    if not isinstance(report, dict):
        raise ValueError("Trivy report must contain a JSON object.")

    if not isinstance(report.get("Results", []), list):
        raise ValueError("Trivy report 'Results' must be a list.")

    return report


def collect_vulnerabilities(report):
    vulnerabilities = []

    for result in report.get("Results", []):
        if not isinstance(result, dict):
            continue

        for vulnerability in result.get("Vulnerabilities") or []:
            if isinstance(vulnerability, dict):
                vulnerabilities.append(vulnerability)

    return vulnerabilities


def build_summary(vulnerabilities, threshold, require_fix):
    counts = {severity: 0 for severity in SEVERITY_ORDER}

    for item in vulnerabilities:
        severity = str(item.get("Severity", "UNKNOWN")).upper()
        counts[severity] = counts.get(severity, 0) + 1

    threshold_value = SEVERITY_ORDER[threshold]

    gated = [
        item for item in vulnerabilities
        if SEVERITY_ORDER.get(
            str(item.get("Severity", "UNKNOWN")).upper(), 0
        ) >= threshold_value
        and (
            not require_fix
            or bool(item.get("FixedVersion"))
        )
    ]

    return counts, gated


def write_markdown(path, counts, vulnerabilities, gated, threshold):
    lines = [
        "# Trivy Vulnerability Scan Summary",
        "",
        f"- Total vulnerabilities: **{len(vulnerabilities)}**",
        f"- Gate threshold: **{threshold}**",
        f"- Gate-triggering findings: **{len(gated)}**",
        "",
        "## Severity Summary",
        "",
        "| Severity | Count |",
        "|---|---:|",
    ]

    for severity in ["CRITICAL", "HIGH", "MEDIUM", "LOW", "UNKNOWN"]:
        lines.append(f"| {severity} | {counts.get(severity, 0)} |")

    lines.extend([
        "",
        "## Gate Findings",
        "",
    ])

    if not gated:
        lines.append("No findings met the configured gate policy.")
    else:
        lines.extend([
            "| ID | Package | Severity | Fixed Version |",
            "|---|---|---|---|",
        ])

        for item in gated:
            lines.append(
                f"| {item.get('VulnerabilityID', 'N/A')} "
                f"| {item.get('PkgName', 'N/A')} "
                f"| {item.get('Severity', 'UNKNOWN')} "
                f"| {item.get('FixedVersion') or 'Not available'} |"
            )

    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(
        description="Summarise Trivy JSON and enforce a severity gate."
    )
    parser.add_argument("--input", required=True, help="Trivy JSON report")
    parser.add_argument(
        "--output",
        default="scan-summary.md",
        help="Markdown output path (default: scan-summary.md)",
    )
    parser.add_argument(
        "--fail-on",
        choices=list(SEVERITY_ORDER.keys()),
        default="CRITICAL",
        help="Minimum severity that triggers the gate",
    )
    parser.add_argument(
        "--require-fix",
        action="store_true",
        help="Only gate findings with an available FixedVersion",
    )

    args = parser.parse_args()

    try:
        report = load_report(Path(args.input))
        vulnerabilities = collect_vulnerabilities(report)

        counts, gated = build_summary(
            vulnerabilities,
            args.fail_on,
            args.require_fix,
        )

        write_markdown(
            Path(args.output),
            counts,
            vulnerabilities,
            gated,
            args.fail_on,
        )

    except (ValueError, OSError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    print(f"Total vulnerabilities: {len(vulnerabilities)}")
    print(f"Gate threshold: {args.fail_on}")
    print(f"Gate-triggering findings: {len(gated)}")
    print(f"Markdown report: {args.output}")

    if gated:
        print("RESULT: FAIL - security gate triggered")
        return 1

    print("RESULT: PASS - no findings met the gate policy")
    return 0


if __name__ == "__main__":
    sys.exit(main())
