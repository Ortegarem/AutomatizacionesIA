def calcular_kpis(df):
    cantidad = len(df)
    total = df["Total"].sum()
    promedio = df["Total"].mean()

    mayor = df["Total"].max()
    cliente_principal = df.loc[df["Total"].idxmax(), "Cliente"]

    participacion = (mayor / total) * 100

    return {
        "cantidad": cantidad,
        "total": total,
        "promedio": promedio,
        "mayor": mayor,
        "cliente_principal": cliente_principal,
        "participacion": participacion
    }