# Desempenho em provas

**Python · pandas · Streamlit** &nbsp; / &nbsp; [Código do painel](dashboard/app.py) · [Dados](data/dados_provas.csv) · [Execução local](#execução-local)

Desenvolvi este painel para investigar duas perguntas. Em qual prova se concentram as notas abaixo de 6,0? Quantos resultados mudam de classificação se o corte passar para 7,0?

**As três notas abaixo de 6,0 foram em Matemática.** Ao elevar o corte para 7,0, apenas a nota 6,50 muda de grupo. Assim, a parcela que atinge o corte cai de 70% para 60%, uma queda de 10 pontos percentuais.

[![Painel com as dez notas, média de 6,85 e 70% dos resultados no corte de 6,0 ou acima dele](docs/imagens/visao-geral.webp)](docs/imagens/visao-geral.webp)

## O que muda com o filtro

| Seleção | Corte | Média | Mediana | Atingiram o corte | Abaixo do corte |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Todas as provas | 6,0 | 6,85 | 7,25 | 7 de 10 (70%) | 3 de 10 (30%) |
| Matemática | 6,0 | 5,00 | 4,50 | 1 de 4 (25%) | 3 de 4 (75%) |
| Todas as provas | 7,0 | 6,85 | 7,25 | 6 de 10 (60%) | 4 de 10 (40%) |

| Matemática · Corte de 6,0 | Todas as provas · Corte de 7,0 |
| :---: | :---: |
| [![Matemática com quatro notas, média de 5,00 e três registros abaixo do corte](docs/imagens/matematica.webp)](docs/imagens/matematica.webp) | [![Simulação com corte de 7,0 e seis das dez notas iguais ou superiores ao limite](docs/imagens/corte-7.webp)](docs/imagens/corte-7.webp) |

*Clique em uma imagem para ampliá-la.*

A diferença entre a média geral e a de Matemática foi de **1,85 ponto**. A disciplina tem só quatro registros, então cada nota representa 25 pontos percentuais dentro desse grupo. Seria preciso acompanhar outras turmas e avaliações para saber se a diferença se repete.

## Como interpretar o painel

- **Filtro de prova.** A escolha da disciplina atualiza os indicadores, o ranking, a distribuição e a tabela de registros.
- **Nota de corte.** O valor original é 6,0. As opções 5,0 e 7,0 simulam outros critérios. O corte altera a classificação e preserva os valores das notas.
- **Indicadores.** Cada linha válida do CSV conta como uma nota. O percentual abaixo do corte corresponde ao número de notas menores que o limite dividido pelo total de notas da seleção.
- **Ranking.** O painel calcula a média de cada aluno nas provas selecionadas. Médias iguais recebem a mesma posição. Nesta amostra, há uma nota por aluno, por isso o ranking geral compara resultados de provas diferentes.

## Dados e privacidade

O painel lê [dados_provas.csv](data/dados_provas.csv). As colunas obrigatórias são `aluno`, `prova` e `nota`. A coluna `data` é opcional. O painel sinaliza campos obrigatórios vazios e notas fora da escala de 0 a 10.

Os códigos como `A01` substituem os nomes na tela. Essa opção mantém o CSV original intacto. Para publicar uma base com dados reais, remova os identificadores pessoais também no arquivo de origem.

## Execução local

Use Git e Python 3.11. No PowerShell, execute os comandos abaixo. Se você já clonou o repositório, abra a pasta do projeto e comece na criação do ambiente virtual.

```powershell
git clone https://github.com/JoaoKDS/analise-desempenho-provas.git
Set-Location analise-desempenho-provas
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run dashboard/app.py
```

Abra o endereço indicado em `Local URL` e mantenha o terminal aberto. Para encerrar, pressione `Ctrl + C`.

O arquivo [requirements.txt](requirements.txt) inclui as dependências do painel e dos scripts de análise. Na raiz do projeto, use [analise.py](src/analise.py) para consultar os indicadores no terminal e [graficos.py](src/graficos.py) para gerar os gráficos com Matplotlib e Seaborn. Esses scripts usam a base completa, independentemente dos filtros do painel.

---

[João Vitor Krahembuhl dos Santos](https://github.com/JoaoKDS)
