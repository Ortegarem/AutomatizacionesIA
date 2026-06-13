import pandas as pd
import os

def extraer_facturas(ruta_excel_entrada):
    df = pd.read_excel(ruta_excel_entrada)

    return df