from filmes.catalogo import buscar, ler_nota
from filmes.estatisticas import decada_favorita, genero_favorito, media_notas

def test_ler_nota_aceita_virgula():
    assert ler_nota("8,5") == 8.5

def test_ler_nota_rejeita_invalidos():
    assert ler_nota("abc") is None
    assert ler_nota("11") is None

def test_buscar_ignora_maiusculas_e_espacos():
    filmes = [{"titulo": "Cidade de Deus"}, {"titulo": "Parasita"}]
    assert buscar(filmes, "  CIDADE ") == [{"titulo": "Cidade de Deus"}]
def test_estatisticas():
    filmes = [
        {"ano": 2002, "genero": "Drama", "nota": 10},
        {"ano": 2005, "genero": "Drama", "nota": 8},
        {"ano": 2019, "genero": "Suspense", "nota": 6},
    ]
    assert media_notas(filmes) == 8
    assert genero_favorito(filmes) == "Drama"
    assert decada_favorita(filmes) == 2000

def test_lista_vazia():
    assert media_notas([]) == 0
