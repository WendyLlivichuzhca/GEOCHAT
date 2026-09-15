"""
Prueba rapida de la conexion a la API de IA de RoadsNetworks (gpt-oss-120b) que
se agrego a GeoChat. Lee la key directo del .env del servidor -- no hay que
copiarla a mano -- y hace una consulta real de prueba.

Uso:
    python3 test_roads_api.py
"""
import os
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
try:
    from dotenv import load_dotenv
    load_dotenv(os.path.join(BASE_DIR, ".env"), override=True)
except ImportError:
    pass

import requests

key = os.getenv("ROADS_API_KEY")
base_url = os.getenv("ROADS_API_BASE_URL", "https://ia.roadsnetworks.com/v1").rstrip("/")
model = os.getenv("ROADS_API_MODEL", "gpt-oss-120b")

if not key:
    print("ERROR: ROADS_API_KEY no esta configurada en .env. No hay nada que probar.")
    sys.exit(1)

print(f"Probando conexion a {base_url} con el modelo '{model}' ...\n")

try:
    r = requests.post(
        f"{base_url}/chat/completions",
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
        json={
            "model": model,
            "reasoning_effort": "low",
            "max_tokens": 200,
            "messages": [
                {"role": "system", "content": "Responde siempre en español."},
                {"role": "user", "content": "Preséntate en una línea y confirma que la conexión funciona."},
            ],
        },
        timeout=40,
    )
except Exception as e:
    print(f"ERROR: no se pudo conectar - {type(e).__name__}: {e}")
    sys.exit(1)

print(f"Codigo de respuesta HTTP: {r.status_code}")

if r.status_code == 200:
    data = r.json()
    print("\nRespuesta del modelo:")
    print(" ", data["choices"][0]["message"]["content"])
    print("\nTokens usados:", data.get("usage"))
    print("\n✅ CONEXION OK -- la API de RoadsNetworks esta funcionando correctamente.")
else:
    print("\nRespuesta cruda del servidor:")
    print(" ", r.text[:500])
    print("\n❌ ALGO FALLO -- revisa el codigo de error de arriba.")
