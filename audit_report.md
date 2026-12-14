# Secure Coding Review – Security Audit Report

## 1. Project Overview

**Project Name:** CodeAlpha – Secure Coding Review  
**Language:** Python  
**Python Version:** 3.12.10  
**Static Analysis Tool:** Bandit 1.9.4  
**Testing Framework:** Python unittest

### Objective

The objective of this project is to identify common security vulnerabilities in a sample Python application, analyze their risks, implement safer alternatives, and verify the improvements through automated security scanning and manual testing.

---

## 2. Project Files

| File                       | Description                                            |
| -------------------------- | ------------------------------------------------------ |
| `vulnerable_app.py`        | Application containing intentionally insecure examples |
| `secure_app.py`            | Application demonstrating safer alternatives           |
| `test_secure_app.py`       | Manual security test cases                             |
| `bandit_report.txt`        | Bandit report for the vulnerable application           |
| `bandit_secure_report.txt` | Bandit report for the updated application              |
| `audit_report.md`          | Security audit documentation                           |

---

## 3. Vulnerability Assessment

Four primary security weaknesses were examined.

### Vulnerability 1: Hardcoded Password

**Severity:** Low  
**CWE:** CWE-259 – Use of Hard-coded Password

**Problem:**

The original application stored a password directly inside the source code.

**Risk:**

- Credentials may be exposed through source code.
- Anyone with access to the code can discover the password.
- Password changes require modifying the application.

**Remediation:**

The updated application reads a password hash from an environment variable instead of storing a plaintext password in the source code.

**Security consideration:**

The current demonstration uses SHA-256 hashing. SHA-256 alone is not recommended for production password storage. A dedicated password-hashing algorithm such as Argon2id, scrypt, or PBKDF2 with an appropriate salt and work factor should be used in a production application.

### Vulnerability 2: Unsafe eval() Usage

**Severity:** Medium  
**CWE:** CWE-95 – Improper Neutralization of Directives in Dynamically Evaluated Code

**Problem:**

The original application used Python's `eval()` function to process user-provided expressions.

**Risk:**

- Untrusted input could execute arbitrary Python code.
- Attackers could potentially perform unauthorized operations.
- Application data and system resources could be exposed.

**Remediation:**

Replaced `eval()` with `ast.literal_eval()`.

This safely parses supported Python literal values without executing arbitrary Python expressions.

**Security consideration:**

`ast.literal_eval()` does not support general arithmetic expressions such as `1 + 2`. A production calculator should use a carefully validated arithmetic parser.

### Vulnerability 3: Unsafe Shell Command Execution

**Severity:** High  
**CWE:** CWE-78 – Improper Neutralization of Special Elements Used in an OS Command

**Problem:**

The original application used `subprocess.run()` with `shell=True` and user-controlled input.

**Risk:**

- Malicious input could manipulate operating system commands.
- Unauthorized commands could potentially execute.
- System files and resources could be affected.

**Remediation:**

Removed shell command execution and replaced it with controlled file-reading operations.

The updated implementation restricts file access to the application's designated `reports` directory and rejects path traversal attempts.

### Vulnerability 4: Unsafe Deserialization

**Severity:** Medium  
**CWE:** CWE-502 – Deserialization of Untrusted Data

**Problem:**

The original application used `pickle.load()` to deserialize data.

**Risk:**

- Untrusted pickle data can execute arbitrary code during deserialization.
- Malicious serialized files may compromise the application.
- Data integrity and system security may be affected.

**Remediation:**

Replaced pickle-based deserialization with JSON parsing using Python's built-in `json` module.

**Security consideration:**

JSON avoids pickle's arbitrary-code-execution risk, but applications should still validate the structure and contents of untrusted JSON data.

---

## 4. Static Security Analysis

Bandit was used to scan both application versions.

### Original Application – vulnerable_app.py

Command:

```bash
bandit -r vulnerable_app.py
```

Findings:

| Severity  | Count |
| --------- | ----: |
| High      |     1 |
| Medium    |     2 |
| Low       |     3 |
| **Total** | **6** |

The findings included hardcoded credentials, unsafe evaluation, shell command execution, unsafe deserialization, and warnings about potentially risky module imports.

Import warnings do not necessarily represent independently exploitable vulnerabilities.

### Updated Application – secure_app.py

Command:

```bash
bandit -r secure_app.py
```

Result:

- Total issues: 0
- High: 0
- Medium: 0
- Low: 0

The updated application produced no findings in the Bandit scan.

---

## 5. Manual Security Testing

Manual tests were implemented using Python's `unittest` framework.

Command:

```bash
python -m unittest -v test_secure_app.py
```

### Test Results

| Test Case                            | Expected Result             | Status |
| ------------------------------------ | --------------------------- | ------ |
| Authentication without password hash | Authentication rejected     | PASS   |
| Path traversal protection            | Access denied               | PASS   |
| JSON data loading                    | Valid JSON loaded           | PASS   |
| Allowed report reading               | File content returned       | PASS   |
| Unsafe expression rejection          | Invalid expression returned | PASS   |
| Safe literal evaluation              | Literal value returned      | PASS   |

**Total Tests:** 6  
**Passed:** 6  
**Failed:** 0

---

## 6. Security Improvements Summary

| Original Implementation           | Improved Implementation            |
| --------------------------------- | ---------------------------------- |
| Hardcoded plaintext password      | Environment-based password hash    |
| `eval()`                          | `ast.literal_eval()`               |
| Shell execution with `shell=True` | Controlled file-reading operations |
| `pickle.load()`                   | JSON deserialization               |
| Unrestricted file path input      | Reports-directory path restriction |

---

## 7. Limitations and Further Improvements

Although the updated application passes its current security checks, further improvements are necessary before production deployment.

1. Replace plain SHA-256 password hashing with a dedicated password-hashing algorithm.
2. Add strict validation for JSON data structures and values.
3. Implement a safe arithmetic parser if calculator functionality is required.
4. Add authentication rate limiting and secure credential management.
5. Introduce logging, exception monitoring, and additional security tests.
6. Review file access permissions and potential filesystem race conditions.

A clean Bandit report does not guarantee that an application is completely secure. Static analysis should be combined with manual review and appropriate testing.

---

## 8. Conclusion

This project demonstrated the process of identifying common Python security vulnerabilities and implementing safer coding practices.

Four major vulnerability categories were examined, and safer alternatives were implemented. The updated application produced zero findings in the Bandit scan and successfully passed all six manual security tests.

The project strengthened practical understanding of secure coding, vulnerability assessment, static analysis, input validation, and defensive programming.

**Project Status:** Security review and initial remediation completed.
