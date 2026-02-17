# 1. Condición simple
n_h_trabajadas = int(input("Introduce el número de horas trabajadas:"))

if n_h_trabajadas > 0:
    print("Las horas fueron registradas correctamente")

h_llegada = int(input("Introduce la hora de llegada: "))

# 2. Uso de if y else
if h_llegada <= 8:
    print("Has llegado a tiempo")
else:
    print("Has llegado tarde")

# 3. Operadores lógicos (and)
h_trabajadas = int(input("Introduce las horas trabajadas: "))

if h_trabajadas >= 0 and h_trabajadas <=12:
    print("Esta dentro del rango permitido")
else:
    print("Esta fuera del rango permitido")

# 4. Uso de elif
min_retraso = int(input("Introduce los minutos de retraso:"))

if min_retraso == 0:
    print("Has llegado puntual")
elif min_retraso > 0 and min_retraso < 10:
    print("Te has retrasado un poco")
else:
    print("Has llegado muy tarde")

# 5. Strings en condicionales
motivo_ausencia = (input("Introduce el motivo de la ausencia: "))

if not motivo_ausencia:
    print("No se ha registrado")
else :
    print("El motivo de la ausencia se ha registrado correctamente")

# 6. Uso de not 
hora_salida = input("Introduce la hora de salida: ") 

if not hora_salida: 
    print("No se ha registrado la hora de salida") 
else: 
    print("Hora de salida registrada correctamente")