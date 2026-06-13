import pandas as pd

from openpyxl import load_workbook
from openpyxl.chart import BarChart, Reference
from openpyxl.styles import Font

# Leer archivo consolidado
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

# Resumen clientes
clientes = (
    df.groupby("Cliente")["Total"]
    .sum()
    .reset_index()
    .sort_values(
        by="Total",
        ascending=False
    )
)

# Crear Excel
archivo = "Dashboard_Ejecutivo.xlsx"

with pd.ExcelWriter(
    archivo,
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

# Abrir workbook
wb = load_workbook(archivo)

# Formato KPIs
ws_kpi = wb["KPIs"]

for celda in ws_kpi[1]:
    celda.font = Font(
        bold=True,
        size=12
    )

# Hoja Clientes
ws_clientes = wb["Clientes"]

# Encabezados en negrita
for celda in ws_clientes[1]:
    celda.font = Font(
        bold=True,
        size=12
    )

# Crear gráfico
grafico = BarChart()

grafico.title = "Facturación por Cliente"

grafico.y_axis.title = "Valor"

grafico.x_axis.title = "Cliente"

datos = Reference(
    ws_clientes,
    min_col=2,
    min_row=1,
    max_row=len(clientes) + 1
)

categorias = Reference(
    ws_clientes,
    min_col=1,
    min_row=2,
    max_row=len(clientes) + 1
)

grafico.add_data(
    datos,
    titles_from_data=True
)

grafico.set_categories(
    categorias
)

ws_clientes.add_chart(
    grafico,
    "E2"
)

# Guardar
wb.save(archivo)

print(
    "Dashboard_Ejecutivo.xlsx generado correctamente"
)