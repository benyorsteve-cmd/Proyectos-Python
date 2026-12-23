tareas_raw = [
    "   diseñar logo : 4 : 3",
    "corregir login : 6 : 5",
    "   escribir readme : 2 : 1",
    "optimizar consultas : 5 : 4",
    "   revision rápida : 0 : 2",
    "SUBIR A PRODUCCIÓN : 3 : 5"
]

tareas_limpias = []

for tarea in tareas_raw:
    partes = tarea.split(":")
    titulo = partes[0].strip().title()
    horas_estimadas = int(partes[1].strip())
    prioridad = int(partes[2].strip())

    tareas_partes = {
    "Titulo": titulo,
    "Horas": horas_estimadas,
    "Prioridad": prioridad
    }

    tareas_limpias.append(tareas_partes)

tareas_activas = []

for tarea in tareas_limpias:
    if tarea['Horas'] > 0:
        tareas_activas.append(tarea)

total_horas_estimadas = 0
tarea_mayor_prioridad = ""
mayor_prioridad = 0

for tarea in tareas_activas:
    total_horas_estimadas += tarea["Horas"]
    
    if tarea["Prioridad"] > mayor_prioridad:
        mayor_prioridad = tarea["Prioridad"]
        tarea_mayor_prioridad = tarea["Titulo"]
        
print(f"Total horas estimadas {total_horas_estimadas}")
print(f"Tarea de mayor prioridad: {tarea_mayor_prioridad}")
print(f"Mayor prioridad: {mayor_prioridad}")