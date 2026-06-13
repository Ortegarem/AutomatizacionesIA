import pandas as pd
import requests

# =========================
# 1. CARGA DE DATOS
# =========================
df = pd.read_excel("facturas_consolidadas_v2.xlsx")

# =========================
# 2. KPIs PRINCIPALES
# =========================
cantidad = len(df)
total = df["Total"].sum()
promedio = df["Total"].mean()

mayor_valor = df["Total"].max()
cliente_principal = df.loc[df["Total"].idxmax(), "Cliente"]

participacion = (mayor_valor / total) * 100

# =========================
# 3. DETALLE DE FACTURAS
# =========================
clientes_detalle = ""

for _, fila in df.iterrows():
    clientes_detalle += (
        f"Cliente: {fila['Cliente']} | "
        f"Factura: {fila['Factura']} | "
        f"Valor: ${fila['Total']:,.0f}\n"
    )

# =========================
# 4. PROMPT PARA IA
# =========================
prompt = f"""
Actúa como un Director Financiero (CFO) experto en análisis de empresas del sector salud en Colombia.

DATOS FINANCIEROS:

Cantidad de facturas: {cantidad}

Facturación total: ${total:,.0f}

Promedio por factura: ${promedio:,.0f}

Cliente principal: {cliente_principal}

Valor facturado al cliente principal: ${mayor_valor:,.0f}

Participación del cliente principal: {participacion:.2f}%

DETALLE DE FACTURAS:
{clientes_detalle}

INSTRUCCIONES:

- Analiza únicamente la información suministrada.
- No inventes datos externos.
- No menciones mercado, economía o competencia si no están en los datos.
- No repitas ideas.
- Usa cifras exactas.
- Sé claro, profesional y ejecutivo.

ESTRUCTURA DEL INFORME:

1. Resumen ejecutivo
2. Hallazgos principales
3. Riesgos identificados
4. Recomendaciones gerenciales

Máximo 250 palabras.
"""

# =========================
# 5. LLAMADA A OLLAMA
# =========================
respuesta = requests.post(
    "http://localhost:11434/api/generate",
    json={
        "model": "llama3.2:3b",
        "prompt": prompt,
        "stream": False
    }
)

analisis = respuesta.json()["response"]

# =========================
# 6. GUARDAR RESULTADO
# =========================
with open("Informe_IA_API.txt", "w", encoding="utf-8") as archivo:
    archivo.write(analisis)

print("Informe_IA_API.txt generado correctamente")