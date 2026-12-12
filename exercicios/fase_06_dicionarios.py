filme = {
    "titulo": "Cidade de Deus",
    "diretor": "Fernando Meirelles",
    "ano": 2002,
    "duracao": 130,
    "genero": "Drama",
    "assistido": True,
    "nota": 9.5
}
print(filme["titulo"])
filme["nota"] = 10
filme["data_assistido"] = "2026-12-09"
outro = {"titulo": "Parasita", "genero": "Suspense", "nota": 8.5, "assistido": True}
filmes = [filme, outro]
for f in filmes:
    print(f["titulo"], f["nota"])
print(outro.get("diretor", "desconhecido"))