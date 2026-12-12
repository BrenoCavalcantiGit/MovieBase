def media_notas(notas):
    if not notas:
        return 0
    return sum(notas) / len(notas)
def test_media_basica():
    assert media_notas([2, 4, 6]) == 4
def test_media_uma_nota():
    assert media_notas([10]) == 10
def test_media_lista_vazia():
    assert media_notas([]) == 0
def test_media_com_decimais():
    assert media_notas([9.5, 8, 7.5, 6, 10]) == 8.2
