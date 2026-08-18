#!/usr/bin/env bash
set -Eeuo pipefail

APP_NAME="codec-m11-pivot-web"
INSTALL_DIR="/opt/${APP_NAME}"
SERVICE_NAME="${APP_NAME}.service"
SERVICE_PATH="/etc/systemd/system/${SERVICE_NAME}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# LAB defaults. Override only when intentionally building a different lab variant.
STATIC_IP="${CODEC_M11_STATIC_IP:-172.16.0.1}"
PREFIX="${CODEC_M11_PREFIX:-24}"
BIND_IP="${CODEC_M11_BIND_IP:-$STATIC_IP}"
PORT="${CODEC_M11_PORT:-80}"
INTERFACE="${CODEC_M11_INTERFACE:-}"
CONFIGURE_NETWORK="${CODEC_M11_CONFIGURE_NETWORK:-1}"
NETWORK_BACKEND="${CODEC_M11_NETWORK_BACKEND:-auto}" # auto | networkmanager | ifupdown | systemd-networkd | runtime-only
DISABLE_CONFLICTING_WEB_SERVICES="${CODEC_M11_DISABLE_CONFLICTING_WEB_SERVICES:-1}"

log() { printf '[%s] %s\n' "$APP_NAME" "$*"; }
warn() { printf '[%s] WARNING: %s\n' "$APP_NAME" "$*" >&2; }
fail() { printf '[%s] ERROR: %s\n' "$APP_NAME" "$*" >&2; exit 1; }

need_root() {
  [[ "${EUID}" -eq 0 ]] || fail "Run as root, for example: sudo bash install.sh"
}

need_commands() {
  command -v python3 >/dev/null 2>&1 || fail "python3 is required. Install python3 before running this script."
  command -v systemctl >/dev/null 2>&1 || fail "systemd/systemctl is required for this installer."
  command -v ip >/dev/null 2>&1 || fail "iproute2 is required for this installer."
}

validate_inputs() {
  [[ "$STATIC_IP" =~ ^([0-9]{1,3}\.){3}[0-9]{1,3}$ ]] || fail "CODEC_M11_STATIC_IP must be an IPv4 address. Current value: ${STATIC_IP}"
  [[ "$BIND_IP" =~ ^([0-9]{1,3}\.){3}[0-9]{1,3}$ ]] || fail "CODEC_M11_BIND_IP must be an IPv4 address. Current value: ${BIND_IP}"
  [[ "$PREFIX" =~ ^[0-9]+$ ]] && (( PREFIX >= 1 && PREFIX <= 32 )) || fail "CODEC_M11_PREFIX must be 1-32. Current value: ${PREFIX}"
  [[ "$PORT" =~ ^[0-9]+$ ]] && (( PORT >= 1 && PORT <= 65535 )) || fail "CODEC_M11_PORT must be 1-65535. Current value: ${PORT}"
  case "$NETWORK_BACKEND" in
    auto|networkmanager|ifupdown|systemd-networkd|runtime-only) ;;
    *) fail "CODEC_M11_NETWORK_BACKEND must be auto, networkmanager, ifupdown, systemd-networkd, or runtime-only. Current value: ${NETWORK_BACKEND}" ;;
  esac
}

validate_port_state() {
  if command -v ss >/dev/null 2>&1; then
    if ss -ltnp 2>/dev/null | awk -v port=":${PORT}" '$4 ~ port"$" {print}' | grep -q .; then
      ss -ltnp 2>/dev/null | awk -v port=":${PORT}" '$4 ~ port"$" {print}' >&2 || true
      fail "TCP port ${PORT} is still occupied. Stop the conflicting service or set CODEC_M11_PORT to an approved alternate port."
    fi
  fi
}

stop_conflicting_web_services() {
  [[ "$DISABLE_CONFLICTING_WEB_SERVICES" == "1" ]] || {
    log "Conflicting web-service shutdown disabled with CODEC_M11_DISABLE_CONFLICTING_WEB_SERVICES=${DISABLE_CONFLICTING_WEB_SERVICES}."
    return 0
  }

  local unit
  for unit in apache2 nginx lighttpd caddy; do
    if systemctl list-unit-files "${unit}.service" >/dev/null 2>&1 && systemctl list-unit-files "${unit}.service" | grep -q "${unit}.service"; then
      if systemctl is-active --quiet "${unit}.service" 2>/dev/null; then
        warn "Stopping ${unit}.service because the dedicated M11 target web service owns TCP port ${PORT}."
        systemctl stop "${unit}.service" || warn "Could not stop ${unit}.service."
      fi
      if systemctl is-enabled --quiet "${unit}.service" 2>/dev/null; then
        warn "Disabling ${unit}.service for the dedicated M11 pivot target VM."
        systemctl disable "${unit}.service" >/dev/null 2>&1 || warn "Could not disable ${unit}.service."
      fi
    fi
  done
}

stop_existing_codec_service() {
  if systemctl list-unit-files "${SERVICE_NAME}" >/dev/null 2>&1 && systemctl list-unit-files "${SERVICE_NAME}" | grep -q "${SERVICE_NAME}"; then
    if systemctl is-active --quiet "${SERVICE_NAME}" 2>/dev/null; then
      log "Stopping existing ${SERVICE_NAME} before reinstall validation."
      systemctl stop "${SERVICE_NAME}" || warn "Could not stop existing ${SERVICE_NAME}."
    fi
  fi
}

mask_from_prefix() {
  local prefix="$1" mask="" full_octets partial bits octet i
  full_octets=$(( prefix / 8 ))
  partial=$(( prefix % 8 ))
  for i in 0 1 2 3; do
    if (( i < full_octets )); then
      octet=255
    elif (( i == full_octets && partial > 0 )); then
      bits=$(( 8 - partial ))
      octet=$(( 256 - (1 << bits) ))
    else
      octet=0
    fi
    mask+="${octet}"
    (( i < 3 )) && mask+="."
  done
  printf '%s' "$mask"
}

interface_exists() {
  local iface="$1"
  [[ -n "$iface" && -d "/sys/class/net/${iface}" ]]
}

is_default_route_iface() {
  local iface="$1"
  ip -o -4 route show default 2>/dev/null | awk '{for (i=1;i<=NF;i++) if ($i=="dev") print $(i+1)}' | grep -Fxq "$iface"
}

iface_has_ipv4() {
  local iface="$1"
  ip -o -4 addr show dev "$iface" scope global 2>/dev/null | grep -q ' inet '
}

virtualbox_mac_score() {
  local iface="$1" mac
  mac="$(cat "/sys/class/net/${iface}/address" 2>/dev/null || true)"
  [[ "$mac" =~ ^08:00:27: ]] && return 0
  return 1
}

detect_interface() {
  if [[ -n "$INTERFACE" ]]; then
    interface_exists "$INTERFACE" || fail "Interface ${INTERFACE} does not exist. Set CODEC_M11_INTERFACE to the correct Debian interface name."
    printf '%s' "$INTERFACE"
    return 0
  fi

  local candidates=() preferred=() iface
  for path in /sys/class/net/*; do
    iface="$(basename "$path")"
    [[ "$iface" == "lo" ]] && continue
    is_default_route_iface "$iface" && continue
    candidates+=("$iface")
  done

  if (( ${#candidates[@]} == 0 )); then
    fail "Could not auto-detect an internal-only interface. Set CODEC_M11_INTERFACE=<interface>, for example CODEC_M11_INTERFACE=enp0s8."
  fi

  # Prefer a VirtualBox adapter with no existing global IPv4 address.
  for iface in "${candidates[@]}"; do
    if virtualbox_mac_score "$iface" && ! iface_has_ipv4 "$iface"; then
      preferred+=("$iface")
    fi
  done
  if (( ${#preferred[@]} == 1 )); then
    printf '%s' "${preferred[0]}"
    return 0
  fi

  # Prefer any candidate with no existing global IPv4 address.
  preferred=()
  for iface in "${candidates[@]}"; do
    if ! iface_has_ipv4 "$iface"; then
      preferred+=("$iface")
    fi
  done
  if (( ${#preferred[@]} == 1 )); then
    printf '%s' "${preferred[0]}"
    return 0
  fi

  if (( ${#candidates[@]} == 1 )); then
    printf '%s' "${candidates[0]}"
    return 0
  fi

  {
    echo "Multiple non-default interfaces were found: ${candidates[*]}"
    echo "Set CODEC_M11_INTERFACE explicitly, for example:"
    echo "  sudo CODEC_M11_INTERFACE=enp0s8 bash install.sh"
  } >&2
  exit 1
}

select_backend() {
  if [[ "$NETWORK_BACKEND" != "auto" ]]; then
    printf '%s' "$NETWORK_BACKEND"
    return 0
  fi

  if command -v nmcli >/dev/null 2>&1 && systemctl is-active --quiet NetworkManager 2>/dev/null; then
    printf '%s' "networkmanager"
  elif command -v ifup >/dev/null 2>&1 && [[ -f /etc/network/interfaces ]]; then
    printf '%s' "ifupdown"
  else
    printf '%s' "systemd-networkd"
  fi
}

apply_runtime_ip() {
  local iface="$1"
  log "Applying runtime address ${STATIC_IP}/${PREFIX} to ${iface}."
  ip link set "$iface" up
  ip -4 addr flush dev "$iface" scope global || true
  ip -4 addr add "${STATIC_IP}/${PREFIX}" dev "$iface"
}

persist_networkmanager() {
  local iface="$1" conn="codec-m11-internal-${iface}"
  command -v nmcli >/dev/null 2>&1 || fail "NetworkManager backend selected but nmcli is not installed."
  systemctl is-active --quiet NetworkManager 2>/dev/null || fail "NetworkManager backend selected but NetworkManager is not active."

  log "Writing persistent NetworkManager profile ${conn} for ${iface}."
  nmcli -t -f NAME connection show | grep -Fxq "$conn" && nmcli connection delete "$conn" >/dev/null || true
  nmcli connection add type ethernet ifname "$iface" con-name "$conn" \
    ipv4.method manual \
    ipv4.addresses "${STATIC_IP}/${PREFIX}" \
    ipv4.never-default yes \
    ipv6.method disabled \
    connection.autoconnect yes >/dev/null
  nmcli connection up "$conn" >/dev/null || warn "NetworkManager profile was created, but immediate activation failed. Runtime IP assignment will still be applied."
}

persist_ifupdown() {
  local iface="$1" file="/etc/network/interfaces.d/codec-m11-internal-${iface}" netmask
  netmask="$(mask_from_prefix "$PREFIX")"
  log "Writing persistent ifupdown config ${file}."
  install -d -m 0755 /etc/network/interfaces.d
  cat > "$file" <<CFG
# Managed by CODEC Advanced M11 pivot target installer.
# Internal-only lab interface. No default gateway. No DNS.
auto ${iface}
allow-hotplug ${iface}
iface ${iface} inet static
    address ${STATIC_IP}
    netmask ${netmask}
CFG
  chmod 0644 "$file"

  if [[ -f /etc/network/interfaces ]] && ! grep -Eq '^source /etc/network/interfaces\.d/\*' /etc/network/interfaces; then
    log "Adding /etc/network/interfaces.d source include to /etc/network/interfaces."
    printf '\nsource /etc/network/interfaces.d/*\n' >> /etc/network/interfaces
  fi

  ifdown "$iface" >/dev/null 2>&1 || true
  ifup "$iface" >/dev/null 2>&1 || warn "ifup did not complete cleanly. Runtime IP assignment will still be applied."
}

persist_systemd_networkd() {
  local iface="$1" file="/etc/systemd/network/20-codec-m11-internal-${iface}.network"
  log "Writing persistent systemd-networkd config ${file}."
  install -d -m 0755 /etc/systemd/network
  cat > "$file" <<CFG
# Managed by CODEC Advanced M11 pivot target installer.
# Internal-only lab interface. No default gateway. No DNS.
[Match]
Name=${iface}

[Network]
Address=${STATIC_IP}/${PREFIX}
LinkLocalAddressing=no
IPv6AcceptRA=no
CFG
  chmod 0644 "$file"
  systemctl enable systemd-networkd >/dev/null
  systemctl restart systemd-networkd || warn "systemd-networkd restart did not complete cleanly. Runtime IP assignment will still be applied."
  command -v networkctl >/dev/null 2>&1 && networkctl reconfigure "$iface" >/dev/null 2>&1 || true
}

configure_network() {
  if [[ "$CONFIGURE_NETWORK" != "1" ]]; then
    log "Network configuration disabled with CODEC_M11_CONFIGURE_NETWORK=${CONFIGURE_NETWORK}."
    return 0
  fi

  local iface backend
  iface="$(detect_interface)"
  backend="$(select_backend)"

  log "Selected internal-only interface: ${iface}"
  log "Selected network backend: ${backend}"

  case "$backend" in
    networkmanager) persist_networkmanager "$iface" ;;
    ifupdown) persist_ifupdown "$iface" ;;
    systemd-networkd) persist_systemd_networkd "$iface" ;;
    runtime-only) log "Runtime-only network mode selected. No persistent network file will be written." ;;
  esac

  apply_runtime_ip "$iface"

  if ip -4 addr show dev "$iface" | grep -Eq "inet ${STATIC_IP}/${PREFIX}|inet ${STATIC_IP} "; then
    log "Static address verified on ${iface}: ${STATIC_IP}/${PREFIX}"
  else
    fail "Static address verification failed on ${iface}."
  fi

  if ip -o -4 route show default dev "$iface" 2>/dev/null | grep -q .; then
    warn "A default route exists on ${iface}. M11 internal-only design expects no default gateway on this interface."
  fi
}

ensure_www_user() {
  if ! getent group www-data >/dev/null 2>&1; then
    log "Creating www-data group."
    addgroup --system www-data >/dev/null
  fi

  if ! id -u www-data >/dev/null 2>&1; then
    log "Creating www-data user."
    adduser --system --no-create-home --ingroup www-data www-data >/dev/null
  fi
}

install_app() {
  ensure_www_user
  stop_existing_codec_service
  stop_conflicting_web_services
  validate_port_state

  log "Installing static web app to ${INSTALL_DIR}."
  install -d -m 0755 "$INSTALL_DIR" "$INSTALL_DIR/app" "$INSTALL_DIR/systemd" "$INSTALL_DIR/docs" /var/log/codec-m11-pivot-web
  install -m 0644 "$SCRIPT_DIR/README.md" "$INSTALL_DIR/README.md"
  install -m 0644 "$SCRIPT_DIR/docs/lab-notes.md" "$INSTALL_DIR/docs/lab-notes.md"
  install -m 0644 "$SCRIPT_DIR/app/index.html" "$INSTALL_DIR/app/index.html"
  install -m 0644 "$SCRIPT_DIR/app/health.txt" "$INSTALL_DIR/app/health.txt"
  install -m 0755 "$SCRIPT_DIR/app/server.py" "$INSTALL_DIR/app/server.py"
  install -m 0644 "$SCRIPT_DIR/systemd/codec-m11-pivot-web.service.template" "$INSTALL_DIR/systemd/codec-m11-pivot-web.service.template"

  chown -R root:root "$INSTALL_DIR"
  chown -R www-data:www-data /var/log/codec-m11-pivot-web

  log "Installing systemd service bound to ${BIND_IP}:${PORT}."
  sed \
    -e "s/__CODEC_M11_BIND_IP__/${BIND_IP}/g" \
    -e "s/__CODEC_M11_PORT__/${PORT}/g" \
    "$SCRIPT_DIR/systemd/codec-m11-pivot-web.service.template" > "$SERVICE_PATH"
  chmod 0644 "$SERVICE_PATH"

  systemctl daemon-reload
  systemctl enable "$SERVICE_NAME" >/dev/null

  if systemctl restart "$SERVICE_NAME"; then
    log "Service started successfully."
  else
    cat >&2 <<MSG
[$APP_NAME] Service did not start successfully.
Check the configured IP, port, and logs:

  systemctl status ${SERVICE_NAME} --no-pager
  journalctl -u ${SERVICE_NAME} -n 80 --no-pager

MSG
    exit 1
  fi
}

print_summary() {
  cat <<MSG

Installed ${APP_NAME}.

Machine configuration:
  Static IP: ${STATIC_IP}/${PREFIX}
  Web bind:  http://${BIND_IP}:${PORT}/

Expected local validation from the Debian VM:
  ip -4 addr
  curl -s http://${BIND_IP}:${PORT}/health.txt
  systemctl status ${SERVICE_NAME} --no-pager

Expected M11 lab validation:
  The student source system should not reach ${BIND_IP} directly.
  The page should be visible only after the approved pivot path through hermanos-dc is established.

Service management:
  systemctl status ${SERVICE_NAME} --no-pager
  systemctl restart ${SERVICE_NAME}
  journalctl -u ${SERVICE_NAME} -n 80 --no-pager

Rollback:
  sudo bash uninstall.sh

MSG
}

main() {
  need_root
  need_commands
  validate_inputs
  configure_network
  install_app
  print_summary
}

main "$@"
