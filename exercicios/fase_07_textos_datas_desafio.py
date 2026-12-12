from datetime import date
titulo = "  tropa de elite "
limpo = titulo.strip().title()
print(limpo)
tem_tropa = "tropa" in titulo.lower()
print(tem_tropa)
texto_data = "2025-03-07"
data = date.fromisoformat(texto_data)
print(data.strftime("%d/%m/%Y"))