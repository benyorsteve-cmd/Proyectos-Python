#Ejercicio 1
temperaturas = [21.5, 24.0, 19.8, 27.3, 25.1, 27.3, 22.0]
max_temp = temperaturas[0]
indice_max = 0

for indice, temperatura in enumerate(temperaturas):
    if temperatura > max_temp:
        max_temp = temperatura
        indice_max = indice
print("Temperatura Máxima:", max_temp)
print("En el indice:", indice_max)

#Ejercicio 2
usuarios_raw = ["   ana LÓPEZ ", "carlos pérez", "MARÍA gómez", "luisa TORRES"]
usuarios_limpios = []

for usuario in usuarios_raw:
    usuario_limpio = usuario.strip().title()
    usuarios_limpios.append(usuario_limpio)
print(usuarios_limpios) 

#Ejercicio 3
eventos = ["login", "ver_perfil", "ver_perfil", "editar_datos", "guardar","guardar", "guardar"]
repetidos_seguidos = []

for evento in range(1, len(eventos)):
    if eventos[evento] == eventos[evento - 1]:
        repetidos_seguidos.append(eventos[evento])
print(f"Los repetidos seguidos son: {repetidos_seguidos}")
