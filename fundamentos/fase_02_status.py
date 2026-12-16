if not assistido:
    status = "quero assistir"
elif nota >= 7:
    status = "recomendo"
elif nota >= 5:
    status = "regular"
else:
    status = "fraco"
nota_valida = 0 <= nota <= 10