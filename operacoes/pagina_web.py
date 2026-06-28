from html import escape

from rich import print as rprint
from config import conectar

def pagina_web():
    conn = conectar()
    cur  = conn.cursor()
    cur.execute("""
        SELECT f.id, f.titulo, g.nome, f.ano, f.duracao, f.nota
        FROM filmes f
        JOIN generos g ON g.id = f.id_genero
        ORDER BY f.nota DESC
    """)
    rows = cur.fetchall()
    cur.close(); conn.close()

    linhas_tabela = ""
    for row in rows:
        nota = float(row[5])
        faixa = "Excelente" if nota >= 8 else ("Bom" if nota >= 6 else "Atenção")
        cor  = "#18c29c" if nota >= 8 else ("#f7b731" if nota >= 6 else "#ff6b6b")
        linhas_tabela += f"""
        <tr>
          <td data-label="ID">{row[0]}</td>
          <td data-label="Título"><strong>{escape(str(row[1]))}</strong></td>
          <td data-label="Gênero"><span class="genre-pill">{escape(str(row[2]))}</span></td>
          <td data-label="Ano">{row[3]}</td>
          <td data-label="Duração">{row[4]} min</td>
          <td data-label="Nota"><span class="score" style="--score:{cor};">{row[5]} <small>{faixa}</small></span></td>
        </tr>"""

    total_filmes = len(rows)
    media_notas = (sum(float(row[5]) for row in rows) / total_filmes) if total_filmes else 0
    melhor_filme = rows[0] if rows else None
    pior_filme = rows[-1] if rows else None

    def resumo_card(titulo, valor, subtitulo):
        return f"""
        <article class="stat-card">
          <span>{escape(titulo)}</span>
          <strong>{escape(valor)}</strong>
          <small>{escape(subtitulo)}</small>
        </article>
        """

    destaque_topo = f"""
      <section class="hero-panel">
        <div class="hero-copy">
          <p class="eyebrow">Painel visual do acervo</p>
          <h1>Catálogo de Filmes</h1>
          <p class="lead">Uma vitrine com visual mais editorial para destacar títulos, notas e gêneros com leitura rápida.</p>
        </div>
        <div class="hero-stats">
          {resumo_card("Total de filmes", str(total_filmes), "Registros cadastrados no banco")}
          {resumo_card("Média geral", f"{media_notas:.2f}", "Indicador de qualidade do acervo")}
          {resumo_card("Melhor nota", f"{melhor_filme[5]:.1f}" if melhor_filme else "-", f"{melhor_filme[1]}" if melhor_filme else "Sem dados")}
        </div>
      </section>
    """

    destaque_secundario = f"""
      <section class="meta-grid">
        <article class="meta-card accent">
          <span>Primeiro do ranking</span>
          <strong>{escape(str(melhor_filme[1])) if melhor_filme else 'Sem dados'}</strong>
          <small>{escape(str(melhor_filme[2])) if melhor_filme else 'Nenhum filme encontrado'}</small>
        </article>
        <article class="meta-card">
          <span>Último do ranking</span>
          <strong>{escape(str(pior_filme[1])) if pior_filme else 'Sem dados'}</strong>
          <small>{escape(str(pior_filme[2])) if pior_filme else 'Nenhum filme encontrado'}</small>
        </article>
        <article class="meta-card">
          <span>Faixa dominante</span>
          <strong>{escape(rows[0][2]) if rows else 'N/A'}</strong>
          <small>Gênero do item mais bem avaliado</small>
        </article>
      </section>
    """

    tabela_secao = f"""
      <section class="table-shell">
        <div class="section-head">
          <h2>Ranking completo</h2>
          <p>{total_filmes} filme(s) organizados por nota, do maior para o menor.</p>
        </div>
        <div class="table-wrap">
          <table>
            <thead>
              <tr>
                <th>ID</th><th>Título</th><th>Gênero</th>
                <th>Ano</th><th>Duração</th><th>Nota</th>
              </tr>
            </thead>
            <tbody>{linhas_tabela if linhas_tabela else '<tr><td colspan="6"><div class="empty-state">Nenhum filme cadastrado para exibir.</div></td></tr>'}
            </tbody>
          </table>
        </div>
      </section>
    """

    html = f"""<!DOCTYPE html>
<html lang="pt-br">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Catálogo de Filmes</title>
  <style>
    :root {{
      color-scheme: dark;
      --bg-1: #07111f;
      --bg-2: #101c31;
      --panel: rgba(10, 18, 32, 0.82);
      --panel-strong: rgba(17, 28, 50, 0.96);
      --line: rgba(255, 255, 255, 0.08);
      --text: #eef3ff;
      --muted: #aeb9cf;
      --accent: #7dd3fc;
      --accent-2: #f7b731;
      --shadow: 0 30px 90px rgba(0, 0, 0, 0.45);
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      min-height: 100vh;
      color: var(--text);
      font-family: "Segoe UI", "Trebuchet MS", Arial, sans-serif;
      background:
        radial-gradient(circle at top left, rgba(125, 211, 252, 0.16), transparent 30%),
        radial-gradient(circle at top right, rgba(247, 183, 49, 0.12), transparent 26%),
        linear-gradient(135deg, var(--bg-1), var(--bg-2));
    }}
    body::before {{
      content: "";
      position: fixed;
      inset: 0;
      pointer-events: none;
      background-image: linear-gradient(rgba(255,255,255,0.03) 1px, transparent 1px), linear-gradient(90deg, rgba(255,255,255,0.03) 1px, transparent 1px);
      background-size: 42px 42px;
      mask-image: linear-gradient(to bottom, rgba(0,0,0,0.65), transparent 85%);
    }}
    .page {{
      width: min(1240px, calc(100vw - 32px));
      margin: 0 auto;
      padding: 32px 0 44px;
      position: relative;
      z-index: 1;
    }}
    .hero-panel, .table-shell, .meta-card, .stat-card {{
      background: var(--panel);
      border: 1px solid var(--line);
      box-shadow: var(--shadow);
      backdrop-filter: blur(18px);
    }}
    .hero-panel {{
      display: grid;
      grid-template-columns: 1.3fr 1fr;
      gap: 20px;
      padding: 28px;
      border-radius: 28px;
      margin-bottom: 22px;
      overflow: hidden;
      position: relative;
    }}
    .hero-panel::after {{
      content: "";
      position: absolute;
      inset: auto -120px -120px auto;
      width: 260px;
      height: 260px;
      border-radius: 50%;
      background: radial-gradient(circle, rgba(125, 211, 252, 0.18), transparent 68%);
    }}
    .eyebrow {{
      margin: 0 0 10px;
      color: var(--accent);
      letter-spacing: 0.18em;
      text-transform: uppercase;
      font-size: 0.76rem;
      font-weight: 700;
    }}
    h1 {{
      margin: 0;
      font-size: clamp(2.2rem, 4vw, 4.4rem);
      line-height: 0.95;
      letter-spacing: -0.04em;
    }}
    .lead {{
      max-width: 60ch;
      margin: 16px 0 0;
      color: var(--muted);
      font-size: 1.03rem;
      line-height: 1.65;
    }}
    .hero-actions {{
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
      margin-top: 18px;
    }}
    .chip {{
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 8px 12px;
      border-radius: 999px;
      background: rgba(255, 255, 255, 0.06);
      border: 1px solid rgba(255, 255, 255, 0.08);
      color: #dbe6ff;
      font-size: 0.9rem;
    }}
    .hero-stats {{
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 12px;
      align-content: stretch;
    }}
    .stat-card, .meta-card {{ border-radius: 22px; padding: 18px; }}
    .stat-card span, .meta-card span, .section-head p {{ color: var(--muted); }}
    .stat-card strong {{ display: block; margin: 12px 0 8px; font-size: 2rem; letter-spacing: -0.04em; }}
    .stat-card small {{ color: #dbe6ff; }}
    .meta-grid {{
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 14px;
      margin-bottom: 22px;
    }}
    .meta-card strong {{ display: block; margin: 10px 0 6px; font-size: 1.1rem; }}
    .meta-card.accent {{
      background: linear-gradient(135deg, rgba(125, 211, 252, 0.14), rgba(17, 28, 50, 0.92));
      border-color: rgba(125, 211, 252, 0.18);
    }}
    .table-shell {{
      border-radius: 28px;
      padding: 22px;
    }}
    .section-head {{
      display: flex;
      justify-content: space-between;
      gap: 12px;
      align-items: end;
      margin-bottom: 16px;
    }}
    .section-head h2 {{ margin: 0; font-size: 1.35rem; }}
    .section-head p {{ margin: 0; text-align: right; }}
    .table-wrap {{ overflow-x: auto; border-radius: 20px; border: 1px solid rgba(255,255,255,0.06); }}
    table {{ width: 100%; border-collapse: collapse; min-width: 760px; background: var(--panel-strong); }}
    thead th {{
      position: sticky;
      top: 0;
      z-index: 1;
      background: linear-gradient(180deg, rgba(15, 24, 39, 0.98), rgba(12, 21, 36, 0.98));
      color: #f5f8ff;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      font-size: 0.76rem;
      text-align: left;
      padding: 16px 18px;
      border-bottom: 1px solid rgba(255,255,255,0.08);
    }}
    tbody td {{
      padding: 16px 18px;
      border-bottom: 1px solid rgba(255,255,255,0.06);
      color: #e8eefb;
      vertical-align: middle;
    }}
    tbody tr:nth-child(even) {{ background: rgba(255,255,255,0.02); }}
    tbody tr:hover {{ background: rgba(125, 211, 252, 0.07); }}
    .genre-pill {{
      display: inline-flex;
      padding: 7px 12px;
      border-radius: 999px;
      background: rgba(125, 211, 252, 0.1);
      border: 1px solid rgba(125, 211, 252, 0.14);
      color: #dff6ff;
    }}
    .score {{
      display: inline-flex;
      align-items: baseline;
      gap: 8px;
      color: var(--score);
      font-weight: 800;
      letter-spacing: -0.03em;
    }}
    .score small {{
      padding: 3px 8px;
      border-radius: 999px;
      background: color-mix(in srgb, var(--score) 18%, transparent);
      color: #fff;
      font-size: 0.72rem;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.08em;
    }}
    .empty-state {{
      padding: 28px;
      text-align: center;
      color: var(--muted);
    }}
    @media (max-width: 980px) {{
      .hero-panel, .meta-grid {{ grid-template-columns: 1fr; }}
      .hero-stats {{ grid-template-columns: repeat(3, minmax(0, 1fr)); }}
      .section-head {{ align-items: start; flex-direction: column; }}
      .section-head p {{ text-align: left; }}
    }}
    @media (max-width: 720px) {{
      .page {{ width: min(100vw - 20px, 1240px); padding-top: 16px; }}
      .hero-panel, .table-shell {{ padding: 18px; border-radius: 22px; }}
      .hero-stats {{ grid-template-columns: 1fr; }}
      .stat-card strong {{ font-size: 1.65rem; }}
      .table-wrap {{ overflow: visible; }}
      table {{ min-width: 0; }}
      thead {{ display: none; }}
      tbody, tr, td {{ display: block; width: 100%; }}
      tbody tr {{
        margin-bottom: 14px;
        border: 1px solid rgba(255,255,255,0.08);
        border-radius: 18px;
        overflow: hidden;
      }}
      tbody td {{
        display: flex;
        justify-content: space-between;
        gap: 16px;
        padding: 12px 14px;
      }}
      tbody td::before {{
        content: attr(data-label);
        color: var(--muted);
        font-size: 0.78rem;
        text-transform: uppercase;
        letter-spacing: 0.08em;
      }}
    }}
  </style>
</head>
<body>
  <main class="page">
    {destaque_topo}
    {destaque_secundario}
    {tabela_secao}
  </main>
</body>
</html>"""

    caminho = "filmes.html"
    with open(caminho, "w", encoding="utf-8") as f:
        f.write(html)
    rprint(f"[green]Página salva em '{caminho}' — abra no navegador![/green]")
