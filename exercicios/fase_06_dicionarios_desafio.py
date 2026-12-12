serie = {
    "titulo": "Dark",
    "temporadas": 3,
    "nota": 9
}
serie["nota"] = 8.5
serie["assistida"] = True
criador = serie.get("criador", "desconhecido")
print(f'{serie["titulo"]}: {serie["nota"]}')