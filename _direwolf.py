from . import projdir, bash, args
from subprocess import run
from time import sleep

config = (projdir/"direwolf.conf").read_text()

# Dynamically match Direwolf config rules to command line parameters
print("[*] Dynamically updating configuration to target: ADEVICE", args.AUDIO_IFACE)
config = config.replace("plughw:3,0", args.AUDIO_IFACE, 1)
(projdir/"direwolf-temp.conf").write_text(config)

bash(
    "./direwolf/run.sh", '-c', './direwolf-temp.conf',
    stdout = open("/var/log/direwolf_network.log", 'w'),
    sync = False,
)
print("[✓] Direwolf wrapper initialized background daemon (PID: $!)")

# Brief pause to let Direwolf spin up the virtual device entries
sleep(2)

# SYSTEM ADJUSTMENT: Automatically reduce audio capture gain to eliminate clipping
print("[*] Normalizing audio card input mixer level...")
run(['amixer', '-c', args.AUDIO_IFACE, 'sset', 'Capture', '25%'])


