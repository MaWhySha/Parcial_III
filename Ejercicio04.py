# Ejercicio 4 Parcial 3

for num in range(1, 51):

    if num == 42:
        print("Alerta de seguridad detectada")
        break

    if num % 3 == 0:
        continue

    print(f"Procesando registro ID: {num}")

#MaWhySha