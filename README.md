# Sistema de Filmes

Sistema em Python para gerenciamento de filmes e gêneros, com menu em console e persistência em PostgreSQL.

## Funcionalidades

- CRUD completo da tabela auxiliar de gêneros
- CRUD completo da tabela principal de filmes
- Seleção de gênero no cadastro e na alteração de filmes
- Pesquisa avançada com mais de um filtro
- Gráfico comparando os filmes por gênero, aberto em página web local
- Geração de página web com a listagem dos filmes
- Backup dos dados da tabela principal em CSV ou JSON

## Estrutura do projeto

- `main.py`: menu principal da aplicação
- `config.py`: conexão com o PostgreSQL e criação das tabelas
- `generos/crud.py`: CRUD da tabela auxiliar `generos`
- `operacoes/`: operações da tabela principal `filmes`

## Requisitos

- Python 3.8 ou superior
- PostgreSQL acessível pela configuração definida em `config.py`
- Bibliotecas Python: `rich` e `psycopg2`

## Execução

Use o Python do seu ambiente virtual, se houver:

```powershell
\.venv\Scripts\python.exe main.py
```

Ou, se o ambiente virtual já estiver ativado:

```powershell
python main.py
```

Ao iniciar, o sistema tenta criar as tabelas automaticamente e exibe o menu principal.

## Menu principal

1. Gerenciar gêneros
2. Incluir filme
3. Listar filmes
4. Alterar filme
5. Excluir filme
6. Pesquisa avançada
7. Gráfico por gênero
8. Gerar página web
9. Backup dos dados

## Observações

- A tabela `filmes` guarda o título do filme no campo `titulo`.
- O gráfico não gera imagem PNG: ele cria um arquivo HTML local e abre no navegador.
- A página web dos filmes também é gerada em HTML local.
- O backup pode ser salvo em `backup_filmes.csv` ou `backup_filmes.json`.

## Configuração do banco

As credenciais do banco estão em `config.py` na variável `DB_CONFIG`. Ajuste os dados do PostgreSQL se necessário.

## Dependências

Instalação básica:

```powershell
python -m pip install rich psycopg2-binary
```

Se preferir, use um ambiente virtual antes de instalar as dependências.
