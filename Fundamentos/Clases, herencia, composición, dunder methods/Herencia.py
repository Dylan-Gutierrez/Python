class Humano:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def presentar(self):
        print("hola mi nombre es {} y tengo {}".format(self.nombre, self.edad))


class Ingeniero(Humano):
    def __init__(self, nombre, edad, lenguaje):
        super().__init__(nombre, edad)
        self.lenguaje = lenguaje
        print("{} sabe programar en {}".format(self.nombre, self.lenguaje))

    def saludo(self):
        print("Hola")


Lola = Ingeniero("Lola", 25, "python")
Lola.saludo()