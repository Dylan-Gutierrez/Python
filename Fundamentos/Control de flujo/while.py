# Bucle While

contador = 3
while contador > 0:
    contador = contador -2
    print("El contenido de contador es", contador)

#Ejemplo

intentos = 3
while intentos > 0:
    if input(">>> Escribe tu password:") == "BitBoss":
        print("Correcta")
        break
    intentos = intentos - 1
    print("Password Incorrecta")
else:
    print("Se acabaron los intentos")