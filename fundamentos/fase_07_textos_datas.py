busca = "  CIDADE  "
titulo = "Cidade de Deus"
limpo = busca.strip().lower()
achou = limpo in titulo.lower()
from datetime import date
assistido_em = date(2026, 12, 9)
texto_data = assistido_em.isoformat()
print(assistido_em.strftime("%d/%m/%Y"))
volta = date.fromisoformat(texto_data)