# EABC Edder Alberto Baten C
# Bucles en Python

print("\n-PROGRAMA 2: Registro de Tareas-")

cantidad = int(input("¿Cuántas tareas deseas ingresar?: "))
tareas = []

for i in range(cantidad):
    tarea = input(f"Ingrese la tarea #{i + 1}: ")
    tareas.append(tarea)

print("\nTareas registradas:")
for i in range(len(tareas)):
    print(f"Tarea {i + 1}: {tareas[i]}")
