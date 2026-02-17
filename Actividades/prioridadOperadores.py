
#AND / OR
print("AND / OR")
#1
print(3>4 and ("Hola" > "Python" and 4 == 4))#false and (false and true) =false
#2
print(3>4 or ("Hola" < "Python" and 4 == 4))# false or (true and true) = true
#3
print(3>4 and ("Hola" < "Python" and 4 == 5))# false and (true and false) = false
#4
print(3<4 or ("Hola" > "Python" and 5 == 4))#true or (false and false) = true
#5
print(3>4 and ("Hola" == "Python" and 3 == 4))#false and (false and false) = false

#NOT
print("NOT")
#1
print(not(4>3))#false
#2
print(not(True>False))#false
#3
print(not("Hola"<"Python"))#false
#4
print(not(45>63))#true
#5
print(not("aaaaa">"abaa"))#true