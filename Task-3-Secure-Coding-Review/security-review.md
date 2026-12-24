# Secure Coding Review Report

**Internship:** CodeAlpha Cybersecurity Internship  
**Task:** Task 3 – Secure Coding Review  
**Prepared by:** Suraj Pal  
**Language:** Python  
**Framework:** Flask  
**Security Tool:** Bandit

## 1. Objective
To identify security vulnerabilities in a Python Flask application and recommend secure coding practices.

## 2. Tools Used
- Python
- Flask
- Bandit
- Manual Code Review

## 3. Security Findings

### Finding 1: Flask Debug Mode Enabled
- Severity: High
- Issue: Debug mode was enabled.
- Risk: Exposure of the Werkzeug debugger and potential arbitrary code execution.
- Remediation: Changed `debug=True` to `debug=False`.

### Finding 2: Hardcoded Password
- Severity: Low (Bandit classification)
- Issue: A password was stored directly in the source code.
- Risk: Sensitive credentials could be exposed.
- Remediation: Removed the hardcoded password. Use environment variables or a secrets manager for credentials.

## 4. Final Scan Result
- Scanner: Bandit
- Total issues: 0
- High severity: 0
- Medium severity: 0
- Low severity: 0

## 5. Recommendations
- Never store passwords in source code.
- Disable debug mode in production.
- Validate and sanitize user input.
- Use secure password hashing.
- Protect secret keys and credentials.
- Perform regular security scans.

## 6. Conclusion
The identified issues were fixed and the application was scanned again using Bandit. The final scan reported no issues.
