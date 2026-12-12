import json
filmes = [{"titulo": "Cidade de Deus", "nota": 10, "data_assistido": "2026-12-09"}, {"titulo": "Parasita", "nota": 8.5, "data_assistido": "2026-12-10"}]
with open("filmes.json", "w", encoding="utf-8") as arq:
    json.dump(filmes, arq, ensure_ascii=False, indent=2)
with open("filmes.json", "r", encoding="utf-8") as arq:
    carregados = json.load(arq)
print(carregados == filmes)
print(carregados[0]["titulo"])