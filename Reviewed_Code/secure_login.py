import hashlib
import getpass
from datetime import datetime

USERNAME = "admin"

# SHA-256 hash of "admin123"
STORED_PASSWORD_HASH = hashlib.sha256("admin123".encode()).hexdigest()

MAX_ATTEMPTS = 3
attempts = 0

while attempts < MAX_ATTEMPTS:
    username = input("Enter Username: ")
    password = getpass.getpass("Enter Password: ")

    entered_password_hash = hashlib.sha256(password.encode()).hexdigest()

    if username == USERNAME and entered_password_hash == STORED_PASSWORD_HASH:
        print("✅ Login Successful!")
        break
    else:
        attempts += 1

        with open("login_log.txt", "a") as log:
            log.write(f"{datetime.now()} - Failed login attempt for username: {username}\n")

        print(f"❌ Invalid Username or Password! Attempts left: {MAX_ATTEMPTS - attempts}")

if attempts == MAX_ATTEMPTS:
    print("🚫 Too many failed login attempts. Access denied.")