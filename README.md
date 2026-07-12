# Linux System Diagnostics & Monitoring Tool

A Python-based Linux diagnostics and monitoring tool that automates system health checks, network diagnostics, service monitoring, and log analysis. The tool collects key system metrics, identifies common issues, and generates a consolidated diagnostic report to assist in Linux troubleshooting.

---

## Features

### System Health Monitoring
- CPU usage monitoring
- Memory utilization analysis
- Disk usage monitoring

### Network Diagnostics
- Internet connectivity check
- DNS resolution verification
- Default gateway detection
- Network interface status
- Listening ports detection

### Service Diagnostics
- SSH service status
- Cron service status
- Docker service status

### Log Analysis
- Authentication failure detection
- SSH failure detection
- Service error detection
- Kernel error detection
- Overall system health assessment

### Report Generation
- Well-formatted terminal report
- Timestamped report saved as a text file

---

## Project Structure

```text
linux-system-diagnostics/
│
├── main.py
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
│
├── modules/
│   ├── __init__.py
│   ├── system_health.py
│   ├── network.py
│   ├── services.py
│   ├── logs.py
│   └── report.py
│
├── reports/
│
└── screenshots/
```

---

## Technologies Used

- Python 3
- Linux (Ubuntu)
- psutil
- subprocess
- socket
- systemctl
- journalctl
- Git & GitHub

---

## Installation

### Clone the repository

```bash
git clone https://github.com/Omsaigulhane/linux-system-diagnostics.git
```

### Navigate to the project

```bash
cd linux-system-diagnostics
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the application

```bash
python3 main.py
```

---

## Sample Output

```text
=======================================================
      LINUX SYSTEM DIAGNOSTICS REPORT
=======================================================

SYSTEM HEALTH
-------------------------------------------------------
CPU Usage           : 2.3 %

Memory Usage        : 31.9 %

Disk Usage          : 33.8 %

NETWORK
-------------------------------------------------------
Internet            : Reachable

DNS                 : Working

Gateway             : 10.0.2.2

SERVICE DIAGNOSTICS
-------------------------------------------------------
SSH                 : Socket Activated

CRON                : active

DOCKER              : inactive

LOG SUMMARY
-------------------------------------------------------
Authentication Failures : 0

SSH Failures            : 0

Service Errors          : 0

Kernel Errors           : 0

Overall Health          : HEALTHY
```

---

## Screenshots

### Terminal Output

![Terminal Output](screenshots/terminal-output.png)

### Generated Report

![Generated Report](screenshots/report.png)

---

## Skills Demonstrated

- Linux System Administration
- Linux Troubleshooting
- Python Automation
- System Monitoring
- Network Diagnostics
- Service Monitoring
- Log Analysis
- Modular Software Design
- Git & GitHub

---

## Future Improvements

- Configurable health thresholds
- Email alerts
- Scheduled health checks using Cron
- JSON report export
- Historical report comparison
- Multi-server diagnostics

---

## Why I Built This Project

This project was developed to strengthen practical Linux administration and troubleshooting skills by automating common system diagnostic tasks. It focuses on concepts commonly encountered in Site Reliability Engineering (SRE) and Linux system administration, including service monitoring, network diagnostics, log analysis, and report generation.

---

## License

This project is licensed under the MIT License.
