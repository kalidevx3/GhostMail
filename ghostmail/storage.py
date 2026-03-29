import json
import os

FILE = "session.json"

def salvar_dados(data):
    with open(FILE, "w") as f:
        json.dump(data, f)

def carregar_dados():
    if not os.path.exists(FILE):
        return None

    with open(FILE) as f:
        return json.load(f)