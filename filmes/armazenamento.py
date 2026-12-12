import json

CAMINHO = "filmes.json"

def carregar(caminho=CAMINHO):
    try:
        with open(caminho, "r", encoding="utf-8") as arq:
            return json.load(arq)
    except FileNotFoundError:
        return []

def salvar(filmes, caminho=CAMINHO):
    with open(caminho, "w", encoding="utf-8") as arq:
        json.dump(filmes, arq, ensure_ascii=False, indent=2)