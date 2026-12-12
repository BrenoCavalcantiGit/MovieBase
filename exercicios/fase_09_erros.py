entrada = "abc"
try:
    ano = int(entrada)
except ValueError:
    ano = None
def ler_nota(texto):
    try:
        nota = float(texto.replace(",", "."))
    except ValueError:
        return None
    if 0 <= nota <= 10:
        return nota
    return None
print(ler_nota("8,5"), ler_nota("abc"), ler_nota("11"))
import json
try:
    with open("nao_existe.json", "r", encoding="utf-8") as arq:
        dados = json.load(arq)
except FileNotFoundError:
    dados = []
print(dados)

