import os
import subprocess


def running_in_docker():
    return os.path.exists("/.dockerenv")


def get_recent_logs(lines=100):

    if running_in_docker():
        return []

    try:
        result = subprocess.run(
            ["journalctl", "-n", str(lines), "--no-pager"],
            capture_output=True,
            text=True
        )

        return result.stdout.splitlines()

    except Exception:
        return []


def count_authentication_failures(logs):

    keywords = [
        "authentication failure",
        "failed password",
        "invalid user"
    ]

    count = 0

    for log in logs:

        log = log.lower()

        if any(keyword in log for keyword in keywords):
            count += 1

    return count


def count_ssh_failures(logs):

    keywords = [
        "sshd",
        "failed password",
        "authentication failure"
    ]

    count = 0

    for log in logs:

        log = log.lower()

        if any(keyword in log for keyword in keywords):
            count += 1

    return count


def count_service_errors(logs):

    keywords = [
        "failed",
        "error",
        "inactive",
        "crashed"
    ]

    count = 0

    for log in logs:

        log = log.lower()

        if "systemd" not in log:
            continue

        if any(keyword in log for keyword in keywords):
            count += 1

    return count


def count_kernel_errors():

    if running_in_docker():
        return "N/A (Docker)"

    try:

        result = subprocess.run(
            ["journalctl", "-k", "-n", "100", "--no-pager"],
            capture_output=True,
            text=True
        )

        keywords = [
            "kernel panic",
            "segfault",
            "i/o error",
            "hardware error",
            "bug:"
        ]

        count = 0

        for log in result.stdout.splitlines():

            log = log.lower()

            if any(keyword in log for keyword in keywords):
                count += 1

        return count

    except Exception:
        return "Unavailable"


def get_overall_health(log_health):

    if running_in_docker():
        return "Not Available (Docker)"

    total = (
        log_health["authentication_failures"]
        + log_health["ssh_failures"]
        + log_health["service_errors"]
        + log_health["kernel_errors"]
    )

    if total == 0:
        return "HEALTHY"

    elif total <= 3:
        return "WARNING"

    else:
        return "CRITICAL"


def get_log_health():

    if running_in_docker():

        return {
            "recent_logs": [],
            "authentication_failures": "N/A (Docker)",
            "ssh_failures": "N/A (Docker)",
            "service_errors": "N/A (Docker)",
            "kernel_errors": "N/A (Docker)",
            "overall_health": "Not Available (Docker)"
        }

    logs = get_recent_logs()

    log_health = {
        "recent_logs": logs,
        "authentication_failures": count_authentication_failures(logs),
        "ssh_failures": count_ssh_failures(logs),
        "service_errors": count_service_errors(logs),
        "kernel_errors": count_kernel_errors()
    }

    log_health["overall_health"] = get_overall_health(log_health)

    return log_health
