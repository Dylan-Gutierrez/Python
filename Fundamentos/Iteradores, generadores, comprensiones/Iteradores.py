#Iteradores

def recta (m = 1, b=0, xinc=0, xfin=10, dx=1):
    x=xinc
    while x<=xfin:
        y=m*x+b
        yield (x,y)
        x=x+dx

for punto in recta(m=2, b=1, xinc=2, xfin=10, dx=0.1):
    print(punto)