# Ejercicio 1 Parcial 3

codigo = input("Ingrese el código en formato AÑO-CATEGORIA-PAIS: ")


if codigo and codigo != "":

    categoria = codigo[5:-3]

    print(f"Categoría: {categoria}")

    ruta = "Ruta Local" if codigo[-2:] == "SV" else "Ruta Internacional"

    print(ruta)

else:
    print("Error: entrada inválida")

#MaWhySha