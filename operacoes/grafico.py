from pathlib import Path
import html
import webbrowser

from rich import print as rprint
from config import conectar


def grafico():
    conn = conectar()
    cur = conn.cursor()
    cur.execute("""
        SELECT g.nome, ROUND(AVG(f.nota)::NUMERIC, 2), COUNT(f.id)
        FROM filmes f
        JOIN generos g ON g.id = f.id_genero
        GROUP BY g.nome
        ORDER BY AVG(f.nota) DESC
    """)
    rows = cur.fetchall()
    cur.close()
    conn.close()

    if not rows:
        rprint("[yellow]Sem dados para gerar página do gráfico.[/yellow]")
        return

    generos = [r[0] for r in rows]
    medias = [float(r[1]) for r in rows]
    qtds = [r[2] for r in rows]

    largura = 960
    altura = 520
    margem_x = 80
    margem_y = 70
    area_largura = largura - (margem_x * 2)
    area_altura = altura - (margem_y * 2)
    max_media = 10.0
    passo_x = area_largura / max(len(rows), 1)
    barra_largura = min(90, max(36, passo_x * 0.6))

    barras = []
    for indice, (genero, media, qtd) in enumerate(zip(generos, medias, qtds)):
        x_centro = margem_x + (indice + 0.5) * passo_x
        altura_barra = (media / max_media) * area_altura
        y_topo = margem_y + (area_altura - altura_barra)
        cor = "#2e86de" if media >= 7 else ("#f39c12" if media >= 6 else "#e74c3c")
        barras.append(
            f"""
            <g>
              <rect x="{x_centro - barra_largura / 2:.1f}" y="{y_topo:.1f}" width="{barra_largura:.1f}" height="{altura_barra:.1f}" rx="8" fill="{cor}" />
              <text x="{x_centro:.1f}" y="{y_topo - 10:.1f}" text-anchor="middle" fill="#f8f9fa" font-size="14" font-weight="700">{media:.2f}</text>
              <text x="{x_centro:.1f}" y="{margem_y + area_altura + 28}" text-anchor="middle" fill="#dfe6e9" font-size="14">{html.escape(genero)}</text>
              <text x="{x_centro:.1f}" y="{margem_y + area_altura + 48}" text-anchor="middle" fill="#b2bec3" font-size="12">{qtd} filme(s)</text>
            </g>
            """
        )

    y_meta = margem_y + area_altura - (7 / max_media) * area_altura
    svg = f"""
    <svg viewBox="0 0 {largura} {altura}" width="100%" height="{altura}" role="img" aria-labelledby="titulo descricao">
      <title id="titulo">Média de notas por gênero</title>
      <desc id="descricao">Página com gráfico de barras comparando a média de notas dos filmes por gênero.</desc>
      <rect width="100%" height="100%" fill="#101820" rx="24" />
      <text x="{largura / 2}" y="38" text-anchor="middle" fill="#ffffff" font-size="24" font-weight="700">Média de Notas por Gênero</text>
      <text x="{largura / 2}" y="60" text-anchor="middle" fill="#cfd8dc" font-size="13">Linha laranja: nota mínima boa (7.0)</text>
      <line x1="{margem_x}" y1="{y_meta:.1f}" x2="{largura - margem_x}" y2="{y_meta:.1f}" stroke="#f39c12" stroke-width="2" stroke-dasharray="8 6" />
      <text x="{largura - margem_x + 8}" y="{y_meta - 8:.1f}" fill="#f39c12" font-size="12">7.0</text>
      {''.join(barras)}
    </svg>
    """

    html_page = f"""<!DOCTYPE html>
<html lang="pt-br">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Gráfico de Filmes</title>
  <style>
    :root {{ color-scheme: dark; }}
    body {{ margin: 0; min-height: 100vh; display: grid; place-items: center; background: linear-gradient(135deg, #0b1320, #182230 55%, #0f1724); font-family: Arial, sans-serif; color: #fff; }}
    .card {{ width: min(1100px, calc(100vw - 32px)); padding: 24px; }}
    .caption {{ margin: 0 0 16px; color: #cfd8dc; text-align: center; }}
    .panel {{ background: rgba(16, 24, 32, 0.88); border: 1px solid rgba(255,255,255,0.08); border-radius: 24px; padding: 18px; box-shadow: 0 24px 80px rgba(0,0,0,0.35); }}
  </style>
</head>
<body>
  <main class="card">
    <p class="caption">Gráfico aberto como página web local, sem gerar imagem.</p>
    <section class="panel">
      {svg}
    </section>
  </main>
</body>
</html>"""

    caminho = Path("grafico_filmes.html")
    caminho.write_text(html_page, encoding="utf-8")
    webbrowser.open(caminho.resolve().as_uri())
    rprint(f"[green]Página do gráfico salva em '{caminho}' e aberta no navegador![/green]")