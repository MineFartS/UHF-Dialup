#!/bin/bash

# --- PERSISTENT ROOT ENFORCEMENT ---
if [ "$EUID" -ne 0 ]; then
  echo "Please execute this network script with sudo privileges (sudo bash start.sh)."
  exit 1
fi

# Ensure all runtime arguments exist before starting
if [ -z "$1" ] || [ -z "$2" ] || [ -z "$3" ]; then
  echo "Usage: sudo bash start.sh <local_octet> <remote_octet> <audio_card_index>"
  echo "Example: sudo bash start.sh 1 2 3"
  exit 1
fi

LOCAL_IP="10.0.0.$1"
REMOTE_IP="10.0.0.$2"
AUDIO_IFACE="plughw:$3,0"
NET_IFACE="tnc0"

# Aggressively flush existing states to clear the port tables
bash stop.sh

echo "=== PHASE 1: INITIALIZING VIRTUAL COM PIPELINE ==="
bash ./tty0tty/start.sh

echo "=== PHASE 2: SPAWNING DIREWOLF PACKET MODEM ==="
bash ./sh/2-direwolf.sh "$AUDIO_IFACE"

echo "=== PHASE 3: BINDING LINUX TNC INTERFACE ==="
bash ./sh/3-tnc.sh "$LOCAL_IP" "$REMOTE_IP" "$NET_IFACE"

echo "[✓] Network routing active: $NET_IFACE bound to local $LOCAL_IP -> peer $REMOTE_IP"
echo "=== INFRASTRUCTURE INITIALIZATION COMPLETE ==="

