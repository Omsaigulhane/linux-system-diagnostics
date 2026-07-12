from modules.system_health import get_system_health
from modules.network import get_network_health
from modules.services import get_service_health
from modules.logs import get_log_health
from modules.report import print_report, save_report


def main():
    # Collect diagnostics
    system = get_system_health()
    network = get_network_health()
    services = get_service_health()
    logs = get_log_health()

    # Display report
    print_report(system, network, services, logs)

    # Save report to reports/ directory
    save_report(system, network, services, logs)


if __name__ == "__main__":
    main()
