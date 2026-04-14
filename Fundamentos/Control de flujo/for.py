#Sentencia For

lista = list((2,1,0))
tupla = tuple((2,1,0))
conjunto = set((2,1,0))
diccionario = dict(((2, "Dos"), (1, "Uno"), (0, "Cero")))
for iterador in diccionario.items():
    print(iterador)

listas = ("Vamos", "a", "acceder", "a", "esta", "lista", "por", "indices")

for indice in range(len(listas)):
    print("Indice:", indice, "Elemento: ", listas[indice])