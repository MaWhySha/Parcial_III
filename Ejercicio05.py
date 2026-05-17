# Ejercicio 5 Parcial 3

nombre = input("Ingrese su nombre completo: ")

lista = nombre.split()

invertido = lista[::-1]

for palabra in invertido:

    for letra in palabra:

        print(letra, end=".")

    print()

#MaWhySha