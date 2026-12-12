import json
from datetime import date
def carregar():
    try:
        with open("filmes.json", "r", encoding="utf-8") as arq:
            return json.load(arq)
    except FileNotFoundError:
        return []
def salvar(filmes):
    with open("filmes.json", "w", encoding="utf-8") as arq:
        json.dump(filmes, arq, ensure_ascii=False, indent=2)
def adicionar(filmes, titulo, nota):
    filmes.append({
        "titulo": titulo,
        "nota": nota,
        "data_assistido": date.today().isoformat()
    })
def listar(filmes):
    for f in filmes:
        print(f"{f['titulo']} - {f['nota']}")
def menu():
    filmes = carregar()
    while True:
        print("1. Adicionar filme")
        print("2. Listar filmes")
        print("0. Sair")
        opcao = input("Escolha: ")
        if opcao == "1":
            titulo = input("Título: ")
            nota = float(input("Nota (0 a 10): ").replace(",", "."))
            adicionar(filmes, titulo, nota)
            salvar(filmes)
        elif opcao == "2":
            listar(filmes)
        elif opcao == "0":
            break
        else:
            print("Opção inválida")
if __name__ == "__main__":
    menu()
