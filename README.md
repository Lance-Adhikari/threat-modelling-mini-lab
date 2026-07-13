# Threat Modelling Mini Lab

A beginner-friendly Python command-line application that demonstrates a complete threat-modelling workflow.

The project shows how a security team can move from identifying threats to creating clear and testable security requirements.

## Project Goal

The application guides the user through this workflow:

```text
Choose a system
      ↓
Review components and data flows
      ↓
Identify assets and trust boundaries
      ↓
Find threats using STRIDE
      ↓
Discuss threats using EoP-style cards
      ↓
Calculate risk scores
      ↓
Create Cornucopia-style security requirements
      ↓
Generate a Markdown report
```

## Concepts Demonstrated

### STRIDE

STRIDE is used to organize threats into six categories:

| Letter | Category | Security question |
|---|---|---|
| S | Spoofing | Can someone pretend to be another user? |
| T | Tampering | Can someone change data without permission? |
| R | Repudiation | Can someone deny performing an action? |
| I | Information Disclosure | Can confidential information be exposed? |
| D | Denial of Service | Can someone make the system unavailable? |
| E | Elevation of Privilege | Can someone gain unauthorized permissions? |

### EoP-Style Discussion Cards

The program presents original security discussion cards.

Each card includes:

- A STRIDE category
- A security question
- An attack example
- A suggested mitigation
- A security requirement

These cards are inspired by discussion-based threat-modelling exercises. They do not reproduce an official card deck.

### Cornucopia-Style Requirements

The program converts identified threats into security requirements.

Example:

```text
Threat:
A user changes a role cookie from user to admin.

Mitigation:
Use server-side role verification.

Security requirement:
The system must verify server-side role information before every administrator action.
```

## Risk Rating

Each relevant threat receives two ratings:

```text
Likelihood:
1 = Low
2 = Medium
3 = High

Impact:
1 = Low
2 = Medium
3 = High
```

The application calculates:

```text
Risk Score = Likelihood × Impact
```

| Score | Risk level |
|---:|---|
| 1–2 | Low |
| 3–4 | Medium |
| 6–9 | High |

## First System Model

The first included system is a basic login system.

### Components

- User browser
- Login page
- Web application
- User database
- Session manager

### Assets

- User passwords
- Session cookies
- Personal information
- Database records
- Administrator privileges
- Authentication logs

### Trust Boundaries

- Browser to web server
- Web application to database
- Anonymous user to authenticated user
- Normal user to administrator functions

## Project Structure

```text
threat-modelling-mini-lab/
│
├── data/
│   ├── systems.json
│   └── threat_cards.json
│
├── examples/
│   └── login-system-threat-model.md
│
├── reports/
│   └── .gitkeep
│
├── .gitignore
├── main.py
├── README.md
└── requirements.txt
```

## How to Run the Project

Make sure Python 3.10 or newer is installed.

Open a terminal inside the project folder and run:

```bash
python main.py
```

On some Windows computers, use:

```bash
py main.py
```

The application will ask you to:

1. Select a system.
2. Review the system's assets and trust boundaries.
3. Examine randomly ordered STRIDE cards.
4. Decide whether each threat applies.
5. Rate likelihood and impact.
6. Review suggested mitigations.
7. Generate a Markdown report.

## Example Interaction

```text
============================================================
THREAT MODELLING MINI LAB
============================================================
Identify threats, rate risks, and create security requirements.

Choose a system to threat-model:

1. Login System

Enter the system number: 1
```

Example threat card:

```text
Card E-01 | Elevation of Privilege

Question:
Can a normal user access administrator functions by changing
a role value, cookie, or URL?

Is this threat relevant to the system? [y/n]: y

Likelihood (1=Low, 2=Medium, 3=High): 2
Impact (1=Low, 2=Medium, 3=High): 3

Risk score: 6
Risk level: High
```

## Generated Report

After the review, the application creates:

```text
reports/login-system-threat-model.md
```

The report contains:

- System overview
- Actors and components
- Data flows
- Assets
- Trust boundaries
- STRIDE findings
- Risk scores
- Threat-card discussions
- Security requirements
- Lessons learned

## Learning Outcomes

After completing this project, the learner should be able to:

- Explain why threat modelling is performed
- Identify system assets and trust boundaries
- Use STRIDE to categorize threats
- Discuss realistic attack scenarios
- Calculate simple risk scores
- Convert threats into security requirements
- Document findings in a professional Markdown report

## Future Improvements

Possible future versions could include:

- Additional system models
- Custom system creation
- More threat cards
- CSV and JSON report exports
- A graphical interface
- Risk sorting
- Threat filtering by STRIDE category
- Automated system diagrams
- Unit tests
- CI/CD security checks

## Disclaimer

This project is an educational threat-modelling exercise. It is not a replacement for a professional security assessment, penetration test, or complete secure-development process.