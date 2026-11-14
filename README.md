# leis-br

**As 30 leis que um advogado brasileiro usa toda semana, em Markdown, só com o texto vigente, testadas contra as alterações mais recentes e atualizadas sozinhas toda segunda-feira.**

Feito para ler, pesquisar e, principalmente, para dar de contexto a IA (Claude, ChatGPT, Gemini, NotebookLM) sem que ela confunda artigo revogado com artigo em vigor.

> ⚠️ Texto informativo. Antes de citar em peça, confira no [Planalto](https://www.planalto.gov.br/ccivil_03/) — cada arquivo traz o link oficial no cabeçalho.

## O que tem aqui

| Pasta / arquivo | O que é |
| --- | --- |
| [`normas/`](normas/) | 30 normas em texto vigente: CF, CC, CPC, CP, CPP, LEP, CDC, ECA, Maria da Penha, Alimentos, CLT, Drogas, LGPD, Estatuto da OAB, Planos de Saúde e outras ([lista completa](#as-30-normas)) |
| [`provas.json`](provas.json) | As 28 "provas de atualização": trechos que **têm** de estar no texto (alterações de 2021 a 2026, cada uma conferida contra o texto da lei que alterou) e trechos revogados que **não podem** estar |
| [`catalogo/`](catalogo/) | Índices para achar qualquer norma fora do núcleo, com o caminho em cada acervo de origem: [`federal.csv`](catalogo/federal.csv) (172.931 normas), [`estadual-mg.csv`](catalogo/estadual-mg.csv) (91.533) e [`estadual-mt.csv`](catalogo/estadual-mt.csv) (26.179). O mapa do que cada acervo tem — inclusive súmulas, temas e atos da Receita e da Anvisa no ctresb — está em [`ACERVOS.md`](catalogo/ACERVOS.md) |
| [`RELATORIO.md`](RELATORIO.md) | A análise dos quatro repositórios avaliados e por que este compilado existe |
| [`relatorio-montagem.json`](relatorio-montagem.json) | Resultado da última montagem: fonte escolhida, commit de origem e resultado de cada prova |
| [`scripts/`](scripts/) | O montador (`montar.py`), o gerador do catálogo e da lista do núcleo |

## Por que não usar direto os acervos grandes

Testei quatro repositórios públicos que prometem "todas as leis do Brasil". Resumo da reconferência de 13/11/2026 (detalhes no [RELATORIO.md](RELATORIO.md)):

- **[ctresb/leis](https://github.com/ctresb/leis)** — o maior e o mais popular (2,8 mil estrelas): 1,2 milhão de arquivos, entre normas federais, estaduais, municipais, atos da Receita e da Anvisa e súmulas e temas do STF, STJ e TST. No texto federal, porém, errou **4 das 28 provas**: mostra **os arts. 757 a 802 do Código Civil (seguro) como vigentes**, revogados pela Lei 15.040/2024; não tem o **art. 1.035-A do CPC** (Lei 15.484/2026); traz a LGPD sem a **Agência Nacional de Proteção de Dados** (Lei 15.352/2026); e mantém o **art. 94 do Estatuto da Pessoa Idosa** antigo, que mandava aplicar a Lei 9.099 (mudou com a Lei 15.163/2025). Aqui ele entra como fonte de 2 normas do núcleo e de todos os catálogos.
- **[minutei-ai/leis](https://github.com/minutei-ai/leis)** — menor (≈ 100 mil arquivos federais), mas acertou todas as provas — na LGPD, só na edição consolidada que ele guarda em `federal/edicoes/`, porque o arquivo principal é uma versão antiga. Mantém o texto revogado **riscado** ao lado do vigente, como o Planalto — ótimo para humano, arriscado para IA.
- **[danalec/legalize-br](https://github.com/danalec/legalize-br)** — apesar do nome, é quase só **ementa** (sem texto integral) de atos municipais do RS e projetos de lei, e marca todas as 198 mil entradas como "vigente". Não serve para consulta.
- **[minutei-ai/precedentes](https://github.com/minutei-ai/precedentes)** — súmulas, temas e teses de 212 órgãos com situação (vigente/cancelada) e link para o BNP/CNJ. Bom; não entra aqui porque é jurisprudência, mas vale usar junto.

Este repositório pega o melhor de cada um: para cada norma, baixa a versão dos dois acervos de leis, **remove o texto revogado**, as notas editoriais do acervo, imagens embutidas e links, roda as provas e **só publica a versão que passa em todas**.

## Como funciona a atualização

Toda segunda-feira, 06:17 (Brasília), o robô em [`.github/workflows/atualizar.yml`](.github/workflows/atualizar.yml):

1. baixa só os ~60 arquivos do núcleo dos acervos de origem (15 segundos, sem clonar 30 GB);
2. gera o texto vigente e roda as provas;
3. **se qualquer prova falhar, não publica nada** — e o GitHub avisa o dono do repositório por e-mail;
4. se tudo passou, refaz os catálogos (baixa só a lista de arquivos dos dois acervos, alguns segundos) e, se algo mudou, faz o commit.

Para rodar na sua máquina: `python3 scripts/montar.py --remoto` (só Python 3, sem dependências).

## Como usar com IA

- **Claude / ChatGPT com acesso à web ou a arquivos:** aponte para o arquivo cru, por exemplo `https://raw.githubusercontent.com/aguillar2/leis-br/main/normas/cpc.md`, e peça para responder **só** com base nele, citando o artigo.
- **NotebookLM:** suba os arquivos de `normas/` como fontes (são 30 — cabem num caderno) e faça as perguntas ali; ele cita o trecho.
- **Projeto do Claude:** anexe as normas da sua área ao conhecimento do projeto.
- Instrução que funciona bem: *"Use apenas o texto da lei anexado. Se o artigo não estiver nele, diga que não encontrou. Cite artigo, parágrafo e inciso."*

## As 30 normas

CF/88 · Código Civil · CPC · Código Penal · CPP · LEP · CDC · ECA · Lei Maria da Penha · Lei de Alimentos (5.478/68) · Alimentos gravídicos (11.804/08) · Alienação parental (12.318/10) · Investigação de paternidade (8.560/92) · Juizados Especiais (9.099/95) · Bem de família (8.009/90) · LINDB · CLT · Lei de Drogas · Estatuto do Desarmamento · Crimes hediondos · Abuso de autoridade · Estatuto da Advocacia · LGPD · Marco Civil da Internet · Planos de saúde (9.656/98) · Estatuto da Pessoa Idosa · Estatuto da Pessoa com Deficiência · Lei do Inquilinato · Registros Públicos · Pacote Anticrime

Quer outra? Abra uma *issue* ou edite [`scripts/nucleo_gerar.py`](scripts/nucleo_gerar.py) — e, se puder, mande junto uma prova (um trecho de alteração recente) para `provas.json`.

## Créditos e licença

- Textos legais: atos oficiais, **não protegidos por direito autoral** (Lei 9.610/98, art. 8º, IV). Origem: Câmara dos Deputados, Senado Federal e Presidência da República, via os acervos abaixo.
- Acervos de origem, com todo o mérito da coleta: **[minutei-ai/leis](https://github.com/minutei-ai/leis)** (Minutei) e **[ctresb/leis](https://github.com/ctresb/leis)** (MIT, João Davi). Se você mantém um deles e prefere não ser usado como fonte, abra uma issue que eu retiro.
- Scripts deste repositório: [MIT](LICENSE).

Mantido por **Aguillar Augusto Pereira de Araújo** — advogado, OAB/MG 210.097 · [diligencia.adv.br](https://diligencia.adv.br)
