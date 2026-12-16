def media(notas):
    return sum(notas) / len(notas)
print(media([2, 4, 6]))
def classificar(nota):
    if nota >= 7:
        return "recomendo"
    elif nota >= 5:
        return "regular"
    else:
        return "fraco"
def existe(titulos, busca):
    for titulo in titulos:
        if titulo == busca:
            return True
    return False
print(classificar(media([9.5, 8, 7.5])))
