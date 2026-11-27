from subprocess import run, Popen
from pathlib import Path
from os import geteuid

projdir = Path(__file__).parent

logfile = open('/var/log/uhf-dialup.log', 'a+')

if geteuid() != 0:
    print("This script requires sudo privileges")
    exit(1)

def bash(
    *args,
    sync:bool = True,
    log:bool = False,
    **kwargs
) -> None: 
    kwargs['args'] = ['sudo', 'bash', *args]
    kwargs['cwd'] = projdir
    if log:
        kwargs['stdout'] = logfile
    if sync:
        run(**kwargs, check=True)
    else:
        Popen(**kwargs)

class args:
    LOCAL_IP: str
    REMOTE_IP: str
    AUDIO_IFACE: str
    NET_IFACE: str


