import pandas as pd

# Leer información
df = pd.read_excel("facturas_consolidadas_v2.xlsx")

# KPIs
cantidad_facturas = len(df)
total_facturado = df["Total"].sum()
promedio_factura = df["Total"].mean()
mayor_factura = df["Total"].max()

cliente_principal = df.loc[
    df["Total"].idxmax(),
    "Cliente"
]

# Tabla KPIs
kpis = pd.DataFrame({
    "Indicador": [
        "Cantidad Facturas",
        "Total Facturado",
        "Promedio Factura",
        "Mayor Factura",
        "Cliente Principal"
    ],
    "Valor": [
        cantidad_facturas,
        total_facturado,
        promedio_factura,
        mayor_factura,
        cliente_principal
    ]
})

# Resumen por cliente
clientes = (
    df.groupby("Cliente")["Total"]
    .sum()
    .reset_index()
    .sort_values(
        by="Total",
        ascending=False
    )
)

# Crear archivo Excel
with pd.ExcelWriter(
    "Dashboard_Facturacion.xlsx",
    engine="openpyxl"
) as writer:

    df.to_excel(
        writer,
        sheet_name="Facturas",
        index=False
    )

    kpis.to_excel(
        writer,
        sheet_name="KPIs",
        index=False
    )

    clientes.to_excel(
        writer,
        sheet_name="Clientes",
        index=False
    )

print(
    "Dashboard_Facturacion.xlsx generado correctamente"
)