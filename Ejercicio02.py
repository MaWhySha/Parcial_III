# Ejercicio 2 Parcial 3

from decimal import Decimal, InvalidOperation

total = Decimal("0")

while True:

    try:

        monto = Decimal(input("Ingrese el precio del producto. Pulse 0 para salir: "))

        if monto == 0:
            break

        total += monto

    except InvalidOperation:
        print("Error: debe ingresar un número válido")

print(f"Total acumulado: {total}")

#MaWhySha