# operacoes/alterar.py  –  UPDATE de filmes

from rich.prompt import Prompt
from rich import print as rprint
from config import conectar
from operacoes.listar import listar
from generos.crud import listar_generos

def alterar():
    listar()
    id_filme = Prompt.ask("\nID do filme a alterar")

    conn = conectar()
    cur  = conn.cursor()
    cur.execute("SELECT id, titulo, ano, duracao, nota, id_genero FROM filmes WHERE id = %s", (id_filme,))
    row = cur.fetchone()
    if not row:
        rprint("[red]Filme não encontrado.[/red]")
        cur.close(); conn.close(); return

    rprint("\n[bold yellow]Deixe em branco para manter o valor atual[/bold yellow]")

    generos = listar_generos()
    choices = [str(g[0]) for g in generos]

    titulo  = Prompt.ask(f"Título [{row[1]}]")   or row[1]
    ano     = Prompt.ask(f"Ano [{row[2]}]")       or row[2]
    duracao = Prompt.ask(f"Duração [{row[3]}]")   or row[3]
    nota    = Prompt.ask(f"Nota [{row[4]}]")      or row[4]
    id_gen  = Prompt.ask(f"ID gênero [{row[5]}]", choices=choices) or row[5]

    try:
        cur.execute(
            """UPDATE filmes
               SET titulo=%s, ano=%s, duracao=%s, nota=%s, id_genero=%s
               WHERE id=%s""",
            (titulo, int(ano), int(duracao), float(nota), int(id_gen), id_filme)
        )
        conn.commit()
        rprint("[green]Filme alterado com sucesso![/green]")
    except Exception as e:
        conn.rollback()
        rprint(f"[red]Erro: {e}[/red]")
    finally:
        cur.close(); conn.close()
