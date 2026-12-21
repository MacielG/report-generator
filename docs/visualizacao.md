# Desenho de visualização — decisões (20/12/2026)

Veredito que rege esta camada (Guilherme): **trocar paleta não é elevar** — a referência Office/Power BI é o DESENHO do gráfico. Régua registrada: "o visual importa tanto quanto o interior — o cálculo importa muito, e o front importa bastante."

## Escolha da forma, por pergunta
| Dado | Pergunta | Forma | Por quê |
|---|---|---|---|
| Idade (numérico) | como se distribui? | Histograma com bins + linha da mediana anotada | distribuição pede forma da distribuição, não contagem por valor |
| Sexo (2 categorias) | qual a composição? | Rosca com % direto e total no centro | composição de um todo; legenda seria redundante |
| Renda (faixas ordenadas) | onde a amostra se concentra na escala? | Barras horizontais **na ordem da escala**, faixa modal destacada, rótulo contagem+% | ordenar por tamanho destruiria a escala; a história é a posição na escala |
| Profissão/educação/situação | o que lidera? | Barras horizontais ordenadas por valor, rótulo direto | comparação pede ranking legível |

## Composição (todas as figuras)
Título **afirma o achado calculado** (mediana, maioria, faixa modal) — nunca o nome cru da coluna; subtítulo carrega o contexto (n, intervalo, texto original quando útil); rótulos diretos substituem legenda; grade só no eixo de medida; zero chartjunk.
