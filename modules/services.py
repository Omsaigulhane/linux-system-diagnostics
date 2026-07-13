import os
import subprocess


def running_in_docker():
    return os.path.exists("/.dockerenv")


def get_service_status(service):

    if running_in_docker():
        return "Not Available (Docker Container)"

    try:
        result = subprocess.run(
            ["systemctl", "is-active", service],
            capture_output=True,
            text=True
        )

        return result.stdout.strip()

    except Exception:
        return "Unavailable"


def get_ssh_status():
    return get_service_status("ssh")


def get_cron_status():
    return get_service_status("cron")


def get_docker_status():
    return get_service_status("docker")


def get_service_health():

    return {
        "ssh": get_ssh_status(),
        "cron": get_cron_status(),
        "docker": get_docker_status()
    }
