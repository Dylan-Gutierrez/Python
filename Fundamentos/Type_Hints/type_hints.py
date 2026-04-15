def suma(el1: int, el2: int) -> int:
    if not isinstance(el1, int):
        raise ValueError(f'{el1} no es un valor entero')
    if not isinstance(el2, int):
        raise ValueError(f'{el2} no es un valor entero')
    return el1 + el2

if __name__ == '__main__':
    print(suma(1, 2))