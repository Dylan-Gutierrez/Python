#Lambda
import keyword


lista_Estudiantes = [('Edward', 4.2),
                     ('Pepe', 2.5),
                     ('Juan', 3.1),
                     ('Carlos',4.5)]

lista_Ordena = sorted(lista_Estudiantes, key=lambda x: x[1], reverse=True)
print(lista_Ordena)