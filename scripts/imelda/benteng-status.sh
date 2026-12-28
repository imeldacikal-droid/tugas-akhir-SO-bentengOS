#!/usr/bin/env bash
echo "========================================"
echo "        STATUS SERVER BENTENGOS         "
echo "========================================"
echo "Waktu      : $(date)"
echo "Hostname   : $(hostname)"
echo "Uptime     : $(uptime -p)"
echo ""
echo "[1] Firewall (UFW)"
sudo ufw status | head -n 5
echo ""
echo "[2] Fail2ban (SSH)"
systemctl is-active fail2ban 2>/dev/null || echo "belum terpasang / nonaktif"
echo ""
echo "[3] Layanan Penting (Docker & SSH)"
echo "SSH    : $(systemctl is-active ssh 2>/dev/null || systemctl is-active sshd 2>/dev/null)"
echo "Docker : $(systemctl is-active docker 2>/dev/null || echo "belum terpasang")"
echo ""
echo "[4] Backup Terakhir"
if [ -d /var/backups/bentengos ] && [ "$(ls -A /var/backups/bentengos 2>/dev/null)" ]; then
  ls -lt /var/backups/bentengos | head -n 4
else
  echo "Belum ada berkas backup."
fi
echo "========================================"
