# CyberGuard v1.0 - Personal Account Security Monitoring System

CyberGuard is a beginner Python project that simulates a simple security
monitoring tool. It collects account information, checks failed login
attempts, checks how strong the password is and then prints a security report.
The report changes depending on what the user enters.

Note: This is an educational project. Only use sample passwords when testing.
The report never shows the password.

## Features

1. Welcome screen - shows the CyberGuard banner when the program starts.
2. User information collection - asks for username, email, password, age,
   IP address, failed login attempts and account status. Active or Inactive
   is converted to True or False.
3. Security threat detection

   | Condition | Response |
   |---|---|
   | 0 failed attempts | No failed login attempts detected |
   | 1 to 4 failed attempts | Low security alert |
   | 5 or more failed attempts | Critical warning: possible brute-force attack |
   | Account inactive | Account access is currently disabled |
   | Active and less than 5 attempts | No critical login threat detected |

4. Password strength checker - less than 8 characters is Weak, 8 to 11 is
   Moderate and 12 or more is Strong.
5. Security report - shows the user information, security analysis, threats
   found, the final threat level (LOW, MEDIUM or HIGH) and a recommendation.

## Python concepts used

- Variables
- Strings, integers, floats and Booleans
- input() and print()
- type()
- Type conversion with int(), str() and float()
- Assignment and comparison operators
- if, elif and else statements

## How to run

1. Install Python 3 from https://www.python.org
2. Download or clone this repository.
3. Open a terminal in the project folder and run:

```
python cyberguard.py
```

4. Answer each question. Enter whole numbers for age and failed attempts.

## Test scenarios

| Test | Failed attempts | Status | Sample password | Expected result |
|---|---|---|---|---|
| 1. Normal account | 0 | Active | SecurePass123 | No failed attempts, strong password, LOW threat |
| 2. Suspicious account | 7 | Active | mypassword123 | Brute-force warning, HIGH threat |
| 3. Disabled account | 2 | Inactive | hello123 | Account disabled warning, moderate password |
