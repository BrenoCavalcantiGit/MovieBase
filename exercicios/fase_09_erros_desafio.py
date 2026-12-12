import json
def ler_ano(texto):
    try:
        ano = int(texto)
    except ValueError:
        return None

    if ano >= 1888:
        return ano
    return None


def carregar(caminho):
    try:
        with open(caminho, "r", encoding="utf-8") as arq:
            dados = json.load(arq)
            return dados
    except FileNotFoundError:
        return []
print(ler_ano("2002"))
print(ler_ano("abc"))
print(ler_ano("1800"))
series = carregar("series.json")
print(series)