# Login System Threat Model

## 1. System Overview

The login system allows registered users to enter a username and password, authenticate with the web application, and receive a session cookie.

## 2. Main Components

- User browser
- Login page
- Web application
- User database
- Session manager

## 3. Assets

- User passwords
- Session cookies
- Personal user information
- Database records
- Administrator privileges
- Authentication logs

## 4. Trust Boundaries

- Browser to web server
- Web application to database
- Anonymous user to authenticated user
- Normal user to administrator functions

## 5. STRIDE Findings

| ID | Category | Threat | Risk |
|---|---|---|---|
| S-01 | Spoofing | An attacker signs in using stolen credentials | High |
| T-01 | Tampering | A user modifies another user's profile | High |
| R-01 | Repudiation | An administrator denies deleting an account | Medium |
| I-01 | Information Disclosure | Login information is exposed | High |
| D-01 | Denial of Service | Automated login requests overload the system | Medium |
| E-01 | Elevation of Privilege | A normal user accesses administrator functions | High |

## 6. Example Risk Calculation

### Threat

A normal user changes a role value and attempts to access an administrator page.

### Likelihood

2 — Medium

### Impact

3 — High

### Risk Score

```text
Likelihood × Impact
2 × 3 = 6