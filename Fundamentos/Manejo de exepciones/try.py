# TRY | EXCEPT | FINALLY

# Programa que se encarga de sumar dos numeros
#Dara error si el usuario no proporciona numeros

numero = int(input("Ingrese un numero: "))
numero2 = int(input("Ingrese otro numero: "))
resultado = numero * numero2
print(resultado)

#Solucion con las sentencia try y except

try:
    numero = int(input("Ingrese un numero: "))
    numero2 = int(input("Ingrese otro numero: "))
    resultado = numero + numero2
    print (resultado)
except:
    print("Debes introducir un numero, no funciona si pones otra cosa")

#Sentencia Finally (esto se va a ejecutar si o si)

try:
    numero = int(input("Ingrese un numero: "))
    numero2 = int(input("Ingrese otro numero: "))
    resultado = numero + numero2
    print (resultado)
except:
    print("Debes introducir un numero, no funciona si pones otra cosa")
finally:
    print("Esto se va a ejecutar si o si")

#Control de excepciones con bucle while

while(True):
    try:
        numero = int(input("Ingrese un numero: "))
        numero2 = int(input("Ingrese otro numero: "))
        resultado = numero * numero2
        print(resultado)
        break
    except:
        print("Debes introducir numeros, no funciona si pones otra cosa, vuelve a intentarlo")