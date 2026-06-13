import subprocess

resultado = subprocess.run(
    [
        r"C:\Users\Tico\AppData\Local\Programs\Ollama\ollama.exe",
        "run",
        "llama3.2:3b",
        "Responde únicamente con la palabra EXITO"
    ],
    capture_output=True,
    text=True,
    encoding="utf-8"
)

print("SALIDA:")
print(resultado.stdout)

print("ERROR:")
print(resultado.stderr)

print("CODIGO:")
print(resultado.returncode)