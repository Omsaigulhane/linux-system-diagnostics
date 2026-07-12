from datetime import datetime
import os


def generate_report(system, network, services, logs):
    """
    Generates the complete diagnostics report as a string.
    """

    report = ""

    report += "=" * 55 + "\n"
    report += "      LINUX SYSTEM DIAGNOSTICS REPORT\n"
    report += "=" * 55 + "\n\n"

    report += "SYSTEM HEALTH\n"
    report += "-" * 55 + "\n"

    report += f"CPU Usage           : {system['cpu']} %\n"

    report += f"Memory Total        : {system['memory']['total']} GB\n"
    report += f"Memory Used         : {system['memory']['used']} GB\n"
    report += f"Memory Available    : {system['memory']['available']} GB\n"
    report += f"Memory Usage        : {system['memory']['percent']} %\n\n"

    report += f"Disk Total          : {system['disk']['total']} GB\n"
    report += f"Disk Used           : {system['disk']['used']} GB\n"
    report += f"Disk Free           : {system['disk']['free']} GB\n"
    report += f"Disk Usage          : {system['disk']['percent']} %\n\n"

    report += "NETWORK\n"
    report += "-" * 55 + "\n"

    report += f"Internet            : {'Reachable' if network['internet'] else 'Not Reachable'}\n"
    report += f"DNS                 : {'Working' if network['dns'] else 'Failed'}\n"
    report += f"Gateway             : {network['gateway']}\n\n"

    report += "Interfaces\n"

    for interface, info in network["interfaces"].items():

        status = "UP" if info["is_up"] else "DOWN"

        report += f"  {interface:<15} {status:<6} {info['speed']} Mbps\n"

    report += "\nListening Ports\n"

    for port in network["ports"]:
        report += f"  Port {port}\n"

    report += "\nSERVICE DIAGNOSTICS\n"
    report += "-" * 55 + "\n"

    for service, status in services.items():
        report += f"{service.upper():<10} : {status}\n"

    report += "\nLOG SUMMARY\n"
    report += "-" * 55 + "\n"

    report += f"Authentication Failures : {logs['authentication_failures']}\n"
    report += f"SSH Failures            : {logs['ssh_failures']}\n"
    report += f"Service Errors          : {logs['service_errors']}\n"
    report += f"Kernel Errors           : {logs['kernel_errors']}\n"
    report += f"Overall Health          : {logs['overall_health']}\n"

    return report


def print_report(system, network, services, logs):
    print(generate_report(system, network, services, logs))


def save_report(system, network, services, logs):

    os.makedirs("reports", exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    filename = f"reports/system_report_{timestamp}.txt"

    report = generate_report(system, network, services, logs)

    with open(filename, "w") as file:
        file.write(report)

    print(f"\nReport saved successfully: {filename}")
