from time import sleep
from . import logfile

logfile.seek(0)

while True:
    line = logfile.readline()
    if line:
        print(line)
    else:
        sleep(.1)

