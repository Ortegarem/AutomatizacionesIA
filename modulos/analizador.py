import pandas as pd

# Leer archivo
df = pd.read_excel("ventas.xlsx")

# Calcular métricas
total = df["Valor"].sum()
promedio = df["Valor"].mean()

mayor = df.loc[df["Valor"].idxmax()]

# Crear informe
reporte = pd.DataFrame({
    "Indicador": [
        "Total Ventas",
        "Promedio Ventas",
        "Cliente Mayor Venta",
        "Valor Mayor Venta"
    ],
    "Resultado": [
        total,
        promedio,
        mayor["Cliente"],
        mayor["Valor"]
    ]
})

# Exportar
reporte.to_excel("reporte_ventas.xlsx", index=False)

print("Reporte generado correctamente")