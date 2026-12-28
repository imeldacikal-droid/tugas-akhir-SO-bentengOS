#!/usr/bin/env bash
echo "=== BENTENGOS BASELINE CHECK ==="
echo "Date      : $(date)"
echo "Hostname  : $(hostname)"
echo "OS        : $(grep PRETTY_NAME /etc/os-release | cut -d= -f2 | tr -d '\"')"
echo "Kernel    : $(uname -r)"
echo "Uptime    : $(uptime -p)"
echo ""
echo "--- Memory & Swap ---"
free -h
echo ""
echo "--- Disk Usage ---"
df -h /
echo ""
echo "--- UFW Firewall Status ---"
sudo ufw status numbered
echo "================================"
