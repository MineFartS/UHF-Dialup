from subprocess import run
from . import args, bash
from pathlib import Path
from time import sleep

print("Configuring Serial Link KISS mapping...")

with open("/var/log/tncattach_network.log", 'w') as f:
    bash(
        './tncattach/run.sh', "/dev/tnt1", '115200',
        '-d',
        '--noipv6',
        '-m', '496',
        '-s', "N0CALL",
        '-t', '600',
        stdout = f,
    )

print("[*] Waiting for tncattach to geNET_IFACEnerate $NET_IFACE device entry...")
iface_path = Path(f'/sys/class/net/{args.NET_IFACE}')
for _ in range(10):
    if iface_path.exists(): break
    sleep(.5)
else:
    print("[-] ERROR: tncattach failed to create $NET_IFACE interface within 5 seconds.")
    print("Checking /var/log/tncattach_network.log for details:")
    logfile = Path("/var/log/tncattach_network.log")
    print(*logfile.read_text()[-5:])
    exit(1)

# BIND NETWORKING LAYER: Inject the precise point-to-point endpoints
def ip_addr(*a) -> None:
    run(['ip', 'addr', *a, 'dev', args.NET_IFACE])
ip_addr('flush',)
ip_addr('add', args.LOCAL_IP, 'peer', args.REMOTE_IP,)

# Configures interface features for modern iproute2 compatibility
def set_dev(*a) -> None:
    run(['ip', 'link', 'set', 'dev', args.NET_IFACE, *a])
set_dev('arp', 'off',)
set_dev('up',)

# CRITICAL FILTER FIX: Explicitly drop background system multicast traffic (e.g., mDNS/Avahi)
# This completely eliminates the "Not AX.25" and "Invalid KISS frame length 6" logging errors.
def iptables(*a) -> None:
    run(['sudo', 'iptables', '-A', *a])
iptables('OUTPUT', '-o', args.NET_IFACE, '-d', '224.0.0.0/4', '-j', 'DROP')
iptables('INPUT',  '-i', args.NET_IFACE, '-j', 'ACCEPT')
iptables('OUTPUT', '-o', args.NET_IFACE, '-j', 'ACCEPT')

