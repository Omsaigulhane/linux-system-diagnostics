#!/bin/bash

clear
health_status() {

    local usage=$1

    if [ "$usage" -ge 90 ]; then
        echo "CRITICAL"
    elif [ "$usage" -ge 80 ]; then
        echo "WARNING"
    else
        echo "OK"
    fi
}

echo "========================================="
echo "     LINUX SYSTEM DIAGNOSTICS TOOL"
echo "========================================="

echo

echo "Hostname        : $(hostname)"
echo "Current User    : $(whoami)"
echo "Operating System: $(grep PRETTY_NAME /etc/os-release | cut -d= -f2 | tr -d '"')"
echo "Kernel Version  : $(uname -r)"
echo "Architecture    : $(uname -m)"
echo "System Uptime   : $(uptime -p)"
echo "Current Time    : $(date)"

echo
echo "========================================="

echo
echo "CPU Usage"

cpu_usage=$(top -bn1 | grep "Cpu(s)" | awk '{print int(100-$8)}')

echo "CPU Utilization : ${cpu_usage}%"
echo "Status          : $(health_status $cpu_usage)"

echo
echo
echo "Memory Usage"

memory_usage=$(free | awk 'NR==2{print int($3/$2*100)}')

total_memory=$(free -h | awk 'NR==2{print $2}')
used_memory=$(free -h | awk 'NR==2{print $3}')
free_memory=$(free -h | awk 'NR==2{print $4}')

echo "Total Memory : $total_memory"
echo "Used Memory  : $used_memory"
echo "Free Memory  : $free_memory"
echo "Memory Usage : ${memory_usage}%"
echo "Status       : $(health_status $memory_usage)"

echo
echo "Disk Usage"

disk_usage=$(df / | awk 'NR==2{print $5}' | tr -d '%')

total_disk=$(df -h / | awk 'NR==2{print $2}')
used_disk=$(df -h / | awk 'NR==2{print $3}')
free_disk=$(df -h / | awk 'NR==2{print $4}')

echo "Total Disk : $total_disk"
echo "Used Disk  : $used_disk"
echo "Free Disk  : $free_disk"
echo "Usage      : ${disk_usage}%"
echo "Status     : $(health_status $disk_usage)"
echo


echo "Top 5 CPU Consuming Processes"

ps -eo pid,comm,%cpu --sort=-%cpu | \
grep -v -E "ps|grep|head|monitor.sh" | head -n 6

echo 

echo " Top 5  Memory Consuming Processes"

ps -eo pid,comm,%mem --sort=-%mem | \
grep -v -E "ps|grep|head|monitor.sh" | head -n 6

echo
echo "Network Information"

echo "Hostname IP Address:"
hostname -I

echo
echo "Active Network Interfaces:"
ip -brief address
echo
echo "Internet Connectivity"

if ping -c 2 -W 2 8.8.8.8 > /dev/null 2>&1
then
    echo "Status : OK"
else
    echo "Status : FAILED"
fi


echo
echo "DNS Resolution"

if getent hosts google.com > /dev/null 2>&1
then
    echo "Status : OK"
else
    echo "Status : FAILED"
fi
echo
echo "Mounted File Systems"

df -h

echo
echo "Docker Service"

docker_status=$(systemctl is-active docker)

echo "Status : $docker_status"

echo
echo "Failed Services"

failed=$(systemctl --failed --no-legend | wc -l)

echo "Failed Services : $failed"

echo
echo "========================================="
echo "SYSTEM HEALTH SUMMARY"
echo "========================================="

echo "CPU Status      : $(health_status $cpu_usage)"
echo "Memory Status   : $(health_status $memory_usage)"
echo "Disk Status     : $(health_status $disk_usage)"
echo "Internet        : OK"
echo "Docker Service  : $docker_status"
