import requests
import random
import string

BASE_URL = "https://api.mail.tm"

def get_domain():
    r = requests.get(f"{BASE_URL}/domains")

    if r.status_code != 200:
        print("Erro ao buscar domínios")
        return None

    domains = r.json()["hydra:member"]

    if not domains:
        print("Nenhum domínio disponível")
        return None

    return domains[0]["domain"]

def criar_conta():
    domain = get_domain()

    if not domain:
        return None

    username = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    email = f"{username}@{domain}"

    senha = ''.join(random.choices(string.ascii_letters + string.digits, k=12))

    data = {
        "address": email,
        "password": senha
    }

    r = requests.post(f"{BASE_URL}/accounts", json=data)

    if r.status_code != 201:
        print("Erro ao criar conta:", r.text)
        return None

    token_res = requests.post(f"{BASE_URL}/token", json=data)

    if token_res.status_code != 200:
        print("Erro ao obter token:", token_res.text)
        return None

    token = token_res.json()["token"]

    return {
        "email": email,
        "senha": senha,
        "token": token
    }

def get_inbox(token):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{BASE_URL}/messages", headers=headers)

    if r.status_code == 200:
        return r.json()["hydra:member"]

    print("Erro inbox:", r.text)
    return []

def read_email(token, msg_id):
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{BASE_URL}/messages/{msg_id}", headers=headers)

    if r.status_code == 200:
        return r.json()

    print("Erro leitura:", r.text)
    return {}