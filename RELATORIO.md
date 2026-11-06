# Relatório — quatro acervos de leis em Markdown, testados

Análise feita em **05/11/2026**. Commits avaliados: minutei-ai/leis `0cee452`, ctresb/leis `c9f21b4`, danalec/legalize-br `HEAD de 19/04/2026`, minutei-ai/precedentes `HEAD de 05/11/2026`.

## Veredito em uma linha

| Repositório | Veredito | Por quê |
| --- | --- | --- |
| [ctresb/leis](https://github.com/ctresb/leis) | 🟡 Usar com conferência | O mais completo e o mais popular (2,1 mil estrelas). Errou 2 de 16 provas: mostra o capítulo de seguro do CC como vigente e não tem o filtro de relevância do REsp no CPC |
| [minutei-ai/leis](https://github.com/minutei-ai/leis) | 🟢 Melhor texto | Acertou 15 de 15 provas. Cobre menos e traz o texto revogado riscado junto do vigente |
| [danalec/legalize-br](https://github.com/danalec/legalize-br) | 🔴 Não usar | Quase só ementas, sem texto integral; todas as entradas marcadas "vigente" |
| [minutei-ai/precedentes](https://github.com/minutei-ai/precedentes) | 🟢 Bom para súmulas e temas | Situação (vigente/cancelada) correta nos testes, com link para o BNP/CNJ |

## Números

| | ctresb/leis | minutei-ai/leis | danalec/legalize-br | minutei-ai/precedentes |
| --- | ---: | ---: | ---: | ---: |
| Estrelas / forks | 2,1 mil / 339 | 0 / 0 | 2 / 0 | 2 / 0 |
| Primeiro commit | — (histórico datado pela norma) | 20/10/2026 | — (histórico datado pela norma) | — |
| Último commit | 02/11/2026 | 05/11/2026 | 19/04/2026 | 05/11/2026 |
| Tamanho (arquivos) | ≈ 30 GB | ≈ 3 GB | ≈ 0,8 GB | ≈ 0,5 GB |
| Normas federais (catálogo) | 169.639 | 96.506 | — | — |
| Leis ordinárias federais | 16.551 | 6.507 | — | — |
| Arquivos estaduais MG / MT | 129.141 / 26.359 | 65.933 / 338 | — | — |
| Licença | MIT | não declarada | BSD-3 | não declarada |

"Poucas estrelas" vale para três dos quatro. O ctresb é o contrário: popular, com 16 *pull requests* abertos.

## As provas

Cada prova é um trecho que **tem** de estar no texto vigente (alteração recente) ou um trecho revogado que **não pode** aparecer como vigente.

| Prova | Lei que alterou | ctresb | minutei |
| --- | --- | :---: | :---: |
| LEP, art. 112, caput — progressão com 1/6 | 15.402/2026 | ✅ | ✅ |
| LEP, art. 112, I — 25% primário com violência | 15.402/2026 | ✅ | ✅ |
| LEP, art. 112, V — 70% hediondo (e **não** 40%) | 15.358/2026 | ✅ | ✅ ¹ |
| LEP, art. 126, § 9º — remição em domiciliar | 15.402/2026 | ✅ | ✅ |
| CP, art. 103, p. único — decadência 12 meses | 15.438/2026 | ✅ | ✅ |
| CPP, art. 38, § 2º — decadência 12 meses | 15.438/2026 | ✅ | ✅ |
| Maria da Penha, art. 16-A | 15.438/2026 | ✅ | ✅ |
| CPC, art. 1.035-A — relevância do REsp | 15.484/2026 | ❌ ausente | ✅ |
| **CC, arts. 757–802 — seguro, revogados** | 15.040/2024 | ❌ **aparece como vigente** | ✅ |
| CP, art. 121-A — feminicídio | 14.994/2024 | ✅ | ✅ |
| Maria da Penha, art. 24-A — pena 2 a 5 anos | 14.994/2024 | ✅ | ✅ |
| CPC, art. 63, § 1º — foro de eleição | 14.879/2024 | ✅ | ✅ |
| CC, art. 1.584, § 2º — guarda e violência | 14.713/2023 | ✅ | ✅ |
| CP, art. 147-A — perseguição | 14.132/2021 | ✅ | ✅ |
| CDC, art. 54-A — superendividamento | 14.181/2021 | ✅ | ✅ |
| Lei 8.560/92, art. 2º-A, § 2º — DNA em parentes | 14.138/2021 | ✅ | — (não tem a lei) |

¹ Só depois da limpeza. No arquivo original o minutei traz `~~V - 40% (quarenta por cento)…~~` logo acima do inciso vigente. Para quem lê, é claro; para uma IA, pode virar "40% ou 70%". Este compilado remove o riscado.

### Os dois erros do ctresb, em detalhe

1. **Código Civil, contrato de seguro.** O arquivo traz os arts. 757 a 802 inteiros, cada um com a nota *"(Vide Lei nº 15.040, de 9/12/2024)"*. A Lei 15.040/2024 revogou todos eles (e o art. 206, § 1º, II), com vigência em 10/12/2025 ([Senado, ficha da norma](https://legis.senado.leg.br/norma/39893545)). Uma IA alimentada por esse arquivo citaria o art. 757 como vigente.
2. **CPC, filtro de relevância.** O arquivo diz ter sido baixado em 13/10/2026, mas não tem o art. 1.035-A nem as demais mudanças da Lei 15.484, de 4/8/2026, em vigor 30 dias depois ([Câmara, publicação original](https://www2.camara.leg.br/legin/fed/lei/2026/lei-15484-4-agosto-2026-799698-publicacaooriginal-180680-pl.html)).

A causa provável é a fonte: o ctresb puxa o texto compilado do normas.leg.br, que demora a consolidar. O minutei usa o LegIn da Câmara e o Planalto, que já estavam atualizados.

### Comparação artigo por artigo

Contei os artigos de cada uma das 28 normas presentes nos dois acervos. Tirando os marcadores de "revogado" e "vetado" (que um mantém e o outro não), **as únicas diferenças reais foram as duas acima**. CF, CPP, CLT, LGPD, Maria da Penha, Marco Civil, LINDB e Estatuto da Pessoa com Deficiência bateram artigo por artigo.

## Outros pontos

**ctresb/leis**
- Cabeçalho bom em todo arquivo: tipo, número, data, ementa, "revogada", versão do texto, URN, fonte e data de download.
- Repositório poluído: 88 pastas de trabalho (`_candidatos_*`, `_auditoria_*`) dentro de `federal/`, misturadas com as leis.
- Pesado: o clone completo passa de 37 GB. Para uso diário, só com `--depth 1` e *sparse checkout*.
- O próprio README admite lacunas: Rio de Janeiro sem coleta e MG sem atualização.

**minutei-ai/leis**
- 97% dos arquivos federais não têm cabeçalho de metadados (sem link da fonte nem situação). Só o texto.
- Um mantenedor (≈ 600 commits) e dezenas de rotinas automáticas de coleta no GitHub Actions. Ritmo alto: dezenas de commits por dia.
- Sem arquivo de licença. O texto de lei é de domínio público (Lei 9.610/98, art. 8º, IV), mas a formatação e as notas editoriais não têm licença declarada.
- Alguns arquivos trazem imagens embutidas em base64 (brasões), que só ocupam espaço.

**danalec/legalize-br**
- O README fala em "leis federais 1988–2026". Na prática, 155 mil das 198 mil entradas vêm do LexML e, na maioria, são **atos municipais do Rio Grande do Sul**; outras 39 mil são **projetos de lei** (PL), não leis.
- Nenhum arquivo passa de 20 KB: é ementa, sem texto integral. O CPC, o CC e o CP não estão lá.
- Todas as 198.138 entradas trazem `estado: vigente`, inclusive projetos e normas revogadas.
- Há ementas corrompidas (frases repetidas dezenas de vezes).

**minutei-ai/precedentes**
- 44.920 fichas de 219 órgãos (STF, STJ, TST, TNU, TRFs, TJMG, TJMT, TJSP, agências e fóruns). Inclui 677 súmulas do STJ, 63 súmulas vinculantes, 1.479 temas repetitivos do STJ e 1.495 temas de repercussão geral do STF.
- Testes: Súmula 309/STJ (prisão civil) correta; Súmula 469/STJ marcada **cancelada** e 608 **vigente**; Súmula 385/STJ correta; Tema 1137/STJ com tese e trânsito em julgado (atualização da fonte em 13/08/2026).
- Falha menor: nas súmulas vinculantes, o enunciado aparece sob o título "Questão submetida a julgamento".
- Não traz inteiro teor de acórdãos: são enunciados e teses.
- Sem licença declarada.

## O que foi feito com isso

1. Este repositório monta **30 normas do dia a dia** em texto vigente, escolhendo, norma a norma, a fonte que passa em todas as provas (28 do minutei; alimentos gravídicos e investigação de paternidade do ctresb, porque o minutei ainda não as tem).
2. Remove o texto riscado, as imagens e os links; mantém as notas "(Redação dada pela Lei …)".
3. Publica um catálogo das 172.931 normas federais dos dois acervos, para achar qualquer outra.
4. Roda toda semana e **não publica se uma prova falhar**.

## Limites desta análise

- Testei 16 dispositivos, escolhidos entre alterações de 2021 a 2026 que afetam família, execução, penal e processo civil. Passar nas provas não garante que o resto do texto esteja certo; só reduz o risco nas mudanças mais recentes.
- O Planalto bloqueou o acesso automatizado durante a análise. As alterações foram conferidas na Câmara (LegIn), no Senado (legis.senado.leg.br) e no DOU.
- Estaduais e municipais não foram testados.
