titulos = ["Cidade de Deus", "Parasita", "Tropa de Elite"]
for titulo in titulos:
    print(titulo)
busca = "Parasita"
achou = False
for titulo in titulos:
    if titulo == busca:
        achou = True
print(f"Achou {busca}? {achou}")
