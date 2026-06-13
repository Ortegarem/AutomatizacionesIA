import os

from modulos.extractor import extraer_facturas
from modulos.kpis import calcular_kpis
from modulos.dashboard import generar_dashboard
from modulos.ia import analizar_con_ia
from modulos.pdf_report import generar_pdf
from modulos.logger import logger

BASE = r"C:\AutomatizacionesIA"

entrada = BASE + r"\salida\excel\facturas_consolidadas_v2.xlsx"
salida_dashboard = BASE + r"\salida\dashboard"

try:

    logger.info("Proceso iniciado")

    print("=" * 50)
    print("SISTEMA AUTOMATIZADO IA - INICIANDO")
    print("=" * 50)

    # 1. Cargar datos
    df = extraer_facturas(entrada)
    logger.info("Datos cargados correctamente")

    # 2. KPIs
    kpis = calcular_kpis(df)
    logger.info("KPIs calculados")

    # 3. Detalle
    detalle = "\n".join(
        df.apply(
            lambda x:
            f"{x['Cliente']} | {x['Factura']} | {x['Total']}",
            axis=1
        )
    )

    # 4. Dashboard
    ruta_dashboard = generar_dashboard(
        df,
        salida_dashboard
    )
    logger.info("Dashboard generado")

    # 5. IA
    informe = analizar_con_ia(
        kpis,
        detalle
    )
    logger.info("Informe IA generado")

    # 6. TXT
    ruta_txt = (
        BASE +
        r"\salida\informes\informe_ia.txt"
    )

    with open(
        ruta_txt,
        "w",
        encoding="utf-8"
    ) as f:

        f.write(informe)

    logger.info("TXT generado")

    # 7. PDF

    ruta_pdf = (
        BASE +
        r"\salida\informes\Informe_IA.pdf"
    )

    generar_pdf(
        kpis,
        informe,
        ruta_pdf
    )

    logger.info("PDF generado")

    print("PDF generado correctamente")
    print("\nPROCESO FINALIZADO")
    print("Dashboard:", ruta_dashboard)
    print("Informe generado correctamente")

    logger.info(
        "Proceso finalizado correctamente"
    )

except Exception as e:

    logger.error(
        f"Error detectado: {str(e)}"
    )

    print(
        f"\nERROR EN EL PROCESO:\n{str(e)}"
    )

    raise
