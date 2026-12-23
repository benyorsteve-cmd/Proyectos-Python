ventas_raw = [
    "   Cafe Molido: 3 : 12.50",
    "TÉ VERDE: 1 : 8.00",
    "   cafe molido: 2 : 12.50",
    "pan artesanal: 5 : 4.20",
    "JUGO NATURAL: 0 : 6.00",
    "   té verde: 4 : 8.00",
]

ventas_limpias = []

for venta in ventas_raw:
    partes = venta.split(":")
    nombre = partes[0].strip().title() #string
    unidades = int(partes[1].strip()) #entero
    valor = float(partes[2].strip()) #float
    
    ventas_partes = {
    "producto": nombre,
    "cantidad": unidades,
    "precio": valor
    }
    ventas_limpias.append(ventas_partes)

ventas_validas = []

for ventas in ventas_limpias:
    if ventas["cantidad"] > 0:
        ventas_validas.append(ventas)

ingreso_total = 0.0
mayor_ingreso = 0.0
producto_mayor_ingreso = ""

for venta in ventas_validas:
    ingreso_venta = venta["cantidad"] * venta["precio"]
    ingreso_total += ingreso_venta
    
    if ingreso_venta > mayor_ingreso:
        mayor_ingreso = ingreso_venta
        producto_mayor_ingreso = venta["producto"]

print(f"Ingreso total del dia: {ingreso_total}")
print(f"El {producto_mayor_ingreso} y el monto de la venta individual con mayor ingreso es: {mayor_ingreso}")