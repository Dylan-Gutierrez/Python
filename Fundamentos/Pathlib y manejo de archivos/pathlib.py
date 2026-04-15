import os

from pathlib import Path

def tarea1():
    print(10 / 0)

if __name__ == '__main__':
    try:
        tarea1()
    except Exception:
        p = Path(".")
        locksdir = p / "locks"
        locksdir.mkdir(exist_ok=True)
        lockfile = locksdir / "tarea1.txt"
        lockfile.touch(exist_ok=True)

