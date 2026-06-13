import subprocess
import time

print("=" * 60)
print("INICIANDO PROCESO COMPLETO")
print("=" * 60)

# 1. Extraer PDFs
print("\n[1/3] Extrayendo facturas...")

subprocess.run(
    ["python", "extraer_facturas.py"],
    check=True
)

print("✓ Facturas consolidadas")

# 2. Dashboard
print("\n[2/3] Generando dashboard...")

subprocess.run(
    ["python", "dashboard_ejecutivo.py"],
    check=True
)

print("✓ Dashboard generado")

# 3. Informe IA
print("\n[3/3] Generando análisis con IA...")

subprocess.run(
    ["python", "informe_ia_api.py"],
    check=True
)

print("✓ Informe IA generado")

print("\n" + "=" * 60)
print("PROCESO FINALIZADO")
print("=" * 60)

print("\nArchivos generados:")

print("- facturas_consolidadas_v2.xlsx")
print("- Dashboard_Ejecutivo.xlsx")
print("- Informe_IA_API.txt")