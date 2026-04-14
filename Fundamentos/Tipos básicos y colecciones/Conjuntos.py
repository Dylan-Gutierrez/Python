#Conjuntos

print(set([5, 2, 5, 1, 1.5]))
print(set((5, 2, 5, 1, 1.5)))
print(set("52511.5"))

conjunto = set([2, 3, 3, 4])
print(conjunto)

conjunto.add(1) #Agrega un elemento
print(conjunto)

conjunto.remove(1) #Elimina un conjunto
print(conjunto)

conjunto_2 = set([5, 3, 5, 6])
conjunto_3 =set([4, 2])

print(conjunto, conjunto_2, conjunto_3)
print(conjunto.intersection(conjunto_2))#Interseccion los ocnjuntos
print(conjunto_2.issubset(conjunto)) #Issubset verifica que entre conjuntos haya numeros interseptados
print(conjunto_3.issubset(conjunto))