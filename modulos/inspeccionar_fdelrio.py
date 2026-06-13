import pdfplumber

with pdfplumber.open("Facturas/FdelRio_1.pdf") as pdf:

    texto = ""

    for pagina in pdf.pages:
        contenido = pagina.extract_text()
        if contenido:
            texto += contenido

print(texto)