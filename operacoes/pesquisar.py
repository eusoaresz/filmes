from rich.table import Table
from rich.console import Console
from rich.prompt import Prompt
from rich import print as rprint
from config import conectar
from generos.crud import listar_generos

console = Console()

def pesquisar():
    rprint("\n[bold cyan]Pesquisa Avançada de Filmes[/bold cyan]")
    rprint("[dim]Deixe em branco para ignorar o filtro[/dim]\n")

    generos = listar_generos()
    choices_gen = [str(g[0]) for g in generos] + [""]
    id_gen  = Prompt.ask("Filtrar por ID de gênero (Enter para todos)", default="")

    nota_min = Prompt.ask("Nota mínima (0-10)", default="0")

    ano_min  = Prompt.ask("Ano a partir de", default="1900")

    conn = conectar()
    cur  = conn.cursor()

    sql = """
        SELECT f.id, f.titulo, g.nome, f.ano, f.duracao, f.nota
        FROM filmes f
        JOIN generos g ON g.id = f.id_genero
        WHERE f.nota >= %s AND f.ano >= %s
    """
    params = [float(nota_min), int(ano_min)]

    if id_gen:
        sql += " AND f.id_genero = %s"
        params.append(int(id_gen))

    sql += " ORDER BY f.nota DESC"

    cur.execute(sql, params)
    rows = cur.fetchall()
    cur.close(); conn.close()

    if not rows:
        rprint("[yellow]Nenhum filme encontrado com esses filtros.[/yellow]")
        return

    tabela = Table(title=f"Resultados da Pesquisa ({len(rows)} filme(s))")
    tabela.add_column("ID",       style="cyan",    justify="center")
    tabela.add_column("Título",   style="magenta")
    tabela.add_column("Gênero",   style="yellow")
    tabela.add_column("Ano",      justify="center")
    tabela.add_column("Duração",  justify="center")
    tabela.add_column("Nota",     justify="center", style="green")

    for row in rows:
        tabela.add_row(
            str(row[0]), row[1], row[2],
            str(row[3]), f"{row[4]} min", str(row[5])
        )
    console.print(tabela)
