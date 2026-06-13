import time
import subprocess
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

CARPETA_VIGILADA = r"C:\AutomatizacionesIA\entrada\facturas_pdf"

class MiHandler(FileSystemEventHandler):

    def on_created(self, event):

        if event.is_directory:
            return

        if event.src_path.lower().endswith(".pdf"):

            print("\n================================")
            print("PDF DETECTADO")
            print(event.src_path)
            print("================================")

            try:

                subprocess.run(
                    ["python", r"C:\AutomatizacionesIA\main.py"],
                    check=True
                )

                print("Proceso ejecutado correctamente")

            except Exception as e:

                print("Error:", e)

observer = Observer()
observer.schedule(
    MiHandler(),
    CARPETA_VIGILADA,
    recursive=False
)

observer.start()

print("=" * 60)
print("VIGILANDO CARPETA:")
print(CARPETA_VIGILADA)
print("=" * 60)

try:
    while True:
        time.sleep(1)

except KeyboardInterrupt:

    observer.stop()

observer.join()