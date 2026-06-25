from rich.prompt import Prompt
from rich import print as rprint
from config import conectar
from operacoes.listar import listar

def excluir():
    listar()
    id_filme = Prompt.ask("\nID do filme a excluir")
    conn = conectar()
    cur  = conn.cursor()
    try:
        cur.execute("DELETE FROM filmes WHERE id = %s", (id_filme,))
        if cur.rowcount == 0:
            rprint("[red]Filme não encontrado.[/red]")
        else:
            conn.commit()
            rprint("[green]Filme excluído![/green]")
    except Exception as e:
        conn.rollback()
        rprint(f"[red]Erro: {e}[/red]")
    finally:
        cur.close(); conn.close()
