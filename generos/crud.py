# generos/crud.py  –  CRUD completo da tabela auxiliar (Gêneros)

from rich.console import Console
from rich.table import Table
from rich.prompt import Prompt
from rich import print as rprint
from config import conectar

console = Console()

def incluir_genero():
    rprint("\n[bold green]Incluir Gênero[/bold green]")
    nome = Prompt.ask("Nome do gênero")
    if not nome.strip():
        rprint("[red]Nome não pode ser vazio.[/red]")
        return
    conn = conectar()
    cur  = conn.cursor()
    try:
        cur.execute("INSERT INTO generos (nome) VALUES (%s) RETURNING id", (nome,))
        novo_id = cur.fetchone()[0]
        conn.commit()
        rprint(f"[green]Gênero cadastrado com ID {novo_id}![/green]")
    except Exception as e:
        conn.rollback()
        rprint(f"[red]Erro: {e}[/red]")
    finally:
        cur.close(); conn.close()

def listar_generos():
    conn = conectar()
    cur  = conn.cursor()
    cur.execute("SELECT id, nome FROM generos ORDER BY nome")
    rows = cur.fetchall()
    cur.close(); conn.close()

    tabela = Table(title="Gêneros Cadastrados")
    tabela.add_column("ID",    style="cyan",    justify="center")
    tabela.add_column("Nome",  style="magenta")
    for row in rows:
        tabela.add_row(str(row[0]), row[1])
    console.print(tabela)
    return rows

def alterar_genero():
    listar_generos()
    id_gen = Prompt.ask("\nID do gênero a alterar")
    conn = conectar()
    cur  = conn.cursor()
    cur.execute("SELECT id, nome FROM generos WHERE id = %s", (id_gen,))
    row = cur.fetchone()
    if not row:
        rprint("[red]Gênero não encontrado.[/red]")
        cur.close(); conn.close(); return
    novo_nome = Prompt.ask(f"Novo nome [{row[1]}]") or row[1]
    try:
        cur.execute("UPDATE generos SET nome=%s WHERE id=%s", (novo_nome, id_gen))
        conn.commit()
        rprint("[green]Gênero alterado com sucesso![/green]")
    except Exception as e:
        conn.rollback()
        rprint(f"[red]Erro: {e}[/red]")
    finally:
        cur.close(); conn.close()

def excluir_genero():
    listar_generos()
    id_gen = Prompt.ask("\nID do gênero a excluir")
    conn = conectar()
    cur  = conn.cursor()
    try:
        cur.execute("DELETE FROM generos WHERE id = %s", (id_gen,))
        if cur.rowcount == 0:
            rprint("[red]Gênero não encontrado.[/red]")
        else:
            conn.commit()
            rprint("[green]Gênero excluído![/green]")
    except Exception as e:
        conn.rollback()
        rprint(f"[red]Erro (verifique se há filmes vinculados): {e}[/red]")
    finally:
        cur.close(); conn.close()
