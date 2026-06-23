(# Copa26 - Gerenciador de Seleções)

Pequeno programa em Python para gerenciar um cadastro de seleções (CRUD) via uma API REST.

**Funcionalidades**
- Listar seleções cadastradas
- Incluir nova seleção
- Pesquisar seleção por ID
- Alterar dados de uma seleção
- Excluir seleção

**Requisitos**
- Python 3.8+ (o projeto foi testado com Python 3.14)
- Node.js + npm (para rodar o `json-server` de teste)

**Dependências principais**
- Python: `requests`, `rich`
- Node: `request` (usado pelos scripts de teste)
- Dev (opcional): `json-server` para fornecer um backend REST local

**Configuração rápida**
1. Instale dependências Python (no ambiente escolhido):

```powershell
C:/Users/Admin/AppData/Local/Python/pythoncore-3.14-64/python.exe -m pip install requests rich
```

2. Instale dependências Node e dev (se ainda não instalou):

```bash
npm install
```

3. Inicie um backend de teste (`json-server`):

```bash
npm run start:json
```

O `json-server` já está configurado para servir `db.json` na porta `3000` e disponibiliza o endpoint `/selecoes` usado pelo programa.

4. Execute o programa:

```powershell
C:/Users/Admin/AppData/Local/Python/pythoncore-3.14-64/python.exe main.py
```

Ao abrir, escolha as opções do menu para executar as operações CRUD. Se o backend não estiver rodando, chamadas HTTP irão falhar (ConnectionError).

**Arquivo de configuração**
- O endpoint da API está em `config.py` (variável `API_URL`). Ajuste se necessário.

**Testes rápidos**
- Abra no navegador: http://localhost:3000/selecoes
- Ou execute o script Node de teste (se existir): `node test_request.js`

Se quiser, posso adicionar um `requirements.txt` e um `package-lock.json`, ou preencher `db.json` com mais exemplos.

