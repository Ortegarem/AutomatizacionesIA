import pandas as pd

# Leer consolidado
df = pd.read_excel("facturas_consolidadas_v2.xlsx")

print("\nREPORTE DE KPIs")
print("=" * 60)

# KPI 1
cantidad_facturas = len(df)

# KPI 2
total_facturado = df["Total"].sum()

# KPI 3
promedio_factura = df["Total"].mean()

# KPI 4
mayor_factura = df["Total"].max()

# KPI 5
cliente_principal = df.loc[
    df["Total"].idxmax(),
    "Cliente"
]

print(f"Cantidad de facturas: {cantidad_facturas}")

print(
    f"Total facturado: "
    f"${total_facturado:,.0f}"
)

print(
    f"Promedio factura: "
    f"${promedio_factura:,.0f}"
)

print(
    f"Mayor factura: "
    f"${mayor_factura:,.0f}"
)

print(
    f"Cliente principal: "
    f"{cliente_principal}"
)