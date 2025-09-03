#!/usr/bin/env bash
set -euo pipefail
LOG_FILE="results/vm_monitor.log"
mkdir -p results

CPU="$(top -bn1 | awk -F'[, ]+' '/Cpu\(s\)/{print 100-$8}')"
MEM="$(free | awk '/Mem:/{printf("%.2f", $3/$2*100)}')"
DISK="$(df -P / | awk 'NR==2{gsub("%",""); print $5}')"

echo "$(date '+%F %T') CPU=${CPU}% MEM=${MEM}% DISK=${DISK}%" >> "$LOG_FILE"

CPU_INT=${CPU%.*}
if [ "$CPU_INT" -gt 80 ]; then
  echo "ALERT: High CPU (${CPU}%)"
fi
