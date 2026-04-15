try:
    archivo = open("datos.txt","r")
except FileNotFoundError:
    print("Error: No se pudo encontrar el archivo")
finally:
    #Codigo que siempre se eejcutara
    archivo.close()
    print("Proceso finalizado")

