# EABC Edder Alberto Baten C
# Bucles en Python

print("\n-PROGRAMA 4: Carga de Servidores-")

servidores = int(input("¿Cuántos servidores desea simular?: "))
procesos = int(input("¿Cuántos procesos por servidor?: "))

for i in range(1, servidores + 1):
    print(f"\nServidor #{i}:")
    for j in range(1, procesos + 1):
        print(f"  Cargando proceso {j}...")
