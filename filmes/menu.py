from filmes.armazenamento import carregar, salvar
from filmes.catalogo import adicionar, buscar, ler_ano, ler_nota
from filmes.estatisticas import decada_favorita, genero_favorito, media_notas

def pedir(pergunta, leitor):
    while True:
        valor = leitor(input(pergunta))
        if valor is not None:
            return valor
        print("Valor inválido, tente de novo.")
def mostrar(filmes):
    for f in filmes:
        print(f"{f['titulo']} ({f['ano']}) - {f['genero']} - nota {f['nota']}")

def mostrar_estatisticas(filmes):
    if not filmes:
        print("Nenhum filme cadastrado ainda.")
        return
    print(f"Filmes: {len(filmes)}")
    print(f"Nota média: {media_notas(filmes):.1f}")
    print(f"Gênero favorito: {genero_favorito(filmes)}")
    print(f"Década favorita: {decada_favorita(filmes)}")
def menu():
    filmes = carregar()
    while True:
        print("1. Adicionar filme")
        print("2. Listar filmes")
        print("3. Buscar por título")
        print("4. Estatísticas")
        print("0. Sair")
        opcao = input("Escolha: ")
        if opcao == "1":
            titulo = input("Título: ").strip()
            ano = pedir("Ano: ", ler_ano)
            genero = input("Gênero: ").strip()
            nota = pedir("Nota (0 a 10): ", ler_nota)
            adicionar(filmes, titulo, ano, genero, nota)
            salvar(filmes)
        elif opcao == "2":
            mostrar(filmes)
        elif opcao == "3":
            mostrar(buscar(filmes, input("Buscar: ")))
        elif opcao == "4":
            mostrar_estatisticas(filmes)
        elif opcao == "0":
            break
        else:
            print("Opção inválida")

