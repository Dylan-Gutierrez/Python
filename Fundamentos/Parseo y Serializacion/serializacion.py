import json

fichero = open("archivosjson.json")
texto = fichero.read()
fichero.close()
print(texto)
datos = json.loads(texto)
print(datos['libros']['autor'])
print(datos['libros']['tema'])
print(datos['libros']['editorial'])

datos['libros']['autor'].append('Steve McConnell')
datos['libros']['tema'].append('Code complete')
datos['libros']['editorial'].append('Microsoft Press')
cadena = json.dumps(datos)
fichero = open('archivosjson.json', 'w')
fichero.write(cadena)
fichero.close()