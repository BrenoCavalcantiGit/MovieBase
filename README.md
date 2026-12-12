# filmes-cli

Programa de terminal em Python para registrar os filmes que você assistiu, buscar na coleção e ver estatísticas.

## O que ele faz

- Cadastra filmes com título, ano, gênero, nota e data em que foram assistidos
- Valida o que é digitado (nota de 0 a 10, ano válido)
- Busca por título, sem diferenciar maiúsculas
- Mostra nota média, gênero favorito e década favorita
- Salva tudo em um arquivo JSON

## Como rodar

```
python main.py
```

## Como testar

```
pip install pytest
python -m pytest
```

## Estrutura

```
filmes-cli/
  main.py
  filmes/
    armazenamento.py
    catalogo.py
    estatisticas.py
    menu.py
  tests/
    test_catalogo.py
  exercicios/
```

