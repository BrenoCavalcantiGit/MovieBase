def classificar_duracao(minutos):
    if minutos < 90:
        return "curto"
    elif minutos <= 149:
        return "médio"
    else:
        return "longo"
def test_duracao_curta():
    assert classificar_duracao(89) == "curto"
def test_duracao_limite_medio():
    assert classificar_duracao(90) == "médio"
def test_duracao_fim_medio():
    assert classificar_duracao(149) == "médio"
def test_duracao_longa():
    assert classificar_duracao(150) == "longo"