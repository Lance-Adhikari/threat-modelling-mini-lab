"""Interactive Threat Modelling Mini Lab.

This beginner-friendly command-line application loads a system model and
STRIDE-inspired discussion cards from JSON files.

It allows the user to:

1. Select a system.
2. Review its assets and trust boundaries.
3. Identify relevant threats.
4. Calculate risk scores.
5. Generate security requirements.
6. Export a Markdown threat-model report.
"""

from __future__ import annotations

import json
import random
from datetime import datetime
from pathlib import Path
from typing import Any


# Find the folder containing this Python file.
BASE_DIR = Path(__file__).resolve().parent

# Define the locations of the project files.
SYSTEMS_FILE = BASE_DIR / "data" / "systems.json"
CARDS_FILE = BASE_DIR / "data" / "threat_cards.json"
REPORTS_DIR = BASE_DIR / "reports"


def load_json(path: Path) -> dict[str, Any]:
    """Load a JSON file and return its contents."""

    try:
        with path.open("r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError as error:
        raise SystemExit(f"Missing required file: {path}") from error

    except json.JSONDecodeError as error:
        raise SystemExit(
            f"Invalid JSON in {path.name} at line {error.lineno}, "
            f"column {error.colno}: {error.msg}"
        ) from error


def choose_system(systems: list[dict[str, Any]]) -> dict[str, Any]:
    """Display available systems and return the selected system."""

    if not systems:
        raise SystemExit("No systems were found in data/systems.json.")

    print("\nChoose a system to threat-model:")

    for index, system in enumerate(systems, start=1):
        print(f"{index}. {system['name']}")

    while True:
        answer = input("\nEnter the system number: ").strip()

        if answer.isdigit():
            selection = int(answer)

            if 1 <= selection <= len(systems):
                return systems[selection - 1]

        print(f"Please enter a number from 1 to {len(systems)}.")


def display_system(system: dict[str, Any]) -> None:
    """Display the selected system's important information."""

    print("\n" + "=" * 60)
    print(system["name"].upper())
    print("=" * 60)

    print(system["description"])

    print("\nActors:")

    for actor in system["actors"]:
        print(f"  - {actor}")

    print("\nComponents:")

    for component in system["components"]:
        print(
            f"  - {component['name']}: "
            f"{component['description']}"
        )

    print("\nAssets:")

    for asset in system["assets"]:
        print(
            f"  - {asset['name']} "
            f"({asset['importance']})"
        )

    print("\nTrust boundaries:")

    for boundary in system["trust_boundaries"]:
        print(
            f"  - {boundary['name']}: "
            f"{boundary['description']}"
        )


def ask_yes_no(prompt: str) -> bool:
    """Ask a yes-or-no question."""

    while True:
        answer = input(f"{prompt} [y/n]: ").strip().lower()

        if answer in {"y", "yes"}:
            return True

        if answer in {"n", "no"}:
            return False

        print("Please enter y or n.")


def ask_rating(label: str) -> int:
    """Ask the user for a rating from 1 to 3."""

    while True:
        answer = input(
            f"{label} (1=Low, 2=Medium, 3=High): "
        ).strip()

        if answer in {"1", "2", "3"}:
            return int(answer)

        print("Please enter 1, 2, or 3.")


def calculate_risk_level(score: int) -> str:
    """Convert a risk score into Low, Medium, or High."""

    if score <= 2:
        return "Low"

    if score <= 4:
        return "Medium"

    return "High"


def run_card_review(
    cards: list[dict[str, str]]
) -> list[dict[str, Any]]:
    """Present threat cards and record relevant findings."""

    if not cards:
        print("\nNo threat cards were found.")
        return []

    # Copy and shuffle the list so the original data is unchanged.
    shuffled_cards = cards[:]
    random.shuffle(shuffled_cards)

    findings: list[dict[str, Any]] = []

    print("\n" + "=" * 60)
    print("STRIDE THREAT-CARD REVIEW")
    print("=" * 60)

    for card in shuffled_cards:
        print("\n" + "-" * 60)
        print(f"Card {card['id']} | {card['category']}")
        print(f"Question: {card['question']}")
        print(f"Example: {card['example']}")

        relevant = ask_yes_no(
            "Is this threat relevant to the system?"
        )

        if not relevant:
            continue

        likelihood = ask_rating("Likelihood")
        impact = ask_rating("Impact")

        risk_score = likelihood * impact
        risk_level = calculate_risk_level(risk_score)

        finding = {
            **card,
            "likelihood": likelihood,
            "impact": impact,
            "risk_score": risk_score,
            "risk_level": risk_level
        }

        findings.append(finding)

        print(f"\nRisk score: {risk_score}")
        print(f"Risk level: {risk_level}")
        print(f"Suggested mitigation: {card['mitigation']}")
        print(
            "Security requirement: "
            f"{card['security_requirement']}"
        )

        continue_review = ask_yes_no(
            "Continue to another card?"
        )

        if not continue_review:
            break

    return findings


def create_markdown_list(items: list[str]) -> str:
    """Convert a list of strings into a Markdown bullet list."""

    return "\n".join(f"- {item}" for item in items)


def generate_report(
    system: dict[str, Any],
    findings: list[dict[str, Any]]
) -> Path:
    """Generate a Markdown threat-model report."""

    REPORTS_DIR.mkdir(parents=True, exist_ok=True)

    report_path = (
        REPORTS_DIR
        / f"{system['id']}-threat-model.md"
    )

    generated_at = datetime.now().astimezone().strftime(
        "%Y-%m-%d %H:%M %Z"
    )

    components = "\n".join(
        f"- **{component['name']}:** "
        f"{component['description']}"
        for component in system["components"]
    )

    data_flows = "\n".join(
        f"- **{flow['from']} → {flow['to']}:** "
        f"{flow['data']}"
        for flow in system["data_flows"]
    )

    assets = "\n".join(
        f"- **{asset['name']}** — "
        f"{asset['importance']}"
        for asset in system["assets"]
    )

    trust_boundaries = "\n".join(
        f"- **{boundary['name']}:** "
        f"{boundary['description']}"
        for boundary in system["trust_boundaries"]
    )

    if findings:
        threat_rows = "\n".join(
            f"| {finding['id']} "
            f"| {finding['category']} "
            f"| {finding['example']} "
            f"| {finding['likelihood']} "
            f"| {finding['impact']} "
            f"| {finding['risk_score']} "
            f"| {finding['risk_level']} |"
            for finding in findings
        )

        card_discussions = "\n\n".join(
            "\n".join(
                [
                    (
                        f"### {finding['id']} — "
                        f"{finding['category']}"
                    ),
                    (
                        "**Discussion question:** "
                        f"{finding['question']}"
                    ),
                    "",
                    (
                        "**Threat example:** "
                        f"{finding['example']}"
                    ),
                    "",
                    (
                        "**Mitigation:** "
                        f"{finding['mitigation']}"
                    )
                ]
            )
            for finding in findings
        )

        security_requirements = "\n".join(
            (
                f"- **SR-{index:03d}:** "
                f"{finding['security_requirement']}"
            )
            for index, finding in enumerate(
                findings,
                start=1
            )
        )

    else:
        threat_rows = (
            "| — | — | No relevant threats recorded "
            "| — | — | — | — |"
        )

        card_discussions = (
            "No EoP-style card findings were recorded."
        )

        security_requirements = (
            "No security requirements were generated."
        )

    report = f"""# {system['name']} Threat Model

**Generated:** {generated_at}

## 1. System Overview

{system['description']}

### Actors

{create_markdown_list(system['actors'])}

## 2. Components

{components}

## 3. Data Flows

{data_flows}

## 4. Assets

{assets}

## 5. Trust Boundaries

{trust_boundaries}

## 6. STRIDE Threat Analysis

| Card | STRIDE category | Threat example | Likelihood | Impact | Score | Level |
|---|---|---|---:|---:|---:|---|
{threat_rows}

## 7. EoP-Style Card Discussion

{card_discussions}

## 8. Security Requirements

{security_requirements}

## 9. Risk Method

- Likelihood: 1 = Low, 2 = Medium, 3 = High
- Impact: 1 = Low, 2 = Medium, 3 = High
- Risk score = Likelihood × Impact
- Scores 1–2 are Low
- Scores 3–4 are Medium
- Scores 6–9 are High

## 10. Lessons Learned

STRIDE helped identify different categories of threats.

The discussion cards helped examine individual attack scenarios.

Risk scoring helped prioritize the findings.

The security requirements converted threats into actions that developers can implement and test.
"""

    report_path.write_text(
        report,
        encoding="utf-8"
    )

    return report_path


def main() -> None:
    """Run the complete threat-modelling workflow."""

    print("=" * 60)
    print("THREAT MODELLING MINI LAB")
    print("=" * 60)

    print(
        "Identify threats, rate risks, and create "
        "security requirements."
    )

    systems_data = load_json(SYSTEMS_FILE)
    cards_data = load_json(CARDS_FILE)

    systems = systems_data.get("systems", [])
    cards = cards_data.get("cards", [])

    selected_system = choose_system(systems)

    display_system(selected_system)

    input(
        "\nPress Enter to begin the threat-card review..."
    )

    findings = run_card_review(cards)

    report_path = generate_report(
        selected_system,
        findings
    )

    print("\n" + "=" * 60)
    print("LAB COMPLETE")
    print("=" * 60)

    print(f"Relevant threats recorded: {len(findings)}")

    print(
        "Report created: "
        f"{report_path.relative_to(BASE_DIR)}"
    )


if __name__ == "__main__":
    main()