import requests

URL_OLLAMA = "http://host.docker.internal:11434/api/generate"

def consultar_ia(prompt):

    payload = {
        "model": "llama3.2:3b",
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(
        URL_OLLAMA,
        json=payload,
        timeout=120
    )

    response.raise_for_status()

    return response.json()["response"]


