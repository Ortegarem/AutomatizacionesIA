import pandas as pd

# Leer Excel
df = pd.read_excel("ventas.xlsx")

# Indicadores
total = df["Valor"].sum()
promedio = df["Valor"].mean()

mayor = df.loc[df["Valor"].idxmax()]

# Generar análisis
analisis = f"""
ANÁLISIS AUTOMÁTICO DE VENTAS

Ventas totales: ${total:,.0f}

Promedio por venta: ${promedio:,.0f}

Cliente con mayor compra:
{mayor['Cliente']}

Valor:
${mayor['Valor']:,.0f}

CONCLUSIONES

1. El volumen total de ventas fue satisfactorio.

2. El cliente con mayor participación fue {mayor['Cliente']}.

3. Se recomienda fortalecer estrategias comerciales con este cliente.

4. Es conveniente revisar patrones similares para identificar nuevas oportunidades.
"""

# Guardar informe
with open("informe.txt", "w", encoding="utf-8") as archivo:
    archivo.write(analisis)

print("Informe generado correctamente")