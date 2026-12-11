# 📊 Splunk Security Monitoring Project

## Overview
In a SOC simulation, a team of four analysts investigated a suspected cyber attack on **VSI** from a competitor. Using **Splunk**, we analyzed four server log files, built reports, alerts, and dashboards, and identified the attack patterns.

**Logs analyzed:** `windows_server_logs.csv`, `windows_server_attack_logs.csv`, `apache_server_logs.csv`, `apache_server_attack_logs.csv`
**Tools:** `Splunk` `Splunk Machine Learning Toolkit`

## Monitoring environment

### Machine learning
Used the Splunk Machine Learning Toolkit's *Detect Categorical Outliers* assistant on the `ClientIP` field to find outlier countries. This helped rule out countries unlikely to be involved.

### Windows reports
- Signatures and their signature IDs
- Severity levels with counts and percentages
- Success vs. failure of Windows activity

### Windows alerts
| Alert | Baseline | Threshold | Justification |
|---|---|---|---|
| Failed Windows activity (per hour) | 6 | 12 | Set 2 above the highest hourly failure count |
| Successful logon (signature ID 4624) | ~13 | 22 | Hourly range 8–21, average ~13.5 |
| User account deleted | 13 | 24 | Set 2 above the highest hourly deletion count |

### Apache reports and alert
- Reports: HTTP methods, top referring domains, HTTP response codes
- **HTTP POST alert:** baseline ~1.3, threshold 8 (normal range 0–7)

### Dashboards
Built dashboards for Windows signatures and users, and for Apache HTTP methods, client IP map, total URIs, and top 10 countries.

## Attack analysis

### Windows findings
- "High" severity events rose from **6.9% to 20.2%**
- Failed-activity alert triggered: **35 failed events** between 8am and 9am
- "User account was locked" spiked to **896** between 12am and 2am
- "Attempt to reset an account password" hit **1,258** between 8am and 9am
- Two users (`user_a` and `user_k`) showed extreme counts, peaking at 984 and 1,256 events

### Apache findings
- HTTP POST requests spiked to **1,296** at 8pm, nearly 30% of traffic during the attack
- Activity from outside the US jumped to **937 events** in the same hour
- The cluster map traced the traffic to two cities in Ukraine (**Kiev: 439, Kharkiv: 432**)
- 404 responses rose from 4% to 15%
- A new domain, tuxradar.com, appeared in the top 10 referrers
- Heavy, repeated hits on `/VSI_Account_logon.php`

**Conclusion:** the Apache activity is consistent with a **brute-force attack on the VSI account login page**, and the Windows account lockouts and password reset attempts line up with it.

## Recommended mitigations
- Keep server software up to date
- Align firewall policies with likely attack vectors
- Restrict access by country IP where appropriate
- Add rate limits on large request volumes
- Create alerts for other behavior outside normal operating baselines

## Full report
[Project 3 Splunk Report (Google Slides)](https://docs.google.com/presentation/d/1aqhOXIoGUFHXHN_7NPLQMr3DKOXbEnnRdsbPYu9gbuA/edit?usp=sharing)
