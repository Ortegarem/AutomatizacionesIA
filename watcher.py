import time
import subprocess
from pathlib import Path
from datetime import datetime

from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

# ==================================================
# CONFIGURACION
# ==================================================

CARPETA_VIGILADA = r"C:\AutomatizacionesIA\entrada\facturas_pdf"

ARCHIVO_CONTROL = r"C:\AutomatizacionesIA\logs\archivos_procesados.txt"

LOG_FILE = r"C:\AutomatizacionesIA\logs\procesos.log"

MAIN_SCRIPT = r"C:\AutomatizacionesIA\main.py"

# ==================================================
# LOGS
# ==================================================

def escribir_log(mensaje):

    fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(
        LOG_FILE,
        "a",
        encoding="utf-8"
    ) as archivo:

        archivo.write(
            f"[{fecha}] {mensaje}\n"
        )

# ==================================================
# ARCHIVOS PROCESADOS
# ==================================================

def cargar_procesados():

    if not Path(ARCHIVO_CONTROL).exists():
        return set()

    with open(
        ARCHIVO_CONTROL,
        "r",
        encoding="utf-8"
    ) as archivo:

        return set(
            linea.strip()
            for linea in archivo
            if linea.strip()
        )


def registrar_procesado(nombre_archivo):

    with open(
        ARCHIVO_CONTROL,
        "a",
        encoding="utf-8"
    ) as archivo:

        archivo.write(
            nombre_archivo + "\n"
        )

# ==================================================
# EVENTO
# ==================================================

class MiHandler(FileSystemEventHandler):

    def on_created(self, event):

        if event.is_directory:
            return

        if not event.src_path.lower().endswith(".pdf"):
            return

        nombre_archivo = Path(
            event.src_path
        ).name

        procesados = cargar_procesados()

        if nombre_archivo in procesados:

            print(
                f"\n⚠ ARCHIVO YA PROCESADO: {nombre_archivo}"
            )

            escribir_log(
                f"ARCHIVO YA PROCESADO: {nombre_archivo}"
            )

            return

        print("\n" + "=" * 50)
        print("NUEVO PDF DETECTADO")
        print(nombre_archivo)
        print("=" * 50)

        escribir_log(
            f"PDF DETECTADO: {nombre_archivo}"
        )

        try:

            inicio = time.time()

            subprocess.run(
                ["python", MAIN_SCRIPT],
                check=True
            )

            fin = time.time()

            segundos = round(
                fin - inicio,
                2
            )

            registrar_procesado(
                nombre_archivo
            )

            escribir_log(
                f"PROCESADO CORRECTAMENTE: {nombre_archivo} | Tiempo: {segundos} segundos"
            )

            print(
                f"✓ PROCESADO CORRECTAMENTE ({segundos} segundos)"
            )

        except Exception as e:

            escribir_log(
                f"ERROR PROCESANDO {nombre_archivo}: {str(e)}"
            )

            print(
                f"❌ ERROR: {e}"
            )

# ==================================================
# INICIO
# ==================================================

observer = Observer()

observer.schedule(
    MiHandler(),
    CARPETA_VIGILADA,
    recursive=False
)

observer.start()

print("=" * 60)
print("SISTEMA DE MONITOREO ACTIVO")
print("=" * 60)
print("Carpeta vigilada:")
print(CARPETA_VIGILADA)
print("=" * 60)

escribir_log(
    "WATCHER INICIADO"
)

try:

    while True:
        time.sleep(1)

except KeyboardInterrupt:

    observer.stop()

    escribir_log(
        "WATCHER DETENIDO"
    )

observer.join()