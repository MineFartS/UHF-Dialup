from time import sleep
from . import logfile

while True:
    line = logfile.readline()
    if line:
        print(line)
    else:
        sleep(.1)

