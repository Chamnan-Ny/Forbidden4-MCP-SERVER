#!/bin/sh
# Restart the local DNS-over-TCP proxy if localhost DNS stops answering.
set -u

# Only manage DNS while the proxy is the intended resolver. In public-DNS
# mode the proxy service is disabled and this timer must do nothing.
if ! /bin/systemctl is-enabled --quiet dns-tcp-proxy.service; then
    exit 0
fi

# If something rewrote the resolver config, reapply the permanent setup.
if ! grep -qE '^nameserver[[:space:]]+127\.0\.0\.1$' /etc/resolv.conf 2>/dev/null; then
    /usr/bin/logger -t dns-health "resolv.conf lost 127.0.0.1; reapplying DNS configuration"
    /bin/systemctl restart dns-resolve.service
    exit 0
fi

fail=0
for round in 1 2 3; do
    fail=0
    for domain in opencode.ai github.com; do
        if ! /usr/bin/dig +time=4 +tries=1 +short @127.0.0.1 "$domain" A 2>/dev/null \
            | grep -qE '^[0-9a-fA-F:.]+$'; then
            fail=1
        fi
    done
    if ! /usr/bin/dig +tcp +time=4 +tries=1 +short @127.0.0.1 github.com A 2>/dev/null \
        | grep -qE '^[0-9a-fA-F:.]+$'; then
        fail=1
    fi
    [ "$fail" -eq 0 ] && exit 0
    sleep 2
done

/usr/bin/logger -t dns-health "localhost DNS failed; restarting dns-tcp-proxy"
/bin/systemctl restart dns-tcp-proxy.service
exit 0
