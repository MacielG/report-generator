"""Camada de visualizacao do report-generator - DESENHO por pergunta.

Regra da casa (veredito de Guilherme, 20/12/2026): trocar paleta nao e elevar.
Cada tipo de dado ganha a forma que responde a sua pergunta, com titulo que
AFIRMA o achado calculado dos dados - nao o nome da coluna:

- DISTRIBUICAO NUMERICA (idade) -> histograma com bins, linha da mediana
  anotada; titulo afirma a concentracao (intervalo interquartil/mediana).
- COMPOSICAO (sexo, 2 categorias) -> rosca (donut) com percentuais diretos
  e o total no centro; titulo afirma o equilibrio/maioria medida.
- FAIXAS ORDENADAS (renda) -> barras horizontais NA ORDEM das faixas (nao
  por tamanho: a historia e a distribuicao ao longo da escala), rotulo com
  contagem e percentual, faixa modal destacada; titulo afirma a faixa modal.
- COMPARACAO CATEGORICA (profissao, educacao, situacao) -> barras
  horizontais ordenadas por valor, rotulo direto (contagem + %), sem legenda.

Zero chartjunk: sem legenda onde o rotulo direto resolve, grade so no eixo
de medida, hierarquia titulo > dados > eixos.
"""
import numpy as np
import pandas as pd
import plotly.graph_objects as go

COR = "#264653"; COR2 = "#2A9D8F"; DESTAQUE = "#E76F51"; CINZA = "#8A99A8"
PALETA = [COR, COR2, "#E9C46A", "#F4A261", DESTAQUE, "#118DFF"]
FONTE = dict(family="Segoe UI, Inter, Arial, sans-serif", color="#1F2A37")
INCOME = 'Quel est votre revenu net mensuel ( en dinars tunisien) / ou de votre ménage ?'

def _layout(fig, titulo, subtitulo=None, y_titulo=""):
    fig.update_layout(
        template="plotly_white",
        title=dict(text=f"<b>{titulo}</b>" + (f"<br><span style='font-size:12.5px;color:#5B6B7B'>{subtitulo}</span>" if subtitulo else ""),
                   x=0.0, xanchor="left", font=dict(size=17, color="#12212E")),
        font=FONTE, paper_bgcolor="white", plot_bgcolor="white",
        margin=dict(l=60, r=30, t=76, b=46), showlegend=False,
        xaxis=dict(showgrid=False, linecolor="#D5DCE4", tickfont=dict(size=12)),
        yaxis=dict(gridcolor="#E7ECF1", linecolor="white", tickfont=dict(size=12),
                   title=dict(text=y_titulo, font=dict(size=12, color="#5B6B7B"))),
    )
    return fig

def _fig_idade(df, col):
    valores = pd.to_numeric(df[col], errors="coerce").dropna()
    mediana = float(valores.median())
    q1, q3 = float(valores.quantile(0.25)), float(valores.quantile(0.75))
    fig = go.Figure(go.Histogram(x=valores, nbinsx=10, marker=dict(color=COR2, line=dict(color="white", width=0.6)),
                                 hovertemplate="%{x}: %{y} respondentes<extra></extra>"))
    fig.add_vline(x=mediana, line=dict(color=DESTAQUE, width=2, dash="dash"),
                  annotation_text=f"mediana: {mediana:.0f} anos", annotation_position="top right",
                  annotation_font=dict(color=DESTAQUE, size=12.5))
    return _layout(fig, f"Metade dos respondentes tem até {mediana:.0f} anos",
                   f"Distribuição das idades · 50% centrais entre {q1:.0f} e {q3:.0f} anos · n = {len(valores)}",
                   y_titulo="Respondentes")

def _fig_composicao(df, col, rotulo):
    c = df[col].astype(str).value_counts(); total = int(c.sum())
    maior = c.index[0]; pct = 100 * c.iloc[0] / total
    titulo = (f"{rotulo}: {maior} é a maior parte, com {pct:.0f}% da amostra" if pct > 55
              else f"{rotulo}: amostra dividida — {maior} com {pct:.0f}%")
    fig = go.Figure(go.Pie(labels=c.index, values=c.values, hole=0.58,
                           marker=dict(colors=PALETA[:len(c)], line=dict(color="white", width=2)),
                           textinfo="label+percent", textfont=dict(size=13.5),
                           hovertemplate="%{label}: %{value} (%{percent})<extra></extra>"))
    fig.add_annotation(text=f"<b>{total}</b><br>respostas", x=0.5, y=0.5, showarrow=False, font=dict(size=14, color="#12212E"))
    return _layout(fig, titulo, f"Composição da amostra por {rotulo.lower()} · n = {total}")

def _fig_faixas(df, col):
    c = df[col].astype(str).value_counts()
    def _min_faixa(rotulo):
        import re
        m = re.search(r'\d+', str(rotulo))
        return int(m.group()) if m else 0
    # ordem da ESCALA (menor faixa -> maior), lida de cima para baixo no grafico
    c = c.reindex(sorted(c.index, key=_min_faixa, reverse=True))
    total = int(c.sum()); modal = c.idxmax(); pct = 100 * c.max() / total
    cores = [DESTAQUE if i == modal else COR for i in c.index]
    fig = go.Figure(go.Bar(y=c.index, x=c.values, orientation="h",
                           marker=dict(color=cores),
                           text=[f"{v} · {100*v/total:.0f}%" for v in c.values], textposition="outside",
                           textfont=dict(size=13), hovertemplate="%{y}: %{x} respondentes<extra></extra>"))
    return _layout(fig, f"A faixa de renda mais comum é “{modal}” ({pct:.0f}% da amostra)",
                   "Distribuição por faixa de renda mensal (dinars tunisiens), na ordem da escala",
                   y_titulo="")

def _fig_comparacao(df, col, rotulo):
    c = df[col].astype(str).value_counts().sort_values()
    total = int(c.sum())
    fig = go.Figure(go.Bar(y=c.index, x=c.values, orientation="h", marker=dict(color=COR),
                           text=[f"{v} · {100*v/total:.0f}%" for v in c.values], textposition="outside",
                           textfont=dict(size=13), hovertemplate="%{y}: %{x} respondentes<extra></extra>"))
    return _layout(fig, f"{rotulo}: “{c.index[-1]}” lidera com {100*c.iloc[-1]/total:.0f}% da amostra",
                   f"Comparação entre categorias · n = {total}")

_ROT = {'Sexe?': 'Sexo', 'Situation familiale?': 'Situação familiar',
        'Quel est votre profession ?': 'Profissão', "Quel est votre niveau d'éducation ?": 'Nível de educação'}

def create_figures(df):
    figures = []
    if 'âge ?' in df.columns:
        figures.append(_fig_idade(df, 'âge ?'))
    for col in ['Sexe?', 'Situation familiale?', 'Quel est votre profession ?', "Quel est votre niveau d'éducation ?"]:
        if col in df.columns:
            if col == 'Sexe?':
                figures.append(_fig_composicao(df, col, _ROT[col]))
            else:
                figures.append(_fig_comparacao(df, col, _ROT.get(col, col)))
    if INCOME in df.columns:
        figures.append(_fig_faixas(df, INCOME))
    return figures
