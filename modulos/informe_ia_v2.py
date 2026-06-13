import pandas as pd
import subprocess

# Leer archivo consolidado
df = pd.read_excel("facturas_consolidadas_v2.xlsx")

# KPIs
cantidad = len(df)

total = df["Total"].sum()

promedio = df["Total"].mean()

mayor_valor = df["Total"].max()

cliente_principal = df.loc[
    df["Total"].idxmax(),
    "Cliente"
]

participacion = (
    mayor_valor / total
) * 100

# Prompt para IA

prompt = f"""
Actúa como un analista financiero.

Analiza la siguiente información:

Cantidad de facturas: {cantidad}

Facturación total:
${total:,.0f}

Promedio por factura:
${promedio:,.0f}

Cliente principal:
{cliente_principal}

Participación del cliente principal:
{participacion:.2f}%

Genera un informe ejecutivo profesional en español.
Máximo 4 párrafos.
Incluye recomendaciones.
"""

# Ejecutar Ollama

resultado = subprocess.run(
    [
        r"C:\Users\Tico\AppData\Local\Programs\Ollama\ollama.exe",
        "run",
        "llama3.2:3b"
    ],
    input=prompt,
    capture_output=True,
    text=True,
    encoding="utf-8"
)

analisis = resultado.stdout

# Guardar informe

with open(
    "Informe_IA.txt",
    "w",
    encoding="utf-8"
) as archivo:

    archivo.write(analisis)

print("Informe_IA.txt generado correctamente")