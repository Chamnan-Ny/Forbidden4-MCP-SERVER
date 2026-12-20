#!/usr/bin/env bash
# Permanent DNS configuration: use public resolvers directly.
#
# The ISP gateway resolver (192.168.153.2) hijacks nonexistent domains to a
# block-page address, which breaks CTF subdomain enumeration. Public resolvers
# return correct NXDOMAIN answers. UDP/53 to public resolvers works again now
# that Kaspersky has been removed, so no local proxy is needed.
#
# Fallback if UDP/53 is blocked again:
#   sudo /root/ctf-hunter-mcp/scripts/dns_proxy_enable.sh

set -euo pipefail

if [[ $EUID -ne 0 ]]; then
    echo "Please run with sudo: sudo $0"
    exit 1
fi

CONNECTION="Wired connection 1"
CONNECTION_ALT="Wired connection 2"
DOMAINS=(opencode.ai github.com pypi.org google.com ctftime.org picoctf.org)

echo "[1/4] Stopping the local proxy fallback..."
systemctl disable --now dns-resolve.service dns-tcp-proxy-health.timer dns-tcp-proxy-health.service dns-tcp-proxy.service >/dev/null 2>&1 || true
systemctl reset-failed dns-resolve.service dns-tcp-proxy.service dns-tcp-proxy-health.service >/dev/null 2>&1 || true

echo "[2/4] Setting public DNS on $CONNECTION..."
nmcli con mod "$CONNECTION" ipv4.dns "1.1.1.1 8.8.8.8" >/dev/null
nmcli con mod "$CONNECTION" ipv4.ignore-auto-dns yes >/dev/null
if nmcli -t -f NAME connection show | grep -qx "$CONNECTION_ALT"; then
    nmcli con mod "$CONNECTION_ALT" ipv4.ignore-auto-dns yes >/dev/null
    nmcli con mod "$CONNECTION_ALT" ipv4.dns "" >/dev/null
fi

echo "[3/4] Applying the connection..."
nmcli con up "$CONNECTION" >/dev/null 2>&1 || true
echo "      /etc/resolv.conf:"
cat /etc/resolv.conf

echo "[4/4] Verifying DNS resolution..."
fail=0
for domain in "${DOMAINS[@]}"; do
    if timeout 8 getent ahostsv4 "$domain" >/dev/null 2>&1; then
        echo "      OK   $domain"
    else
        echo "      FAIL $domain" >&2
        fail=1
    fi
done

if [[ $fail -ne 0 ]]; then
    echo "ERROR: public DNS is not working. Try the fallback:" >&2
    echo "  sudo /root/ctf-hunter-mcp/scripts/dns_proxy_enable.sh" >&2
    exit 1
fi
