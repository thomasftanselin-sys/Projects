# 🕵️ Penetration Test Report: Rekall Corporation

## Overview
Full-scope penetration test of a theoretical corporation (Rekall) covering its web application, Linux servers, and Windows servers. The goals were to find and exfiltrate sensitive information, escalate privileges, and compromise several machines, then document findings with remediation recommendations.

**Methodology:** NIST, OWASP, and MITRE ATT&CK, with a mix of manual and automated testing
**Tools:** `Nmap/Zenmap` `Nessus` `Metasploit` `John the Ripper` `curl`

## Approach
1. **Reconnaissance:** passive open-source research and active scanning
2. **Vulnerability identification:** mapped hosts and services, enumerated vulnerabilities, and removed false positives
3. **Exploitation:** manually tested each finding and used automated tools
4. **Reporting:** documented findings, risk ratings, and remediation steps

## Results at a glance
| Scan summary | Total |
|---|---|
| Hosts | 6 Linux, 2 Windows |
| Open ports | 8 on Linux, 18 on Windows |

| Exploitation risk | Count |
|---|---|
| Critical | 23 |
| High | 28 |
| Medium | 30 |
| Low | 7 |

## What was tested

### Day 1: Web application
- Reflected and stored **cross-site scripting (XSS)**
- **Local file inclusion** with a file-extension trick to bypass upload validation
- **SQL injection** on the login page
- **Command injection** on a networking tool page, including bypassing input filtering
- **PHP injection** that exposed sensitive system files
- Sensitive data exposed in HTTP response headers, page source, and `robots.txt`

### Day 2: Linux servers
- Found an exposed SSH username through a public domain lookup
- Scanned the subnet with Zenmap and Nessus (45+ vulnerabilities found)
- Exploited an outdated **Apache Tomcat** RCE to get a reverse shell with Metasploit
- Gained SSH access through **weak credentials**, then exposed sensitive files using a **sudo vulnerability**
- Compromised another host through an **Apache Struts** RCE

### Day 3: Windows servers
- Cracked a hash found in public information with **John the Ripper**
- Found an internal website exposing sensitive information
- Found **anonymous FTP** login enabled
- Exploited an **SLmail 5.5 POP3 buffer overflow** for a reverse shell, then enumerated files and the task scheduler

## Key findings
| Vulnerability | Affected | Risk | Remediation |
|---|---|---|---|
| Outdated Apache Tomcat (RCE) | Linux host | Critical (9.8) | Upgrade to the latest version and apply patches |
| Apache Struts Jakarta Multipart Parser RCE | Linux host | Critical (10) | Upgrade to a patched Struts version |
| Weak password requirements with exposed SSH | Linux host | Critical (9.8) | Strengthen password policy |
| Sudo policy bypass (local privilege escalation) | Linux host | High (8.8) | Install the sudo security patch |
| SLmail 5.5 POP3 buffer overflow | Windows host | High (7.5) | Patch, or restrict access behind a firewall |
| Stored XSS | Web app | High (7.25) | Enforce separation of data and code; encode and validate output |
| Anonymous FTP login | Windows host | Medium (5.3) | Update the FTP daemon and restrict anonymous access |

## Strengths observed
- Reasonably defined user permissions
- Only necessary ports open on most machines
- Good use of password hashing
- Many accounts locked, and several exploits failed on non-vulnerable machines

## Weaknesses observed
- Poor web architecture allowing command injection, SQL injection, and file inclusion
- Sensitive information exposed online
- Outdated, vulnerable software on Windows and Linux machines
- Some machines had too many open ports

## Full report
[Rekall Penetration Test Report (Google Doc)](https://docs.google.com/document/d/1ZQcNFoVQo3_JY0cOmIP89ihZ5jc_Cz9Lj0oSRiNlM4I/edit?usp=sharing)

> ⚠️ This was a lab exercise against intentionally vulnerable systems in an authorized training environment.
