"""Geracao de figuras do report-generator - acabamento visual contemporaneo
(padrao Office/Power BI) aplicado NA GERACAO: qualquer execucao do projeto
produz graficos modernos, nao e maquiagem de vitrine.

O que muda em relacao ao default da biblioteca:
- titulos limpos derivados dos dados (nome cru da coluna vira rotulo legivel;
  pergunta longa vira titulo curto + o texto completo no subtitulo);
- paleta unica e atual, tipografia do sistema, grade leve, sem bordas duras;
- contagens rotuladas nas barras (o numero lido sem precisar do eixo);
- barras agregadas e ordenadas (categoria nao e linha individual).
"""
import pandas as pd
import plotly.graph_objects as go

PALETA = ["#264653", "#2A9D8F", "#E9C46A", "#F4A261", "#E76F51", "#118DFF", "#7FB3D5"]
FONTE = dict(family="Segoe UI, Inter, Arial, sans-serif", color="#1F2A37")

_ROTULOS = {
    "âge ?": "Idade dos respondentes",
    "Sexe?": "Sexo dos respondentes",
    "Situation familiale?": "Situação familiar",
    "Quel est votre profession ?": "Profissão",
    "Quel est votre niveau d'éducation ?": "Nível de educação",
    "Quel est votre revenu net mensuel ( en dinars tunisien) / ou de votre ménage ?":
        "Revenu net mensuel (dinars tunisiens)",
}

def _rotulo(coluna):
    if coluna in _ROTULOS:
        return _ROTULOS[coluna]
    limpo = " ".join(str(coluna).replace("?", "").split())
    return limpo[:57].rsplit(" ", 1)[0] + "…" if len(limpo) > 58 else limpo

def _base(fig, titulo, subtitulo=None):
    fig.update_layout(
        template="plotly_white",
        title=dict(text=f"<b>{titulo}</b>" + (f"<br><span style='font-size:12px;color:#5B6B7B'>{subtitulo}</span>" if subtitulo else ""),
                   x=0.01, xanchor="left", font=dict(size=17, color="#12212E")),
        font=FONTE, paper_bgcolor="white", plot_bgcolor="white",
        margin=dict(l=56, r=24, t=72, b=48), bargap=0.32,
        xaxis=dict(showgrid=False, linecolor="#D5DCE4", tickfont=dict(size=12), title_font=dict(size=12, color="#5B6B7B")),
        yaxis=dict(gridcolor="#E7ECF1", linecolor="white", tickfont=dict(size=12),
                   title=dict(text="Respondentes", font=dict(size=12, color="#5B6B7B"))),
        showlegend=False,
    )
    return fig

def _grafico_categorias(df, coluna, indice):
    contagem = df[coluna].astype(str).value_counts()
    titulo = _rotulo(coluna)
    subtitulo = str(coluna) if titulo != str(coluna) and len(str(coluna)) > 30 else None
    fig = go.Figure(go.Bar(
        x=contagem.index, y=contagem.values,
        marker=dict(color=PALETA[indice % len(PALETA)]),
        text=contagem.values, textposition="outside",
        textfont=dict(size=13, color="#12212E"),
        hovertemplate="%{x}: %{y} respondentes<extra></extra>",
    ))
    return _base(fig, titulo, subtitulo)

def create_figures(df):
    figures = []
    demographic_cols = ['âge ?', 'Sexe?', 'Situation familiale?', 'Quel est votre profession ?',
                        "Quel est votre niveau d'éducation ?"]
    for col in demographic_cols:
        if col in df.columns:
            figures.append(_grafico_categorias(df, col, len(figures)))
    income_col = 'Quel est votre revenu net mensuel ( en dinars tunisien) / ou de votre ménage ?'
    if income_col in df.columns:
        figures.append(_grafico_categorias(df, income_col, len(figures)))
    return figures
