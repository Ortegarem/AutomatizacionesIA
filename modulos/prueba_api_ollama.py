import requests

respuesta = requests.post(
    "http://localhost:11434/api/generate",
    json={
        "model": "llama3.2:3b",
        "prompt": "Responde únicamente con EXITO",
        "stream": False
    }
)

print("Código HTTP:", respuesta.status_code)
print("Respuesta:")
print(respuesta.json()["response"])
