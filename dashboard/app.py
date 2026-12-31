"""Painel de provas. Execute com python -m streamlit run dashboard/app.py."""
from html import escape
from pathlib import Path

import pandas as pd
import streamlit as st


ARQUIVO = Path(__file__).resolve().parents[1] / "data" / "dados_provas.csv"
CORTE_PADRAO = 6.0

ESTILO = """
<style>
.stApp{background:#f4f6fa;color:#172641}
[data-testid="stHeader"]{background:transparent}
[data-testid="stMainBlockContainer"]{max-width:1240px;padding:3.8rem 2rem 3rem}
[data-testid="stWidgetLabel"] p,[data-testid="stExpander"] summary p{color:#41536d;font-weight:600}
.stApp .react-aria-ComboBox [role="group"]{background:#fff;color:#172641;border-color:#cbd6e6}
.stApp .react-aria-ComboBox input,.stApp .react-aria-ComboBox button{color:#172641;background:transparent}
.stApp .react-aria-ComboBox svg{color:#3b5070}
.dv{color:#172641;font:15px/1.45 'Segoe UI',system-ui,sans-serif;font-variant-numeric:tabular-nums}
.dv *{box-sizing:border-box;overflow-wrap:anywhere}
.dv .banner{display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap;
background:#12254a;color:white;border-radius:14px;padding:18px 24px}
.dv .brand{display:flex;align-items:center;gap:14px}
.dv .icon{display:flex;align-items:end;justify-content:center;gap:4px;width:42px;height:42px;
background:#385acf;border-radius:11px;padding:10px;flex-shrink:0}
.dv .icon i{display:block;width:5px;background:white;border-radius:2px;height:55%}
.dv .icon i:nth-child(2){height:100%}.dv .icon i:last-child{height:78%}
.dv .banner h1{margin:0;padding:0;font:650 clamp(21px,3vw,30px)/1.25 'Segoe UI',system-ui,sans-serif;
color:white;letter-spacing:-.65px}.dv .banner span{color:#cad8f7;font-size:14px}
.dv .meta{display:flex;gap:10px;justify-content:space-between;flex-wrap:wrap;
color:#50617a;font-size:14px;margin:0 0 13px}
.dv .grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}
.dv .card{min-width:0;background:white;border-radius:14px;border:1px solid #dce3ed;
padding:18px 21px;box-shadow:0 2px 4px #23386604}
.dv .metric{display:grid;gap:5px;color:#50617a;font-size:14px;font-weight:600}
.dv .metric strong{color:#172641;font-size:33px;line-height:1.18;letter-spacing:-1px}
.dv small{display:block;color:#52627a;font-size:13px;font-weight:400}
.dv .main{background:#2849b5;border-color:#2849b5;color:#e5ebff}
.dv .main strong{color:white}.dv .main small{color:#e5ebff}
.dv .ok strong{color:#08715e}.dv .bad strong,.dv .below b{color:#ae500c}
.dv .body{display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,1fr);gap:16px;
margin:16px 0;align-items:start}
.dv .side{display:grid;gap:16px;min-width:0}
.dv h2{color:#172641;font:650 18px/1.35 'Segoe UI',system-ui,sans-serif;
letter-spacing:-.35px;padding:0;margin:0 0 5px}
.dv .legend{display:flex;gap:12px;flex-wrap:wrap;color:#52627a;font-size:12px;margin:14px 0}
.dv .legend span{display:flex;gap:6px;align-items:center}
.dv .swatch{width:9px;height:9px;background:#3355c9;border-radius:3px}
.dv .amber,.dv .below .bar{background:#dd7926}
.dv .dash{border-left:2px dashed #738099;height:12px}
.dv .list{max-height:510px;overflow:auto}
.dv .score,.dv .subject,.dv .freq{display:grid;gap:10px;align-items:center;font-size:14px;
grid-template-columns:34px 1.1fr 2fr 46px;min-height:39px}
.dv .score+.score{border-top:1px solid #e9eef4}.dv .score b,.dv .subject b,.dv .freq b{text-align:right}
.dv .place{color:#63748e}.dv .track{position:relative;background:#eff3f9;border-radius:4px;height:12px}
.dv .bar{display:block;height:100%;background:#3355c9;border-radius:4px}
.dv .marker{position:absolute;top:-5px;bottom:-5px;border-left:2px dashed #7888a3}
.dv .subject{grid-template-columns:1fr 1.45fr 44px}
.dv .freq{grid-template-columns:84px 1fr 32px;min-height:34px}.dv .freq .bar{background:#168575}
.dv .note{background:#e9f0ff;border-color:#cedbf7}.dv .note h2{color:#2546a3}
.dv .note p{font-size:15px;color:#243d66;margin:8px 0 0;line-height:1.5}
.dv .muted{margin:14px 0 0;line-height:1.55}
@media(max-width:900px){.dv .grid{grid-template-columns:1fr 1fr}.dv .body{grid-template-columns:1fr}}
@media(max-width:600px){[data-testid="stMainBlockContainer"]{padding:3.6rem .85rem 2rem}
.dv .grid{gap:8px}.dv .card,.dv .banner{padding:14px 12px}.dv .metric{font-size:13px}
.dv .metric strong{font-size:28px}.dv .score{grid-template-columns:25px 1fr 1fr 38px;gap:6px}
.dv .banner span{font-size:12px}.dv .icon{display:none}.dv small{font-size:12px}}
</style>
"""


def numero(x, casas=2):
    return f"{x:.{casas}f}".replace(".", ",")


def percentual(qtd, total):
    valor = qtd * 100 / total
    return numero(valor, 0 if valor.is_integer() else 1) + "%"


def ler_dados(caminho):
    dados = pd.read_csv(caminho, encoding="utf-8-sig", dtype=str, keep_default_na=False)
    dados.columns = dados.columns.str.strip().str.lower()
    if not {"aluno", "prova", "nota"}.issubset(dados.columns):
        raise ValueError("O CSV precisa das colunas aluno, prova e nota.")
    if dados.empty:
        raise ValueError("O arquivo está vazio. Inclua pelo menos uma nota.")
    for campo in ("aluno", "prova"):
        dados[campo] = dados[campo].str.strip()
    dados["nota"] = pd.to_numeric(
        dados["nota"].str.strip().str.replace(",", ".", regex=False), errors="coerce"
    )
    invalidas = (dados["aluno"].eq("") | dados["prova"].eq("") |
                 ~dados["nota"].between(0, 10).fillna(False))
    if invalidas.any():
        raise ValueError(f"Confira {invalidas.sum()} registro(s) com nome ou prova em branco "
                         "ou nota fora da escala de 0 a 10.")
    # O mesmo aluno mantém seu código mesmo quando o filtro muda.
    dados["codigo"] = [f"A{i + 1:02d}" for i in pd.factorize(dados["aluno"])[0]]
    return dados


def cartao(rotulo, valor, legenda, classe=""):
    return (f'<div class="card metric {classe}">{rotulo}<strong>{valor}</strong>'
            f'<small>{legenda}</small></div>')


def barra(valor, corte=None):
    marca = "" if corte is None else f'<i class="marker" style="left:{corte * 10}%"></i>'
    return (f'<div class="track"><i class="bar" style="width:{valor * 10}%"></i>'
            f'{marca}</div>')


def distribuicao(notas):
    faixas = [("0 a &lt; 4", notas.lt(4)), ("4 a &lt; 6", notas.ge(4) & notas.lt(6)),
              ("6 a &lt; 8", notas.ge(6) & notas.lt(8)), ("8 a 10", notas.ge(8))]
    return "".join(
        f'<div class="freq"><span>{nome}</span>{barra(10 * faixa.mean())}'
        f'<b>{faixa.sum()}</b></div>' for nome, faixa in faixas
    )


def painel(base, prova, corte, nomes):
    dados = base if prova is None else base.loc[base["prova"] == prova]
    notas = dados["nota"]
    n = len(notas)
    abaixo = int(notas.lt(corte).sum())
    media = notas.mean()
    alunos = dados["aluno"].nunique()
    assunto = escape(prova) if prova is not None else "Todas as provas"
    limite = numero(corte, 1)
    criterio = "Corte original" if corte == CORTE_PADRAO else "Simulação"
    diferenca = media - base["nota"].mean()
    legenda = "Escala de 0 a 10"
    if prova is not None:
        legenda = (f'{numero(abs(diferenca))} {"abaixo" if diferenca < 0 else "acima"} da média geral'
                   if abs(diferenca) >= 0.005 else "Igual à média geral")
    cards = "".join([
        cartao("Nota média", numero(media), legenda, "main"),
        cartao("Mediana", numero(notas.median()), f"De {numero(notas.min())} a {numero(notas.max())}"),
        cartao("Atingiram o corte", percentual(n - abaixo, n), f"{n - abaixo} de {n} notas", "ok"),
        cartao("Abaixo do corte", percentual(abaixo, n), f"{abaixo} de {n} notas", "bad"),
    ])

    # Cada linha da base vale uma nota. Só o ranking agrega as notas por aluno.
    ranking = dados.groupby("aluno" if nomes else "codigo", sort=False)["nota"].mean()
    ranking = ranking.sort_values(ascending=False, kind="stable")
    posicoes = ranking.rank(method="min", ascending=False).astype(int)
    linhas = []
    for aluno, valor in ranking.items():
        classe = "below" if valor < corte else ""
        linhas.append(f'<div class="score {classe}"><span class="place">{posicoes[aluno]}º</span>'
                      f'<span>{escape(aluno)}</span>{barra(valor, corte)}<b>{numero(valor)}</b></div>')

    medias = dados.groupby("prova")["nota"].mean().sort_values(ascending=False)
    materias = "".join(
        f'<div class="subject {"below" if media_p < corte else ""}"><span>{escape(nome)}</span>'
        f'{barra(media_p, corte)}<b>{numero(media_p)}</b></div>' for nome, media_p in medias.items()
    )
    if prova is None and abaixo:
        contagens = dados.loc[notas.lt(corte), "prova"].value_counts()
        destaques = ", ".join(escape(x) for x in contagens[contagens == contagens.max()].index)
        if len(contagens) == 1:
            texto = (f'{"A única nota" if abaixo == 1 else f"As {abaixo} notas"} abaixo de '
                     f'{limite} {"foi" if abaixo == 1 else "foram"} em <b>{destaques}</b>.')
        elif (contagens == contagens.max()).sum() == 1:
            texto = (f'Das {abaixo} notas abaixo de {limite}, <b>{contagens.max()}</b> '
                     f'foram em <b>{destaques}</b>, a maior contagem entre as provas.')
        else:
            texto = (f'<b>{destaques}</b> empataram com {contagens.max()} '
                     'registro(s) abaixo do corte por prova.')
    elif abaixo:
        texto = (f'Em <b>{assunto}</b>, {abaixo} de {n} notas ficaram abaixo de {limite}. '
                 f'A média geral de todas as provas é <b>{numero(base["nota"].mean())}</b>.')
    else:
        texto = f'Todas as notas da seleção atingiram o corte de {limite}.'
    contexto = (f'Cada nota representa {percentual(1, n)} da seleção. '
                'Considere o tamanho da amostra ao comparar os resultados.')
    saida = f"""
    <div class="dv">
      <div class="meta"><b>{assunto} · {n} {"nota" if n == 1 else "notas"} · {alunos} {"aluno" if alunos == 1 else "alunos"}</b>
      <span>{criterio} · Nota ≥ {limite}</span></div>
      <div class="grid">{cards}</div>
      <div class="body">
        <div>
          <div class="card">
            <h2>Ranking por média</h2><small>Uma média por aluno nas provas selecionadas.</small>
            <div class="legend"><span><i class="swatch"></i>Atingiu o corte</span>
            <span><i class="swatch amber"></i>Abaixo do corte</span><span><i class="dash"></i>Corte em {limite}</span></div>
            <div class="list">{''.join(linhas)}</div>
          </div>
          <small class="muted">Os indicadores contam notas individuais. O ranking agrupa notas pelo nome do aluno.
          Empates recebem a mesma posição.</small>
        </div>
        <div class="side">
          <div class="card"><h2>Média por prova</h2>{materias}</div>
          <div class="card"><h2>Distribuição das notas</h2><small>Quantidade de notas por faixa</small>{distribuicao(notas)}</div>
          <div class="card note"><h2>O que os dados mostram</h2><p>{texto}</p><p>{contexto}</p></div>
        </div>
      </div>
    </div>"""
    return saida, dados


def main():
    st.set_page_config(page_title="Desempenho em provas | João Vitor", layout="wide")
    st.html(ESTILO + """
    <div class="dv"><div class="banner">
      <div class="brand"><div class="icon"><i></i><i></i><i></i></div>
      <h1>Desempenho em provas</h1></div><span>João Vitor · Análise de dados</span>
    </div></div>""")
    try:
        base = ler_dados(ARQUIVO)
    except OSError:
        st.error("Confira se o painel está em dashboard/ e se data/dados_provas.csv está disponível.")
        return
    except (ValueError, UnicodeError) as erro:
        st.error(f"Não foi possível ler a base. {erro}")
        return

    esquerda, direita = st.columns([3, 1])
    prova = esquerda.selectbox("Prova", [None, *sorted(base["prova"].unique())],
                               format_func=lambda valor: valor if valor is not None else "Todas as provas")
    corte = direita.selectbox("Nota de corte", [5.0, 6.0, 7.0], index=1,
                              format_func=lambda valor: numero(valor, 1))
    nomes = st.session_state.get("mostrar_nomes", False)
    conteudo, dados = painel(base, prova, corte, nomes)
    st.html(conteudo)
    with st.expander("Consultar registros e opções de exibição"):
        st.toggle("Mostrar nomes no painel", key="mostrar_nomes")
        st.caption("Para compartilhar capturas, mantenha os nomes ocultos. O CSV original permanece inalterado.")
        campos = ["aluno" if nomes else "codigo", "prova", "nota"]
        if "data" in dados:
            campos.append("data")
        tabela = dados[campos].copy()
        tabela.columns = ["Aluno", "Prova", "Nota"] + (["Data"] if "data" in dados else [])
        if "Data" in tabela:
            datas = pd.to_datetime(tabela["Data"], format="%Y-%m-%d", errors="coerce")
            tabela["Data"] = datas.dt.strftime("%d/%m/%Y").fillna(tabela["Data"])
        tabela["Situação"] = dados["nota"].ge(corte).map({True: "Atingiu o corte", False: "Abaixo do corte"})
        st.dataframe(tabela, hide_index=True, width="stretch")


if __name__ == "__main__":
    main()
