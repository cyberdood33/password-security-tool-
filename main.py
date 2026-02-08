import hashlib
import requests
import re

password = input("Enter a password to check: ")


score = 0
if len(password) >= 8:
    score += 1
if re.search(r"[A-Z]", password):
    score += 1
if re.search(r"[a-z]", password):
    score += 1
if re.search(r"[0-9]", password):
    score += 1
if re.search(r"[^A-Za-z0-9]", password):
    score += 1


sha1_password = hashlib.sha1(password.encode()).hexdigest().upper()
prefix = sha1_password[:5]
suffix = sha1_password[5:]

url = f"https://api.pwnedpasswords.com/range/{prefix}"
response = requests.get(url)

found = False

for line in response.text.splitlines():
    hash_suffix, count = line.split(":")
    if hash_suffix == suffix:
        found = True
        breach_count = count
        break


print("\n--- RESULTS ---")

if score <= 2:
    print("Strength: Weak ❌")
elif score == 3:
    print("Strength: Moderate ⚠️")
else:
    print("Strength: Strong ✅")

if found:
    print(f"⚠️ This password appeared in {breach_count} data breaches!")
else:
    print("✅ This password was NOT found in known breaches.")

print("\nSecurity Tips:")
print("- Use a unique password for every account")
print("- Enable multi-factor authentication (MFA)")
print("- Use a password manager")
