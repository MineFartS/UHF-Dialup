from subprocess import run, DEVNULL
from . import bash

print("=== TEARING DOWN IP-OVER-AX25 PIPELINE ===")

def pkill(*a) -> None:
    run(['pkill', '-f', *a])

def iplink(*a):
   return run(['ip', 'link', *a], stdout=DEVNULL)

def stop_service() -> None:

    # 1. Kill the network link adapter and physically remove the link node descriptor
    if run(['pgrep', '-f', 'tncattach'], stdout=DEVNULL).returncode == 0:
        print("Bringing down tncattach instances...")
        pkill('tncattach')

    if iplink('show', 'tnc0').returncode == 0:
        print("Flushing and deleting virtual adapter tnc0...")
        iplink('set', 'dev', 'tnc0', 'down')
        iplink('delete', 'dev', 'tnc0')

    pkill('direwolf')

    # 3. Offload module teardown to your localized tty0tty stop wrapper explicitly using bash
    bash('./tty0tty/stop.sh', 'clean',)

    print("[✓] Network stack completely isolated and cleaned.")

if __name__ == '__main__':
    stop_service()

