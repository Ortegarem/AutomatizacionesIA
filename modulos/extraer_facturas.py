import os
import re
import pdfplumber
import pandas as pd

# Carpeta donde están los PDFs
carpeta = "Facturas"

# Lista para almacenar los registros
datos = []

# Recorrer todos los archivos PDF
for archivo in os.listdir(carpeta):

    if archivo.lower().endswith(".pdf"):

        ruta = os.path.join(carpeta, archivo)

        texto = ""

        try:

            with pdfplumber.open(ruta) as pdf:

                for pagina in pdf.pages:

                    contenido = pagina.extract_text()

                    if contenido:
                        texto += contenido + "\n"

            # ------------------------
            # Inicializar variables
            # ------------------------

            factura = ""
            cliente = ""
            nit_cliente = ""
            fecha = ""
            total = ""

            # ------------------------
            # Factura
            # ------------------------

            factura_match = re.search(
                r'Factura Electrónica de Venta\s+([A-Z]+)\s+(\d+)',
                texto
            )

            if factura_match:
                factura = f"{factura_match.group(1)} {factura_match.group(2)}"

            # ------------------------
            # Cliente y NIT
            # ------------------------

            cliente_match = re.search(
                r'\n([A-ZÁÉÍÓÚÑ0-9\s\.\-&]+)\s*\nNIT\s*([\d\- ]+)\s*Fecha Factura',
                texto
            )

            if cliente_match:
                cliente = cliente_match.group(1).strip()
                nit_cliente = cliente_match.group(2).strip()

            # ------------------------
            # Fecha Factura
            # ------------------------

            fecha_match = re.search(
                r'Fecha Factura:\s*(\d{2}/\d{2}/\d{4})',
                texto
            )

            if fecha_match:
                fecha = fecha_match.group(1)

            # ------------------------
            # Total Factura
            # ------------------------

            total_match = re.search(
                r'Total COP\s+([\d,\.]+)',
                texto
            )

            if total_match:
                total = total_match.group(1)

            # ------------------------
            # Agregar registro
            # ------------------------

            datos.append({
                "Archivo": archivo,
                "Factura": factura,
                "Cliente": cliente,
                "NIT Cliente": nit_cliente,
                "Fecha": fecha,
                "Total": total
            })

        except Exception as e:

            print(f"Error procesando {archivo}: {e}")

# ------------------------
# Crear DataFrame
# ------------------------

df = pd.DataFrame(datos)

# ------------------------
# Convertir Total a número
# ------------------------

if not df.empty:

    df["Total"] = (
        df["Total"]
        .astype(str)
        .str.replace(",", "", regex=False)
        .astype(float)
    )

# ------------------------
# Exportar a Excel
# ------------------------

nombre_archivo = "facturas_consolidadas_v2.xlsx"

df.to_excel(
    nombre_archivo,
    index=False
)

# ------------------------
# Mostrar resultados
# ------------------------

print("\nFACTURAS PROCESADAS")
print("=" * 80)

print(df)

print("\n" + "=" * 80)
print(f"Archivo generado correctamente: {nombre_archivo}")

# ------------------------
# Indicadores básicos
# ------------------------

if not df.empty:

    print("\nRESUMEN")
    print("=" * 80)

    print(f"Cantidad de facturas: {len(df)}")
    print(f"Valor total facturado: ${df['Total'].sum():,.0f}")
    print(f"Valor promedio factura: ${df['Total'].mean():,.0f}")

    mayor = df.loc[df["Total"].idxmax()]

    print(
        f"Mayor factura: {mayor['Factura']} "
        f"({mayor['Cliente']}) "
        f"- ${mayor['Total']:,.0f}"
    )