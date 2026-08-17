#!/usr/bin/env bash
set -euo pipefail

# LAB-05 Debian 12 helper. Run only during cadre-controlled VM build.
# Final LAB-05 state must be host-only, no gateway, no DNS, no NAT/bridged adapter.

if [[ ${EUID:-$(id -u)} -ne 0 ]]; then
  echo "Run as root or with sudo." >&2
  exit 1
fi

apt update
apt install -y docker.io docker-compose-plugin git curl ca-certificates openssh-server
systemctl enable --now docker ssh

mkdir -p /opt/failsafe
cat <<'MSG'

Copy the integrated FailSafe package contents into /opt/failsafe, then run:

  cd /opt/failsafe
  sudo docker compose up -d --build

Before snapshot, remove temporary NAT/bridged adapters and validate:
  ip route
  docker compose ps

MSG
