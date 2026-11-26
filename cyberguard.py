# ==========================================================
# CYBERGUARD v1.0
# Personal Account Security Monitoring System
#
# A beginner Python cybersecurity simulation.
# Concepts used: variables, strings, integers, floats,
# Booleans, input(), print(), type(), type conversion,
# assignment and comparison operators, if / elif / else.
#
# NOTE: Use sample passwords only. Never enter real ones.
# ==========================================================


# ----------------------------------------------------------
# FEATURE 1: WELCOME SCREEN
# ----------------------------------------------------------
print("========================================")
print("           CYBERGUARD v1.0")
print("  PERSONAL SECURITY MONITORING SYSTEM")
print("========================================")
print()
print("Welcome, Security Analyst!")
print()
print("Your mission is to monitor account")
print("information and identify potential threats.")
print()
print("Starting security assessment...")
print()


# ----------------------------------------------------------
# FEATURE 2: USER INFORMATION COLLECTION
# ----------------------------------------------------------
print("ACCOUNT INFORMATION COLLECTION")
print("----------------------------------------")

username = input("Enter username: ")
email = input("Enter email address: ")
password = input("Enter password (use a SAMPLE password): ")

# input() always returns a string, so convert numbers with int()
age = int(input("Enter age: "))
ip_address = input("Enter IP address: ")
failed_attempts = int(input("Enter number of failed login attempts: "))

# Convert the Active / Inactive answer into a Boolean
status_answer = input("Is the account Active or Inactive? ")

if status_answer.lower() == "active":
    account_active = True
else:
    account_active = False

print()


# ----------------------------------------------------------
# DATA TYPE VERIFICATION (demonstrates type())
# ----------------------------------------------------------
print("DATA TYPE VERIFICATION")
print("----------------------------------------")
print("Username        ->", type(username))
print("Email           ->", type(email))
print("Password        ->", type(password))
print("Age             ->", type(age))
print("IP Address      ->", type(ip_address))
print("Failed Attempts ->", type(failed_attempts))
print("Account Status  ->", type(account_active))
print()


# ----------------------------------------------------------
# FEATURE 3: SECURITY THREAT DETECTION
# ----------------------------------------------------------
# Failed login attempt rules
if failed_attempts == 0:
    login_alert = "[OK] No failed login attempts detected."
    login_warning = ""
elif failed_attempts >= 1 and failed_attempts <= 4:
    login_alert = "[LOW] Low security alert: " + str(failed_attempts) + " failed login attempt(s)."
    login_warning = ""
else:
    login_alert = "[CRITICAL] Multiple failed login attempts!"
    login_warning = "[WARNING] Possible brute-force attack detected."

# Account status rules
if account_active == False:
    status_alert = "[DISABLED] Account access is currently disabled."
    status_text = "INACTIVE"
else:
    status_text = "ACTIVE"
    if failed_attempts < 5:
        status_alert = "[OK] No critical login threat detected."
    else:
        status_alert = "[ALERT] Active account is under login attack."

# Risk score as a float (each failed attempt adds 20%, capped at 100%)
risk_score = float(failed_attempts) * 20.0
if risk_score > 100.0:
    risk_score = 100.0


# ----------------------------------------------------------
# FEATURE 4: PASSWORD STRENGTH CHECKER
# ----------------------------------------------------------
password_length = len(password)

if password_length < 8:
    password_strength = "WEAK"
    password_message = "Weak password. Use at least 8 characters."
elif password_length >= 8 and password_length <= 11:
    password_strength = "MODERATE"
    password_message = "Moderate password. 12+ characters is stronger."
else:
    password_strength = "STRONG"
    password_message = "Strong password."

print("PASSWORD CHECK")
print("----------------------------------------")
print(password_message)
print()


# ----------------------------------------------------------
# FINAL THREAT LEVEL AND RECOMMENDATION
# ----------------------------------------------------------
if failed_attempts >= 5:
    threat_level = "HIGH"
    recommendation_line1 = "Investigate the login activity and secure"
    recommendation_line2 = "the account immediately."
elif account_active == False:
    threat_level = "MEDIUM (ACCOUNT INACTIVE)"
    recommendation_line1 = "Confirm why the account is disabled and"
    recommendation_line2 = "verify the owner before re-activating it."
elif failed_attempts >= 1:
    threat_level = "MEDIUM"
    recommendation_line1 = "Monitor this account for further failed"
    recommendation_line2 = "logins and remind the user of safe practice."
else:
    threat_level = "LOW"
    recommendation_line1 = "No action required. Continue routine"
    recommendation_line2 = "monitoring of this account."

# Extra advice if the password is weak
if password_strength == "WEAK":
    password_advice = "Also ask the user to change to a stronger password."
else:
    password_advice = ""


# ----------------------------------------------------------
# FEATURE 5: SECURITY ANALYST REPORT
# (The real password is NEVER printed.)
# ----------------------------------------------------------
print("========================================")
print("       CYBERGUARD SECURITY REPORT")
print("========================================")
print()
print("USER INFORMATION")
print("----------------------------------------")
print("Username: " + username)
print("Email: " + email)
print("Age: " + str(age))
print("IP Address: " + ip_address)
print("Account Status: " + status_text)
print()
print("SECURITY ANALYSIS")
print("----------------------------------------")
print("Password Assessment: " + password_strength)
print("Password Length: " + str(password_length) + " characters (password hidden)")
print("Failed Login Attempts: " + str(failed_attempts))
print("Risk Score: " + str(risk_score) + "%")
print()
print("THREAT DETECTION")
print("----------------------------------------")
print(login_alert)
if login_warning != "":
    print(login_warning)
print(status_alert)
print()
print("FINAL SECURITY STATUS")
print("----------------------------------------")
print("THREAT LEVEL: " + threat_level)
print()
print("RECOMMENDATION:")
print(recommendation_line1)
print(recommendation_line2)
if password_advice != "":
    print(password_advice)
print()
print("========================================")
print("         END OF SECURITY REPORT")
print("========================================")
