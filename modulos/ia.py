import requests

def analizar_con_ia(kpis, detalle):

    prompt = f"""
Actúa como un CFO.

Datos:
- Facturas: {kpis['cantidad']}
- Total: {kpis['total']}
- Promedio: {kpis['promedio']}
- Cliente principal: {kpis['cliente_principal']}
- Participación: {kpis['participacion']}

Detalle:
{detalle}

Genera:
Resumen, riesgos y recomendaciones.
Máx 200 palabras.
"""

    respuesta = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3.2:3b",
            "prompt": prompt,
            "stream": False
        }
    )

    return respuesta.json()["response"]