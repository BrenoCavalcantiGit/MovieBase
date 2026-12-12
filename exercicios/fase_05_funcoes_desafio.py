def horas_minutos(duracao):
    horas = duracao // 60
    minutos = duracao % 60
    return f"{horas}h {minutos}min"
def e_longo(duracao):
    return duracao >= 150