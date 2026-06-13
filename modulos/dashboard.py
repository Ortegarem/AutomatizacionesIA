import pandas as pd

def generar_dashboard(df, ruta_salida):
    archivo = ruta_salida + "/Dashboard_Ejecutivo.xlsx"

    with pd.ExcelWriter(archivo, engine="openpyxl") as writer:
        df.to_excel(writer, sheet_name="Datos", index=False)

    return archivo