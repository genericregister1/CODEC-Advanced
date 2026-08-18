#!/usr/bin/env bash
set -Eeuo pipefail

APP_NAME="codec-m11-pivot-web"
INSTALL_DIR="/opt/${APP_NAME}"
SERVICE_NAME="${APP_NAME}.service"
SERVICE_PATH="/etc/systemd/system/${SERVICE_NAME}"
REMOVE_NETWORK="${CODEC_M11_REMOVE_NETWORK:-1}"
STATIC_IP="${CODEC_M11_STATIC_IP:-172.16.0.1}"
PREFIX="${CODEC_M11_PREFIX:-24}"
INTERFACE="${CODEC_M11_INTERFACE:-}"

log() { printf '[%s] %s\n' "$APP_NAME" "$*"; }
warn() { printf '[%s] WARNING: %s\n' "$APP_NAME" "$*" >&2; }

[[ "${EUID}" -eq 0 ]] || { echo "Run as root, for example: sudo bash uninstall.sh" >&2; exit 1; }

systemctl stop "$SERVICE_NAME" >/dev/null 2>&1 || true
systemctl disable "$SERVICE_NAME" >/dev/null 2>&1 || true
rm -f "$SERVICE_PATH"
systemctl daemon-reload
rm -rf "$INSTALL_DIR"
rm -rf /var/log/codec-m11-pivot-web
log "Removed web service and app files."

if [[ "$REMOVE_NETWORK" == "1" ]]; then
  log "Removing CODEC M11 network configuration artifacts."

  if command -v nmcli >/dev/null 2>&1; then
    while IFS= read -r conn; do
      [[ -n "$conn" ]] || continue
      nmcli connection delete "$conn" >/dev/null 2>&1 || true
    done < <(nmcli -t -f NAME connection show 2>/dev/null | grep '^codec-m11-internal-' || true)
  fi

  rm -f /etc/network/interfaces.d/codec-m11-internal-* 2>/dev/null || true
  rm -f /etc/systemd/network/20-codec-m11-internal-*.network 2>/dev/null || true

  if [[ -n "$INTERFACE" && -d "/sys/class/net/${INTERFACE}" && -x "$(command -v ip || true)" ]]; then
    ip -4 addr del "${STATIC_IP}/${PREFIX}" dev "$INTERFACE" >/dev/null 2>&1 || true
  fi

  systemctl daemon-reload >/dev/null 2>&1 || true
  log "Network configuration artifacts removed. Reboot or restart the network backend if needed."
else
  warn "Network configuration left in place because CODEC_M11_REMOVE_NETWORK=${REMOVE_NETWORK}."
fi

cat <<MSG

Removed ${APP_NAME}.

If the VM is being rebuilt for M11 delivery, a reboot is recommended after uninstall.
To preserve network configuration during uninstall, use:
  sudo CODEC_M11_REMOVE_NETWORK=0 bash uninstall.sh

MSG
