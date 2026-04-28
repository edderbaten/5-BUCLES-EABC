# EABC Edder Alberto Baten C
# Bucles en Python

print("\n-PROGRAMA 3: Simulación de Logs de Error-")

errores = int(input("¿Cuántos errores desea simular?: "))

for i in range(1, errores + 1):
    print(f"[ERROR ({i})] Fallo detectado en el sistema de base de datos.")
