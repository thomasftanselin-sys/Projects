# 🐧 Linux System Hardening Project

## Overview
Implemented a comprehensive hardening plan for a Linux server to enhance security, enforce compliance, and improve operational reliability.

| | |
|---|---|
| **Customer (lab scenario)** | Baker Street Corporation |
| **OS** | Ubuntu 24.04.1 LTS |
| **Tools** | `Linux` `Bash` `cron` `ufw` `Lynis` `Tripwire` |

## Hardening checklist

### 1. OS backup
Created a full compressed backup of the system with `tar` before making changes, excluding the backup file itself and `/proc`, `/tmp`, `/mnt`, `/sys`, `/dev`, and `/run`.

### 2. Auditing users and groups
- Removed terminated users and their home directories (`deluser --remove-home`)
- Locked accounts for users on leave (`usermod -L`) and verified the lock in `/etc/shadow`
- Reset passwords and unlocked accounts where appropriate (`usermod -U`)
- Cleaned up groups: removed the unused `marketing` group, created a `research` group, and added a user to it with `usermod -aG`

### 3. Password policy
- Installed `libpam-pwquality` and edited `/etc/pam.d/common-password` to enforce minimum length, character requirements, and retry limits
- Forced password changes at next login with `chage -d 0`

### 4. File and directory permissions
- Applied `chmod 640` to data files and `chmod 750` to executable scripts so user and group keep access and world access is removed
- Used `chown :<group>` to assign files to the correct group (e.g., the finance group)

### 5. Package review and security tooling
- Updated and upgraded all installed packages (`apt update && apt upgrade -y`)
- Identified outdated, unencrypted legacy services (**telnet** and **rsh-client**) as risks: unencrypted traffic is vulnerable to packet sniffing
- Installed and evaluated three hardening tools:
  - **ufw**: simple firewall rule management, default-deny policies, rate limiting, and connection logging
  - **Lynis**: in-depth security audits with actionable recommendations
  - **Tripwire**: file integrity monitoring and alerts on unauthorized changes

### 6. Logging
Configured `systemd-journald` by editing `/etc/systemd/journald.conf`.

### 7. Automation
Wrote hardening shell scripts and scheduled them with `cron` (`crontab -e`).

### Also in scope
Sudo permissions, SSH auditing, password hashing configuration, and disabling unnecessary services were part of the checklist.

## Full write-up
[Thomas_Anselin_System_Hardening (Google Doc)](https://docs.google.com/document/d/1DxNI66b_RWrXPcJMCoem4S7MHI8otq3LPEI0-S3bwBw/edit?usp=sharing)
