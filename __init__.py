from os.path import dirname
from subprocess import run
from os import geteuid

if geteuid() != 0:
    print("This script requires sudo privileges")
    exit(1)

def bash(*args) -> None: run(
    args = ['sudo', 'bash', *args],
    cwd = dirname(__file__),
    check = True,
)

