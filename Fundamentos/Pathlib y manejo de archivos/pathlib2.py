from pathlib import Path

def tarea2():
    print("Hola, mundo!")

if __name__ == '__main__':
    lockfile = Path("locks", "tarea1.txt")
    if lockfile.exists():
        print("No se puede ejecutar la tarea2 porque la tarea fallo")
    else:
        tarea2()