from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    PageBreak
)

from reportlab.lib.styles import getSampleStyleSheet

def generar_pdf(kpis, informe, ruta_pdf):

    doc = SimpleDocTemplate(ruta_pdf)

    estilos = getSampleStyleSheet()

    elementos = []

    titulo = Paragraph(
        "INFORME EJECUTIVO AUTOMATIZADO CON IA",
        estilos["Title"]
    )

    elementos.append(titulo)
    elementos.append(Spacer(1, 20))

    elementos.append(
        Paragraph(
            "<b>Resumen de Indicadores</b>",
            estilos["Heading2"]
        )
    )

    elementos.append(
        Paragraph(
            f"Cantidad de facturas: {kpis['cantidad']}",
            estilos["Normal"]
        )
    )

    elementos.append(
        Paragraph(
            f"Facturación total: ${kpis['total']:,.0f}",
            estilos["Normal"]
        )
    )

    elementos.append(
        Paragraph(
            f"Promedio factura: ${kpis['promedio']:,.0f}",
            estilos["Normal"]
        )
    )

    elementos.append(
        Paragraph(
            f"Cliente principal: {kpis['cliente_principal']}",
            estilos["Normal"]
        )
    )

    elementos.append(
        Paragraph(
            f"Participación: {kpis['participacion']:.2f}%",
            estilos["Normal"]
        )
    )

    elementos.append(PageBreak())

    elementos.append(
        Paragraph(
            "ANÁLISIS GENERADO POR IA",
            estilos["Heading1"]
        )
    )

    elementos.append(
        Paragraph(
            informe.replace("\n", "<br/>"),
            estilos["Normal"]
        )
    )

    doc.build(elementos)