import random 

numero = random.randint(1,25)
total_intentos= 3
intentos = total_intentos

#print(numero) #para probar todos las condiciones, puse este print.

while intentos > 0:
    try:
        adivinenumero = int(input("Ingrese un numero entre 1 y 25: "))
    except ValueError:
        print("Eso no es un numero entero")
        continue
        
    if adivinenumero < 1 or adivinenumero > 25:
        print("Solo se pueden numeros de entre 1 y 25")
        intentos -= 1
        print(f"Tienes : {intentos} Intentos")
    elif adivinenumero > numero:
        print("El numero secreto es menor")
        intentos -= 1
        print(f"Tienes : {intentos} Intentos")
    elif adivinenumero < numero:
        print("El numero secreto es mayor")
        intentos -= 1
        print(f"Tienes : {intentos} Intentos")
    else: 
        print(f"Felicidades adivinaste el numero: {numero}")
        break

intento_actual = total_intentos - intentos + 1

if intentos == 0:
    print(f"No lograste adivinar el numero, el numero era {numero}")
else:
    print(f"Felicidades lo completaste al intento: {intento_actual}")