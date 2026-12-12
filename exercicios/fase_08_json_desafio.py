import json
series = [{"titulo": "Dark", "temporadas": 3}, {"titulo": "Severance", "temporadas": 2}]
with open("series.json", "w", encoding="utf-8") as arq:
    json.dump(series, arq, ensure_ascii=False, indent=2)
with open("series.json", "r", encoding="utf-8") as arq:
    lidas = json.load(arq)
print(lidas[1]["titulo"])