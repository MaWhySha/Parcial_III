# Ejercicio 3 Parcial 3

temperaturas = []

for i in range(5):

    while True:

        try:

            valor = int(input("Ingrese una temperatura: "))

            temperaturas.append(valor)

            break

        except ValueError:
            print("Error: debe ingresar un número entero")

for temp in temperaturas:

    match temp:

        case 0:
            print("Alerta: Punto de Congelación")

        case 100:
            print("Alerta: Punto de Ebullición")

        case _:

            estado = "Estado: Estable" if 10 <= temp <= 30 else "Estado: Crítico"

            print(estado)

#MaWhySha