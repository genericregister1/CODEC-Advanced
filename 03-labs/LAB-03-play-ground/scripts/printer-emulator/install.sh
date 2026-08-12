#!/bin/bash
set -euo pipefail

if [[ $EUID -ne 0 ]]; then
  echo "Run as root: sudo bash install.sh"
  exit 1
fi

echo "[1/7] Installing packages..."
apt update
DEBIAN_FRONTEND=noninteractive apt install -y \
  cups cups-client cups-filters printer-driver-cups-pdf \
  samba winbind libnss-winbind libpam-winbind smbclient \
  ldap-utils python3-flask python3-ldap3

echo "[2/7] Creating application directories..."
install -d -m 0755 /opt/printer-emulator
install -d -m 0700 /etc/printer-emulator
install -d -m 0755 /var/spool/cups-pdf/ANONYMOUS
install -m 0755 app.py /opt/printer-emulator/app.py

echo "[3/7] Creating systemd service..."
cat >/etc/systemd/system/printer-emulator.service <<'EOF'
[Unit]
Description=Virtual Lab Network Printer Emulator
After=network-online.target cups.service winbind.service
Wants=network-online.target

[Service]
Type=simple
User=root
WorkingDirectory=/opt/printer-emulator
ExecStart=/usr/bin/python3 /opt/printer-emulator/app.py
Restart=on-failure
RestartSec=3

[Install]
WantedBy=multi-user.target
EOF

echo "[4/7] Enabling CUPS sharing..."
cupsctl --share-printers --remote-any || true
systemctl enable --now cups

echo "[5/7] Enabling Samba and Winbind..."
systemctl enable smbd winbind
systemctl restart smbd || true
systemctl restart winbind || true

echo "[6/7] Starting web interface..."
systemctl daemon-reload
systemctl enable --now printer-emulator

echo "[7/7] Completed."
IP="$(hostname -I | awk '{print $1}')"
echo
echo "Open: http://${IP:-VM-IP}:8080"
echo "CUPS: http://${IP:-VM-IP}:631"
echo
echo "After configuring AD values in the web UI:"
echo "  1. Save configuration"
echo "  2. Create/update virtual printer"
echo "  3. Test stored LDAP bind"
echo "  4. Join/repair NTLM domain membership"
echo "  5. Test an AD user through NTLMv2"
