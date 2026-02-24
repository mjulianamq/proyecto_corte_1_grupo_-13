# ==========================================
# PERFIL: Gastronomía
# Control de costos por inflación
# ==========================================

ingredientes = []

print("=== CONTROL DE COSTOS DEL RESTAURANTE ===\n")

for i in range(5):
    print(f"\nIngrediente {i + 1}")

    nombre = input("Nombre del ingrediente: ")

    # Validación para permitir solo números y evitar división por cero
    while True:
        try:
            precio_base = float(input("Precio base anterior: $"))
            precio_actual = float(input("Precio actual de mercado: $"))

            if precio_base <= 0:
                print("El precio base debe ser mayor que 0.")
                continue
            if precio_actual < 0:
                print("El precio actual no puede ser negativo.")
                continue

            break
        except ValueError:
            print("Ingrese un valor numérico válido.")

    # Verificar aumento mayor al 20%
    aumento = ((precio_actual - precio_base) / precio_base) * 100

    if aumento > 20:
        alerta = "AUMENTO MAYOR AL 20%"
    else:
        alerta = "Precio estable"

    ingrediente = {
        "nombre": nombre,
        "precio_base": precio_base,
        "precio_actual": precio_actual,
        "aumento": aumento,
        "alerta": alerta
    }

    ingredientes.append(ingrediente)

# Calcular costo total
costo_total = sum(i["precio_actual"] for i in ingredientes)

# Calcular precio sugerido (35% ganancia)
precio_venta = costo_total * 1.35

# Ordenar del más caro al más barato
ingredientes.sort(key=lambda x: x["precio_actual"], reverse=True)

# =========================
# REPORTE FINAL
# =========================

print("\n=== REPORTE DEL PLATO ===\n")

for i in ingredientes:
    print(f"Ingrediente: {i['nombre']}")
    print(f"Precio Base: ${i['precio_base']:.2f}")
    print(f"Precio Actual: ${i['precio_actual']:.2f}")
    print(f"Aumento: {i['aumento']:.2f}%")
    print(f"Estado: {i['alerta']}")
    print("-" * 40)

print(f"\nCosto Total del Plato: ${costo_total:.2f}")
print(f"Precio de Venta Sugerido (+35%): ${precio_venta:.2f}")

print("\nAnálisis completado correctamente.")
