# Secure Coding Review Report

## Project
Secure Coding Review of a Python Login Application

## Objective
The objective of this project is to identify security vulnerabilities in a simple Python login application, implement secure coding practices, and improve the overall security of the application.

---

# Application Overview

The application is a basic login system developed in Python. It accepts a username and password from the user and verifies whether the entered credentials are correct.

---

# Security Vulnerabilities Identified

## 1. Hardcoded Credentials
- Username and password were directly stored in the source code.
- Anyone with access to the source code could easily view the credentials.

## 2. Plain Text Password Handling
- Passwords were compared as plain text.
- Plain text passwords are vulnerable if the source code is exposed.

## 3. No Input Validation
- User input was accepted without validation.
- Invalid or unexpected input could lead to security issues.

## 4. Unlimited Login Attempts
- The application allowed unlimited login attempts.
- This makes the application vulnerable to brute-force attacks.

## 5. No Security Logging
- Failed login attempts were not recorded.
- Without logs, suspicious activities cannot be monitored.

---

# Security Improvements Implemented

## ✅ Password Hashing
- Implemented SHA-256 password hashing using the hashlib module.
- Passwords are verified using their hash instead of plain text.

## ✅ Hidden Password Input
- Used the getpass module to hide the password while typing.

## ✅ Login Attempt Limitation
- Limited the number of login attempts to three.
- After three failed attempts, access is denied.

## ✅ Failed Login Logging
- Implemented logging of failed login attempts.
- Every failed attempt is stored in login_log.txt with the username and timestamp.

---

# Technologies Used

- Python 3
- hashlib
- getpass
- datetime
- Visual Studio Code

---

# Recommendations

- Store user credentials securely in a database.
- Use salted password hashing for stronger protection.
- Implement Multi-Factor Authentication (MFA).
- Add account lockout after repeated failed attempts.
- Encrypt sensitive data during storage and transmission.
- Regularly review application logs.

---

# Conclusion

This project demonstrates how a simple login application can be improved by applying secure coding principles. Implementing password hashing, hidden password input, login attempt limits, and logging significantly enhances the application's security and reduces the risk of common attacks such as brute-force and credential exposure.

---

## Author

**Priyal Chauhan**

**CodeAlpha Cyber Security Internship**