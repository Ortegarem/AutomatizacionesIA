import subprocess

prompt = "Responde únicamente: HOLA"

resultado = subprocess.run(
    [
        r"C:\Users\Tico\AppData\Local\Programs\Ollama\ollama.exe",
        "run",
        "llama3.2:3b",
        prompt
    ],
    capture_output=True,
    text=True,
    encoding="utf-8"
)

print(resultado.stdout)