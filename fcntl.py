LOCK_EX = 2
LOCK_SH = 1
LOCK_NB = 4
LOCK_UN = 8

def flock(fd, operation):
    pass

def lockf(fd, cmd, len=0, start=0, whence=0):
    pass

def ioctl(fd, request, arg=0, mutate_flag=True):
    return 0