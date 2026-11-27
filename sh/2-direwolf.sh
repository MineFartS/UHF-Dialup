#!/bin/bash

AUDIO_IFACE="$1"

cp ./direwolf.conf ./direwolf-temp.conf -f

# Dynamically match Direwolf config rules to command line parameters
echo "[*] Dynamically updating configuration to target: ADEVICE $AUDIO_IFACE"
sed -i "s|^ADEVICE.*|ADEVICE $AUDIO_IFACE|g" ./direwolf-temp.conf

bash ./direwolf/run.sh -c ./direwolf-temp.conf > /var/log/direwolf_network.log 2>&1 &
echo "[✓] Direwolf wrapper initialized background daemon (PID: $!)"

# Brief pause to let Direwolf spin up the virtual device entries
sleep 2

# SYSTEM ADJUSTMENT: Automatically reduce audio capture gain to eliminate clipping
echo "[*] Normalizing audio card input mixer level..."
amixer -c "$3" sset Capture 25% >/dev/null 2>&1 || true

