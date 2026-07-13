# Linux System Diagnostics & Monitoring Tool

A Python-based Linux diagnostics and monitoring tool that automates system health checks, network diagnostics, service monitoring, and log analysis. The project also includes a lightweight Bash monitoring utility and Docker support for portable execution.

---

# Features

## System Health Monitoring

- CPU usage monitoring
- Memory utilization analysis
- Disk usage monitoring
- System health status evaluation

## Network Diagnostics

- Internet connectivity check
- DNS resolution verification
- Default gateway detection
- Active network interfaces
- Listening ports

## Service Diagnostics

- SSH service status
- Cron service status
- Docker service status
- Failed services detection

## Log Analysis

- Authentication failure detection
- SSH failure detection
- Service error detection
- Kernel error detection
- Overall log health assessment

## Report Generation

- Well formatted terminal report
- Timestamped report generation
- Reports saved automatically inside the reports folder

## Bash Monitoring Utility

The project also includes a standalone Bash monitoring script.

The script displays:

- CPU utilization
- Memory usage
- Disk usage
- Top CPU consuming processes
- Top memory consuming processes
- Network interfaces
- Internet connectivity
- DNS resolution
- Docker service status
- Mounted file systems
- Overall health summary

## Docker Support

The application can be executed inside a lightweight Docker container without requiring Python installation on the host.

---

# Project Structure

```text
linux-system-diagnostics/
│
├── main.py
├── monitor.sh
├── Dockerfile
├── .dockerignore
├── requirements.txt
├── README.md
├── LICENSE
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

# Technologies Used

- Python 3
- Linux (Ubuntu)
- Docker
- Bash
- psutil
- subprocess
- socket
- systemctl
- journalctl
- Git
- GitHub

---

# Installation

## Clone Repository

```bash
git clone https://github.com/Omsaigulhane/linux-system-diagnostics.git
```

```bash
cd linux-system-diagnostics
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run Python Application

```bash
python3 main.py
```

---

# Run Bash Monitoring Tool

Make the script executable

```bash
chmod +x monitor.sh
```

Run

```bash
./monitor.sh
```

---

# Run with Docker

## Build Docker Image

```bash
docker build -t linux-system-diagnostics .
```

## Run Container

```bash
docker run --rm linux-system-diagnostics
```

---

# Sample Output

```
=======================================================
      LINUX SYSTEM DIAGNOSTICS REPORT
=======================================================

SYSTEM HEALTH

CPU Usage           : 2%

Memory Usage        : 31%

Disk Usage          : 39%

NETWORK

Internet            : Reachable

DNS                 : Working

Gateway             : 172.17.0.1

SERVICE DIAGNOSTICS

SSH                 : Active

CRON                : Active

DOCKER              : Active

LOG SUMMARY

Authentication Failures : 0

SSH Failures            : 0

Service Errors          : 0

Kernel Errors           : 0

Overall Health          : HEALTHY
```

---

# Screenshots

## Terminal Output

(Add screenshot here)

## Generated Report

(Add screenshot here)

## Docker Execution

(Add Docker execution screenshot here)

---

# Skills Demonstrated

- Linux Administration
- Linux Troubleshooting
- Python Automation
- Bash Scripting
- Docker Containerization
- System Monitoring
- Network Diagnostics
- Service Monitoring
- Log Analysis
- Report Generation
- Modular Software Design
- Git & GitHub

---

# Future Improvements

- Docker Compose support
- Kubernetes deployment
- Prometheus integration
- Grafana dashboard
- Email alerts
- Historical report comparison
- JSON report export
- HTML dashboard

---

# Why I Built This Project

This project was developed to strengthen practical Linux administration, troubleshooting, monitoring, and automation skills commonly expected in Site Reliability Engineering (SRE) and Linux System Administration roles. It combines Python automation, Bash scripting, Docker containerization, service monitoring, network diagnostics, and log analysis into a single modular project.

---

# License

This project is licensed under the MIT License.
