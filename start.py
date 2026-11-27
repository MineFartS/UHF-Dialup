from . import bash, args, logfile
from .stop import stop_service
from sys import argv

if len(argv) != 4:
    print("Usage: sudo bash start.sh <local_octet> <remote_octet> <audio_card_index>")
    print("Example: sudo bash start.sh 1 2 3")
    exit(1)

args.LOCAL_IP: str  = f"10.0.0.{argv[1]}"
args.REMOTE_IP: str = f"10.0.0.{argv[2]}"
args.AUDIO_IFACE: str = f"plughw:{argv[3]},0"
args.NET_IFACE = "tnc0"

logfile.seek(0)
logfile.truncate()

stop_service()

print("=== PHASE 1: INITIALIZING VIRTUAL COM PIPELINE ===")
bash('./tty0tty/start.sh')

print("=== PHASE 2: SPAWNING DIREWOLF PACKET MODEM ===")
from . import _direwolf

print("=== PHASE 3: BINDING LINUX TNC INTERFACE ===")
from . import _tnc

print("[✓] Network routing active: $NET_IFACE bound to local $LOCAL_IP -> peer $REMOTE_IP")
print("=== INFRASTRUCTURE INITIALIZATION COMPLETE ===")


