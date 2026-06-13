import pandas as pd

# Leer información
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

# Construir informe

informe = f"""
INFORME EJECUTIVO DE FACTURACIÓN

Cantidad de facturas analizadas:
{cantidad}

Facturación total:
${total:,.0f}

Promedio por factura:
${promedio:,.0f}

Cliente principal:
{cliente_principal}

Valor de la mayor factura:
${mayor_valor:,.0f}

Participación del cliente principal:
{participacion:.2f}%

CONCLUSIONES

1. La organización registró una facturación total de ${total:,.0f}.

2. El cliente con mayor participación fue {cliente_principal}.

3. Este cliente representa el {participacion:.2f}% de la facturación total.

4. Se recomienda monitorear la concentración de ingresos para reducir riesgos comerciales.
"""

# Guardar archivo

with open(
    "Informe_Ejecutivo.txt",
    "w",
    encoding="utf-8"
) as archivo:

    archivo.write(informe)

print(
    "Informe_Ejecutivo.txt generado correctamente"
)