#Operadores Aritméticos
print("Suma:", 3+4)
print("Resta:", 3-4)
print("Dvisión:", 3/4)
print("Multiplicación:", 3*4)

print("Modulo:", 3%4)
print("Modulo:", 2%2)
print("División entera:", 10 // 3)
print("Operador de potenciación:", 2 ** 3)

print("hola","mundo")#La coma pone un espacio
print("hola"+"mundo")#Todo junto
#print("hola"-"mundo") Error
#print("hola"*"mundo") Error
#print("hola "+ 5) Error, con + solo se puede concatenar el mismo tipo
print("hola " + str(5))#parseo de int a string
print("Hola " * 5)#Multiplica el string(Lo muestra 5 veces)
my_float = 2.5*2
print("hola" * int(my_float))

#Operadores Comparativos------------------------------------

print("Hola" > "Python")
print("Hola" < "Python")
print("Hola" >= "Hola")
print("aaaa" > "abaa")#ordenación alfabética
print(len("aaaa") > len("abaa"))#cuenta caracteres
print("Hola" <= "Python")
print("Hola" == "Hola")
print("Hola" != "Python")

    #Operadores lógicos
print(3>4 and "Hola" > "Python")
print(3>4 or "Hola" > "Python")
print(3<4 and "Hola" < "Python")
print(3<4 or "Hola" > "Python")

print(3<4 or ("Hola" > "Python" and 4 == 4))

print("Operador not:" , not(3>4))
