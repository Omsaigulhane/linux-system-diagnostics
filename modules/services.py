import subprocess


def get_service_status(service):
    result = subprocess.run(
        ["systemctl", "is-active", service],
        capture_output=True,
        text=True
    )

    return result.stdout.strip()


def get_ssh_status():
    """
    Handles Ubuntu socket activation.
    """

    service = get_service_status("ssh")
    socket = get_service_status("ssh.socket")

    if service == "active":
        return "Running"

    elif socket == "active":
        return "Socket Activated"

    return "Stopped"


def get_service_health():

    return {
        "ssh": get_ssh_status(),
        "cron": get_service_status("cron"),
        "docker": get_service_status("docker")
    }
