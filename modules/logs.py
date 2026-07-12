import subprocess


def get_recent_logs(lines=20):
    result = subprocess.run(
        ["journalctl", "-n", str(lines), "--no-pager"],
        capture_output=True,
        text=True
    )
    return result.stdout.splitlines()


def count_authentication_failures(logs):

    keywords = [
        "authentication failure",
        "failed password",
        "authentication failed",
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
        "failed password",
        "invalid user",
        "connection closed",
        "connection refused"
    ]

    count = 0

    for log in logs:

        log = log.lower()

        if "ssh" not in log:
            continue

        if any(keyword in log for keyword in keywords):
            count += 1

    return count


def count_service_errors(logs):

    keywords = [
        "failed to start",
        "timed out"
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


def get_overall_health(log_health):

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

    return "CRITICAL"


def get_log_health():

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
