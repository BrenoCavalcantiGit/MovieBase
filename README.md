# MovieBase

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
MovieBase/
│
├── main.py
│
├── files/
│   ├── __init__.py
│   ├── armazenamento.py
│   ├── catalogo.py
│   ├── estatisticas.py
│   └── menu.py
│
├── fundamentos/
│   ├── fase_01_ficha.py
│   ├── fase_02_status.py
│   ├── fase_03_notas.py
│   ├── fase_04_busca.py
│   ├── fase_05_funcoes.py
│   ├── fase_06_dicionarios.py
│   ├── fase_07_textos_datas.py
│   ├── fase_08_json.py
│   ├── fase_09_erros.py
│   ├── fase_10_menu.py
│   └── test_fase_11_media.py
│
├── tests/
│   └── test_catalogo.py
│
├── .gitignore
└── README.md
