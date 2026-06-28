from rich.prompt import Prompt
from rich import print as rprint
from config import conectar
from generos.crud import listar_generos

def incluir():
    rprint("\n[bold green]Incluir Filme[/bold green]")

    generos = listar_generos()
    if not generos:
        rprint("[red]Cadastre pelo menos um gênero antes de incluir filmes.[/red]")
        return

    choices = [str(g[0]) for g in generos]

    titulo  = Prompt.ask("Nome do filme")
    if not titulo.strip() or titulo.strip().isdigit():
        rprint("[red]Informe um nome de filme válido.[/red]")
        return
    ano     = Prompt.ask("Ano de lançamento")
    duracao = Prompt.ask("Duração (minutos)")
    nota    = Prompt.ask("Nota (0.0 a 10.0)")
    id_gen  = Prompt.ask("ID do gênero", choices=choices)

    conn = conectar()
    cur  = conn.cursor()
    try:
        cur.execute(
            """INSERT INTO filmes (titulo, ano, duracao, nota, id_genero)
               VALUES (%s, %s, %s, %s, %s) RETURNING id""",
            (titulo, int(ano), int(duracao), float(nota), int(id_gen))
        )
        novo_id = cur.fetchone()[0]
        conn.commit()
        rprint(f"[green]Filme cadastrado com ID {novo_id}![/green]")
    except Exception as e:
        conn.rollback()
        rprint(f"[red]Erro: {e}[/red]")
    finally:
        cur.close(); conn.close()
