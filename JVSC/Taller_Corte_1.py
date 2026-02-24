"""
RETO 4: MERCADEO - Fideliza-Puntos
Autor: Tu Nombre
Descripción:
Programa que registra 5 clientes, clasifica su categoría de fidelización
y genera un reporte ordenado alfabéticamente.
"""

def obtener_categoria(total_compra):
    if total_compra < 100000:
        return "Bronce", 0
    elif total_compra <= 500000:
        return "Plata", 0
    else:
        bono = total_compra * 0.10
        return "Oro", bono


def main():
    clientes = []

    print("=== Programa Fideliza-Puntos ===\n")

    for i in range(5):
        print(f"\nCliente {i + 1}")

        nombre = input("Ingrese el nombre del cliente: ")

        while True:
            try:
                total_compra = float(input("Ingrese el valor total de la compra: $"))
                if total_compra < 0:
                    print("El valor no puede ser negativo.")
                    continue
                break
            except ValueError:
                print("Entrada inválida. Ingrese un número válido.")

        categoria, bono = obtener_categoria(total_compra)

        clientes.append({
            "nombre": nombre,
            "total_compra": total_compra,
            "categoria": categoria,
            "bono": bono
        })

    clientes.sort(key=lambda x: x["nombre"].lower())

    print("\n=== REPORTE DE CLIENTES ===")
    for cliente in clientes:
        print("\n----------------------------")
        print(f"Nombre: {cliente['nombre']}")
        print(f"Total Compra: ${cliente['total_compra']:.2f}")
        print(f"Categoría: {cliente['categoria']}")
        print(f"Bono: ${cliente['bono']:.2f}")


if __name__ == "__main__":
    main()
