#!/bin/bash

LOCAL_IP="$1"
REMOTE_IP="$2"
NET_IFACE="$3"

echo "Configuring Serial Link KISS mapping..."

# FIXED: Removed the invalid '--tun' flag so tncattach initializes natively in point-to-point mode
bash ./tncattach/run.sh "/dev/tnt1" 115200 \
    -d \
    --noipv6 \
    -m 496 \
    -s "N0CALL" \
    -t 600 \
    > /var/log/tncattach_network.log 2>&1 &

echo "[*] Waiting for tncattach to generate $NET_IFACE device entry..."
FOR_LOOPS=0
while ! ip link show "$NET_IFACE" &>/dev/null; do
  sleep 0.5
  ((FOR_LOOPS++))
  if [ "$FOR_LOOPS" -gt 10 ]; then
    echo "[-] ERROR: tncattach failed to create $NET_IFACE interface within 5 seconds."
    echo "Checking /var/log/tncattach_network.log for details:"
    tail -n 5 /var/log/tncattach_network.log
    exit 1
  fi
done

# BIND NETWORKING LAYER: Inject the precise point-to-point endpoints
ip addr flush dev "$NET_IFACE" 2>/dev/null || true
ip addr add "$LOCAL_IP" peer "$REMOTE_IP" dev "$NET_IFACE"

# Configures interface features for modern iproute2 compatibility
ip link set dev $NET_IFACE arp off
ip link set dev $NET_IFACE up

# CRITICAL FILTER FIX: Explicitly drop background system multicast traffic (e.g., mDNS/Avahi)
# This completely eliminates the "Not AX.25" and "Invalid KISS frame length 6" logging errors.
sudo iptables -A OUTPUT -o $NET_IFACE -d 224.0.0.0/4 -j DROP
sudo iptables -A INPUT  -i $NET_IFACE -j ACCEPT
sudo iptables -A OUTPUT -o $NET_IFACE -j ACCEPT

