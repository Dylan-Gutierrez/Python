#Closures
'''
def closure(parametro):
    def funcionAretornar():
        return parametro + 1
    return funcionAretornar
recibeFuncion = closure(5)
resultado=recibeFuncion()
print(resultado)
'''

#Ejemplo

def closureValidado(a,b):
    def validar():
        if a>0 and b>0:
            return True
        else:
            return False
    return validar
validado = closureValidado(0,1)
print(validado())