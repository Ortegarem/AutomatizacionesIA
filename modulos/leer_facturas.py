import os
import pdfplumber

carpeta_facturas = "Facturas"

for archivo in os.listdir(carpeta_facturas):

    if archivo.endswith(".pdf"):

        ruta_pdf = os.path.join(carpeta_facturas, archivo)

        print("\n" + "=" * 60)
        print(f"FACTURA: {archivo}")
        print("=" * 60)

        try:

            texto = ""

            with pdfplumber.open(ruta_pdf) as pdf:

                for pagina in pdf.pages:

                    contenido = pagina.extract_text()

                    if contenido:
                        texto += contenido + "\n"

            print(texto[:3000])

        except Exception as e:

            print(f"Error procesando {archivo}: {e}")