#!/usr/bin/env bash
# Fallback DNS configuration: local DNS-over-TCP proxy on 127.0.0.1:53.
#
# Use this only if outbound UDP/53 to public resolvers stops working. The
# proxy forwards over TCP to 8.8.8.8 and 1.1.1.1 and caches answers.

set -euo pipefail

if [[ $EUID -ne 0 ]]; then
    echo "Please run with sudo: sudo $0"
    exit 1
fi

CONNECTION="Wired connection 1"
PROXY_UNIT="dns-tcp-proxy.service"
HEALTH_TIMER="dns-tcp-proxy-health.timer"

echo "[1/4] Starting the local DNS-over-TCP proxy..."
systemctl enable --now "$PROXY_UNIT" >/dev/null 2>&1 || true
systemctl enable --now "$HEALTH_TIMER" >/dev/null 2>&1 || true

for attempt in $(seq 1 20); do
    if /usr/bin/dig +time=4 +tries=1 +short @127.0.0.1 opencode.ai A 2>/dev/null \
        | grep -qE '^[0-9a-fA-F:.]+$'; then
        break
    fi
    sleep 1
done

if ! /usr/bin/dig +time=4 +tries=1 +short @127.0.0.1 opencode.ai A 2>/dev/null \
    | grep -qE '^[0-9a-fA-F:.]+$'; then
    echo "ERROR: $PROXY_UNIT is not answering on 127.0.0.1:53" >&2
    exit 1
fi

echo "[2/4] Pointing NetworkManager at 127.0.0.1..."
nmcli con mod "$CONNECTION" ipv4.dns "127.0.0.1" >/dev/null
nmcli con mod "$CONNECTION" ipv4.ignore-auto-dns yes >/dev/null

echo "[3/4] Applying the connection..."
nmcli con up "$CONNECTION" >/dev/null 2>&1 || true

echo "[4/4] Resulting /etc/resolv.conf:"
cat /etc/resolv.conf

echo "Verifying..."
for domain in opencode.ai github.com pypi.org ctftime.org; do
    if timeout 8 getent ahostsv4 "$domain" >/dev/null 2>&1; then
        echo "      OK   $domain"
    else
        echo "      FAIL $domain" >&2
        exit 1
    fi
done
