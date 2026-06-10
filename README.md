# Secure Coding Review

## Objective

To identify security vulnerabilities in a Python login application and recommend secure coding practices.

## Tools Used

* Python
* Bandit Static Analyzer

## Vulnerabilities Identified

### Hardcoded Credentials

Severity: High

### Plain Text Password Handling

Severity: High

### Lack of Input Validation

Severity: Medium

### Missing Account Lockout

Severity: Medium

## Recommendations

* Use password hashing.
* Avoid hardcoded credentials.
* Validate all user inputs.
* Implement account lockout mechanisms.
* Follow secure coding guidelines.

## Conclusion

The review successfully identified multiple security weaknesses and demonstrated how secure coding techniques can mitigate risks.
