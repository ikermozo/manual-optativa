#1. Declara una lista llamada precios que contenga al menos seis valores
#numéricos (pueden representar precios de productos o servicios).
precios = [2, 3, 45, 34, 23, 23]

#2. Crea otra lista llamada empleado con cuatro datos distintos:
empleado = ["Lucía", 29, "Diseñadora", "Barcelona"]

#3. Analiza las listas:
print(precios, " tiene una longitud de: ", len(precios), "de tipo: ", type(precios) )
print(empleado, " tiene una longitud de: ", len(empleado), "de tipo: ", type(empleado))

#4. Accede a elementos específicos:
print(empleado[0])#primero
print(empleado[2])#tercero
print(empleado[-1])#ultimo

print(empleado[-2])#penultimo

#5. Actualiza información:
empleado[3] = "Madrid" # modífico la ciudad
empleado.append("Centro")
print("Empleado:", empleado)

empleado.insert(1, "642-899-023")#inserto numero de telefono en la segunda posición
print("Empleado nuevo:", empleado)
#6. Elimina información:

precios.remove(23)#eliminar precio que coincida con el número 23

precios.pop()#eliminar ultimo precio de la lista

del empleado[1]#eliminar el segundo elemento de la lista
print("Empleado final:", empleado)

#7. Combina listas:

datos_empresa = empleado+precios

print("Datos empresa = (empleado+precios):", datos_empresa)

#8. Aplica métodos de listas:
print("Numero de veces que aparece(2): ", precios.count(2))
precios_nuevos = precios.copy()
precios.clear()
print("Precios(vaciada): ", precios)
print("Precios_nuevos(copia): ", precios_nuevos)

#9. Ordena y reorganiza:
ventas = [8, 4, 22, 6]
print("Ventas original", ventas)
print("Ventas ordenadas:", ventas.sort())
print("Ventas invertidas: ", ventas.reverse())

# ==========================================
# Lenguajes de programación
# ==========================================

lenguajes = ["React", "Kotlin", "C#", "C++"]

print("Lenguajes originales:", lenguajes,)

# Mostrar solo los dos primeros con slicing
print("Dos primeros:", lenguajes[:2])

# Cambiar uno por otro que ya conozco (por ejemplo, Kotlin → Python)
lenguajes[1] = "Python"
print("Después de cambiar Kotlin por Python:", lenguajes)

# Agregar un nuevo lenguaje al final
lenguajes.append("Rust")
print("Después de agregar Rust:", lenguajes)

# Eliminar el primer elemento
lenguajes.pop(0)         
print("Después de eliminar el primero:", lenguajes)

# Demostrar otros métodos pedidos
copia = lenguajes.copy()
print("Copia de la lista:", copia)

# Contar cuántas veces aparece Python
print("Veces que aparece Python:", lenguajes.count("Python"))

# Insertar un lenguaje en una posición específica
lenguajes.insert(1, "Java")
print("Después de insertar Java en índice 1:", lenguajes)

# Borrar un elemento por valor (sin índice)
lenguajes.remove("C#")
print("Después de remover C#:", lenguajes)

# Ordenar alfabéticamente
lenguajes.sort()
print("Lenguajes ordenados alfabéticamente:", lenguajes)

# Invertir el orden
lenguajes.reverse()
print("Lenguajes en orden inverso:", lenguajes)

# Acceso con índices negativos
print("Último lenguaje:", lenguajes[-1])
print("Penúltimo lenguaje:", lenguajes[-2])

# Limpiar toda la lista (opcional)
lenguajes.clear()
print("Lista vacía:", lenguajes)