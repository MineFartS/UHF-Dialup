from os.path import dirname
from subprocess import run
from os import geteuid
from sys import argv

if geteuid() != 0:
    print("This script requires sudo privileges")
    exit(1)

if len(argv) != 4:
    print("Usage: sudo bash start.sh <local_octet> <remote_octet> <audio_card_index>")
    print("Example: sudo bash start.sh 1 2 3")
    exit(1)

LOCAL_IP: str  = f"10.0.0.{argv[1]}"
REMOTE_IP: str = f"10.0.0.{argv[2]}"
AUDIO_IFACE: str = f"plughw:{argv[3]},0"
NET_IFACE = "tnc0"

def bash(*args) -> None: run(
    args = ['sudo', 'bash', *args],
    cwd = dirname(__file__),
    check = True,
)

bash('stop.sh')

print("=== PHASE 1: INITIALIZING VIRTUAL COM PIPELINE ===")
bash('./tty0tty/start.sh')

print("=== PHASE 2: SPAWNING DIREWOLF PACKET MODEM ===")
bash('./sh/2-direwolf.sh', AUDIO_IFACE)

print("=== PHASE 3: BINDING LINUX TNC INTERFACE ===")
bash('./sh/3-tnc.sh', LOCAL_IP, REMOTE_IP, NET_IFACE)

print("[✓] Network routing active: $NET_IFACE bound to local $LOCAL_IP -> peer $REMOTE_IP")
print("=== INFRASTRUCTURE INITIALIZATION COMPLETE ===")


