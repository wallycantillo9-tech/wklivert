# pide 2 numeros al usuario y identifica cual es el numero mayor 
"""
numer1 = int(input("digite un munero"))
numer2 = int(input("digite un munero"))

if numer1 >= numer2:
    print(f"el numero {numer1} es mayor")

else:
    print(f"el numero {numer2} es mayor")
"""


# pide 2 numeros al usuario y identifica cual es el numero mayor 
"""
numer1 = int(input("digite un munero"))
numer2 = int(input("digite un munero"))

if numer1 >= numer2:
    print(f"el numero {numer1} es mayor")

else:
    print(f"el numero {numer2} es mayor")
"""
# edad para votar,solicite la edad al usuario y verifique que tenga edad para votar
"""
edad = int(input("digite su edad"))

if edad >= 18:
    print("es mayor de edad puede votar")


else:
print("usted no puede votar")
"""

# pida al usuario que digite un numero y verificar si el numero es posivo o negativo
"""
numer1 = int(input("digite un munero"))

if numer1 > 0:
    print(f"el numero {numer1} es positivo")

elif numer1 < 0:
    print(f" numero {numer1} es negativo")

else:

    print(f" numero {numer1} es cero")
"""

# calificacion aprovatoria, solicita una calificacion y muestra si la persona aprobo o reprobo.
# considerando 60 el minimo para pasar.
"""
alificacion = float(input("digite su calificacion"))

if calificacion >= 60:
    print("usted aprobo")
else:
    print("usted reprobo")   
"""

#divisible por 5,solicita un numero al usuario y verifica si es divisible por 5.
"""
numero = int(input("digite un numero"))

if numero % 5 ==0:
    print("el numero si es divisible por 5")
else:
    print("no es divisible")
"""

#multiplo de 3, pida un numero al usuario y verificar si es multiplo de 3

"""
numero = int(input("por favor digite un numero"))

if numero % 3 ==0:
    print(f"{numero} es multiplo de 3")
else:
     print(f"{numero} no es multiplo de 3")
"""

# EJERCICIOS CICLO WHILE 

# numero = 0 

# while numero <= 10:
#     print(numero)
#     numero += 1

# contar hacia atras usa while para imprimir los numeros del 10 al 1 en orden descendente.
"""
numero = 10

while numero >= 1:   
    print(numero)
    numero = numero - 1
"""

# 
numero = 0
suma = 0

while numero <= 10:
    suma = suma + numero
    numero = numero + 1

    print(f"la suma es{suma}")


