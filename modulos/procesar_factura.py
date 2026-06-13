import pdfplumber

archivo_pdf = "factura.pdf"

texto = ""

with pdfplumber.open(archivo_pdf) as pdf:
    for pagina in pdf.pages:
        texto += pagina.extract_text() + "\n"

print(texto)