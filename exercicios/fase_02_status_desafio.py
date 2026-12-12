if not assistido:
    selo = "pendente"
elif nota >= 9:
    selo = "obra-prima"
elif nota >= 6:
    selo = "bom"
else:
    selo = "ruim"
nota_valida = 0 <= nota <= 10