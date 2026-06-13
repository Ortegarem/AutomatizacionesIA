import subprocess
import time
import os

BASE = r"C:\AutomatizacionesIA"

def run(script):
    path = os.path.join(BASE, script)
    print(f"\n▶ Ejecutando: {script}")
    result = subprocess.run(["python", path], capture_output=True, text=True)

    print(result.stdout)

    if result.stderr:
        print("⚠ Errores:", result.stderr)

    return result.returncode


print("=" * 60)
print("INICIANDO SISTEMA AUTOMATIZADO V2")
print("=" * 60)

start = time.time()

# 1. Extracción
run("extraer_facturas.py")

# 2. Dashboard
run("dashboard_ejecutivo.py")

# 3. IA
run("informe_ia_api.py")

end = time.time()

print("\n" + "=" * 60)
print("PROCESO FINALIZADO")
print(f"Tiempo total: {round(end - start, 2)} segundos")
print("=" * 60)