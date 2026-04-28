# EABC Edder Alberto Baten C
# Bucles en Python

print("\n-PROGRAMA 5: Puestos por Departamento (anidado)-")

departamentos_qty = int(input("¿Cuántos departamentos hay?: "))
nombres_departamentos = []

for i in range(departamentos_qty):
    nombre = input(f"Nombre del departamento #{i + 1}: ")
    nombres_departamentos.append(nombre)

    puestos = int(input(f"¿Cuántos puestos tiene {nombre}?: "))

    print(f"\nPuestos en {nombre}:")
    for j in range(1, puestos + 1):
        puesto_nombre = input(f"  Nombre del puesto #{j}: ")
        print(f"  - {puesto_nombre} registrado.")
