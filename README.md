# 🔐 Password Security Tool (Python)

A beginner-friendly cybersecurity project that evaluates password strength and checks whether a password has appeared in known data breaches using the **Have I Been Pwned API** — without ever sending the actual password over the internet.

---

## 📌 Features

- ✅ Checks password strength using:
  - Minimum length
  - Uppercase letters
  - Lowercase letters
  - Numbers
  - Special characters
- 🔒 Uses **SHA-1 hashing** to protect user privacy
- 🌐 Queries the **Have I Been Pwned (HIBP) API** using k-anonymity
- 📊 Displays:
  - Password strength rating
  - Whether the password was found in known breaches
  - Number of times it appeared in breaches (if applicable)

---

## 🛡️ Why This Project Matters

Weak or reused passwords are one of the most common causes of security breaches.  
This tool demonstrates how cybersecurity principles like **hashing, API security, and privacy protection** are applied in real-world scenarios.

---

## 🧠 Technologies Used

- **Python 3**
- `hashlib` – for SHA-1 hashing
- `requests` – for API communication
- `re` (Regex) – for password validation
- **Have I Been Pwned API**

---

## ⚙️ How It Works (High-Level)

1. User enters a password
2. Password strength is calculated locally using regex checks
3. Password is hashed using SHA-1
4. Only the **first 5 characters** of the hash are sent to the HIBP API
5. API returns matching hash suffixes
6. The tool checks if the password hash exists in the response
7. Results are displayed to the user

➡️ The actual password is **never sent or stored**

---

## ▶️ How to Run the Project

### 1. Clone the repository
```bash
git clone https://github.com/your-username/password-security-tool.git
