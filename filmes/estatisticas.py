def media_notas(filmes):
    if not filmes:
        return 0
    soma = 0
    for f in filmes:
        soma += f["nota"]
    return soma / len(filmes)

def mais_comum(valores):
    contagem = {}
    for v in valores:
        contagem[v] = contagem.get(v, 0) + 1
    melhor = None
    for v in contagem:
        if melhor is None or contagem[v] > contagem[melhor]:
            melhor = v
    return melhor
def genero_favorito(filmes):
    generos = []
    for f in filmes:
        generos.append(f["genero"])
    return mais_comum(generos)

def decada_favorita(filmes):
    decadas = []
    for f in filmes:
        decadas.append(f["ano"] // 10 * 10)
    return mais_comum(decadas)

