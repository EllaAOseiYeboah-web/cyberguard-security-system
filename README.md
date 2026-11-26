# CyberGuard v1.0 – Personal Account Security Monitoring System

CyberGuard is a beginner Python cybersecurity simulation. It works like a junior
security analyst's tool: it collects account information, analyses failed login
activity, checks password strength and prints a security report that changes
based on what you enter.

> ⚠️ Educational project only. Use **sample** passwords when testing. The report
> never displays the password.

## Features

1. **Welcome screen** – professional start-up banner.
2. **User information collection** – username, email, password, age, IP address,
   failed login attempts and account status (Active/Inactive → `True`/`False`).
3. **Security threat detection**
   | Condition | Response |
   |---|---|
   | 0 failed attempts | No failed login attempts detected |
   | 1–4 failed attempts | Low security alert |
   | 5+ failed attempts | Critical warning: possible brute-force attack |
   | Account inactive | Account access is currently disabled |
   | Active and < 5 attempts | No critical login threat detected |
4. **Password strength checker** – under 8 chars = Weak, 8–11 = Moderate,
   12+ = Strong.
5. **Security analyst report** – user info, analysis, threats, final threat
   level (LOW / MEDIUM / HIGH) and a recommendation.

## Python concepts used

- Variables and clear variable naming
- Strings, integers, floats (risk score) and Booleans (account status)
- `input()` and `print()`
- `type()` to verify each value's data type
- Type conversion with `int()`, `str()` and `float()`
- Assignment (`=`) and comparison (`==`, `!=`, `<`, `<=`, `>=`, `>`) operators
- `if` / `elif` / `else` decisions

No loops, lists, dictionaries, functions, classes or exception handling are used.

## How to run

1. Install Python 3 from <https://www.python.org>.
2. Download or clone this repository.
3. Open a terminal in the project folder and run:

```
python cyberguard.py
```

4. Answer each prompt. Enter whole numbers for age and failed attempts.

## Test scenarios

| Test | Failed attempts | Status | Sample password | Expected result |
|---|---|---|---|---|
| 1 – Normal | 0 | Active | `SecurePass123` | No failed attempts, STRONG password, threat LOW |
| 2 – Suspicious | 7 | Active | `mypassword123` | Critical brute-force warning, threat HIGH |
| 3 – Disabled | 2 | Inactive | `hello123` | Account disabled warning, MODERATE password |
