import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from rich.console import Console
from rich import print as rprint
from config import conectar

console = Console()

def grafico():
    conn = conectar()
    cur  = conn.cursor()
    cur.execute("""
        SELECT g.nome, ROUND(AVG(f.nota)::NUMERIC, 2), COUNT(f.id)
        FROM filmes f
        JOIN generos g ON g.id = f.id_genero
        GROUP BY g.nome
        ORDER BY AVG(f.nota) DESC
    """)
    rows = cur.fetchall()
    cur.close(); conn.close()

    if not rows:
        rprint("[yellow]Sem dados para gerar gráfico.[/yellow]")
        return

    generos = [r[0] for r in rows]
    medias  = [float(r[1]) for r in rows]
    qtds    = [r[2] for r in rows]

    fig, ax = plt.subplots(figsize=(10, 5))
    bars = ax.bar(generos, medias, color="steelblue")

    for bar, qtd, media in zip(bars, qtds, medias):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.05,
            f"Nota: {media}\n({qtd} filme(s))",
            ha="center", va="bottom", fontsize=9
        )

    ax.set_title("Média de Notas por Gênero", fontsize=14, fontweight="bold")
    ax.set_xlabel("Gênero")
    ax.set_ylabel("Média de Nota")
    ax.set_ylim(0, 11)
    ax.axhline(y=7, color="orange", linestyle="--", label="Nota mínima boa (7)")
    ax.legend()
    plt.xticks(rotation=20, ha="right")
    plt.tight_layout()

    caminho = "grafico_filmes.png"
    plt.savefig(caminho)
    plt.close()
    rprint(f"[green]Gráfico salvo em '{caminho}'![/green]")
