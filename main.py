
""" VARIABLES
Crea un programa que sume dos números introducidos por el usuario e imprima el
resultado"""

a = int(input("Introduce un numero: "))
b = int(input("Introduce otro numero: "))
print("La suma es: ",a+b)

print("------------------------------------------------------------------------------------------")
""" CONDICIONES
En Python, las estructuras condicionales se escriben usando if, elif y else. No se usan llaves, sino
indentación (espacios o tabulaciones).
"""

edad = int(input("introduce una edad "))
if edad >= 18:
    print("Eres mayor de edad")
else:
    print("Eres menor de edad")

print("------------------------------------------------------------------------------------------")

"""Pide una nota y muestra "Aprobado" si es mayor o igual a 5 y "Suspenso" en caso
contrario"""

nota = int(input("Que nota tienes "))
if nota >= 5:
    print("Aprobado")
else:
    print("Suspenso")

print("------------------------------------------------------------------------------------------")

"""Bucles
Python tiene dos tipos principales de bucles: for y while."""

for i in range(5):
    print(i) # Imprime del 0 al 4

contador = 0
while contador < 5:
    print(contador)
    contador += 1

print("------------------------------------------------------------------------------------------")

"""Muestra los números pares del 1 al 20 usando un bucle for."""

for i in range(1,21):
    if i % 2 == 0:
        print(i)

print("------------------------------------------------------------------------------------------")

"""LISTAS
Las listas en Python son colecciones dinámicas que pueden contener cualquier tipo de dato"""

frutas = ["manzana","banana","pera"]
frutas.append("naranja")#Añade un elemento
print(frutas[0])#Añade un elemento
print(len(frutas))#longitud de la lista


print("------------------------------------------------------------------------------------------")

"""Crea una lista vacía y pide al usuario 3 nombres para añadirlos con append(). Luego
muestra la lista completa."""

nombresClase=["juan", "marcos"]
for i in range(3):
    nombresClase = input("Introduce un nombre: ")
    nombresClase.append(nombresClase)
    print("Lista de nombres:" , nombresClase)

print("------------------------------------------------------------------------------------------")

"""Diccionario"""
cesta= {
    "manzana": 4,
    "peras" : 3,
    "platanos":6,
}

#valores
for value in cesta.value():
    print(value)

#key-value
for key, value in cesta.item():
    print("para la calve" + key + "el valor es " + str(value))

#key
for key in cesta.keys():
    if key == "manzana":
        print("la he encontrado")

print("------------------------------------------------------------------------------------------")

"""Diccionario
Un diccionario almacena pares clave-valor. Es similar a un HashMap en Java"""

persona = {
    "nombre":"ana",
    "edad":25,
    "ciudad":"Madrid"
}
print(persona["nombre"])#Accede por clave
persona["edad"] = 26 #MOdifica un valor

"""Ejercicio: Crea un diccionario con claves nombre, edad y curso. Pide los valores al usuario y
muéstralos formateados."""

alumno = {}
alumno["nombre"] = input("Nombre: ")
alumno["edad"] = int(input("Edad: "))
alumno["curso"] = input("Curso: ")
print(f"{alumno['nombre']} tiene {alumno['edad']} años y cursa {alumno['curso']}")