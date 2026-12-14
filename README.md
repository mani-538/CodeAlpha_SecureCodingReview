# CodeAlpha Secure Coding Review

## Project Overview

This project demonstrates a security review of an intentionally vulnerable Python application and its improved secure version.

The objective is to identify common security vulnerabilities, understand their risks, implement safer alternatives, and verify the improvements using Bandit static analysis and Python unit testing.

## Project Structure

```text
CodeAlpha_SecureCodingReview/
│
├── vulnerable_app.py
├── secure_app.py
├── test_secure_app.py
├── audit_report.md
├── bandit_report.txt
├── bandit_secure_report.txt
├── requirements.txt
├── README.md
└── reports/
```

## Vulnerabilities Identified

The original application contains these security issues:

1. **Hardcoded Credentials** – Password stored directly in source code.
2. **Unsafe eval() Usage** – Allows potentially dangerous expression execution.
3. **Command Injection Risk** – Uses subprocess with shell=True.
4. **Unsafe Deserialization** – Uses pickle.load() on external data.

## Security Improvements

The secure version implements:

- Environment-based password hash configuration.
- Safer expression parsing using `ast.literal_eval()`.
- Direct file reading instead of shell command execution.
- JSON-based data loading instead of pickle.
- File path validation to prevent path traversal.

## Security Testing

### Bandit Static Analysis

Install dependencies:

```bash
pip install -r requirements.txt
```

Scan the vulnerable application:

```bash
bandit -r vulnerable_app.py
```

Scan the secure application:

```bash
bandit -r secure_app.py
```

**Results:**

- Vulnerable application: 6 reported findings.
- Secure application: 0 reported findings.

### Unit Testing

Run:

```bash
python -m unittest -v test_secure_app.py
```

**Result:** All 6 unit tests passed.

## Tools and Technologies

- Python 3.12
- Bandit
- Python Unittest
- JSON
- Abstract Syntax Trees (AST)
- Git and GitHub

## Important Security Notes

This is an educational security demonstration, not a production-ready authentication system.

- SHA-256 alone is not recommended for production password storage. Use a dedicated password hashing algorithm such as Argon2id, scrypt, or PBKDF2.
- JSON input should undergo schema and data validation.
- `ast.literal_eval()` accepts Python literals; it does not perform general arithmetic evaluation.
- A clean Bandit scan does not guarantee that an application is completely secure. Manual review and additional testing are necessary.

## Learning Outcomes

- Identifying common Python security vulnerabilities.
- Performing static security analysis.
- Applying secure coding practices.
- Writing unit tests for security-related behavior.
- Documenting findings and remediation strategies.

## Disclaimer

This project is developed for educational purposes as part of the CodeAlpha Cyber Security Internship. The vulnerable application is intentionally insecure and should not be used in production.
