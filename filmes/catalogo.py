from datetime import date

def ler_nota(texto):
    try:
        nota = float(texto.replace(",", "."))
    except ValueError:
        return None
    if 0 <= nota <= 10:
        return nota
    return None

def ler_ano(texto):
    try:
        ano = int(texto)
    except ValueError:
        return None
    if 1888 <= ano <= date.today().year:
        return ano
    return None
def adicionar(filmes, titulo, ano, genero, nota):
    filmes.append({
        "titulo": titulo,
        "ano": ano,
        "genero": genero,
        "nota": nota,
        "data_assistido": date.today().isoformat()
    })

def buscar(filmes, termo):
    termo = termo.strip().lower()
    achados = []
    for f in filmes:
        if termo in f["titulo"].lower():
            achados.append(f)
    return achados
