# Relatório — quatro acervos de leis em Markdown, testados

Análise feita em **05/11/2026** e **reconferida em 13/11/2026**. Commits da reconferência: minutei-ai/leis `17d8baa` (de 06/11), ctresb/leis `c9f21b4` (o mesmo de 05/11; sem commit desde 02/11), danalec/legalize-br `91219f6`, minutei-ai/precedentes `cc42742`.

## O que mudou na reconferência de 13/11/2026

1. **12 provas novas** (agora são 28), cobrindo as leis de 2025–2026 que mexem no núcleo e não estavam testadas: vicaricídio (CP, art. 121-B, e hediondos), violência vicária e retratação na Maria da Penha, art. 129, § 9º, e furto de combustível no CP, RDD na LEP, honorários com natureza alimentar no Estatuto da Advocacia, art. 94 do Estatuto da Pessoa Idosa, ANPD na LGPD e art. 313, VI, do CPP. Cada trecho foi conferido contra o texto da própria lei que fez a alteração.
2. **LGPD corrigida.** O compilado usava o arquivo principal do minutei, que é uma edição antiga, sem a Lei 15.352/2026: ainda chamava a ANPD de "Autoridade". Passou a usar a edição consolidada que o minutei guarda em `federal/edicoes/`.
3. **Notas editoriais removidas.** 16 das 30 normas traziam no corpo a nota do minutei sobre o arquivo de origem ("Edição histórica…", "trechos riscados foram preservados…"), que contradizia o texto já limpo. Nenhum dispositivo de lei mudou com isso.
4. **ctresb ampliado como fonte.** Além do catálogo federal, entram catálogos de **Minas Gerais** e **Mato Grosso** e um mapa do que mais ele tem — 1,2 milhão de arquivos, com súmulas e temas, atos da Receita e da Anvisa e municípios ([catalogo/ACERVOS.md](catalogo/ACERVOS.md)).
5. **Resultado:** ctresb errou **4 de 28** provas (os 2 erros de 05/11 continuam, mais LGPD e Estatuto da Pessoa Idosa). minutei acertou as 27 que se aplicam a ele. Continua: 28 normas do minutei e 2 do ctresb.
6. **Atenção ao CPC:** o art. 529-A (transferência automática de pensão, Lei 15.479/2026) aparece só como "Vide" nos dois acervos. Está certo: a lei entra em vigor 1 ano após a publicação de 30/7/2026.
7. Nenhum dos dois acervos tem ainda as Leis 15.527 e 15.528 (6 e 11/11/2026). Nenhuma delas altera normas do núcleo.

## Veredito em uma linha

| Repositório | Veredito | Por quê |
| --- | --- | --- |
| [ctresb/leis](https://github.com/ctresb/leis) | 🟡 Usar com conferência | O mais completo e o mais popular (2,8 mil estrelas, 477 forks). Errou 4 de 28 provas no texto federal; imbatível em estaduais, súmulas e atos de órgãos |
| [minutei-ai/leis](https://github.com/minutei-ai/leis) | 🟢 Melhor texto | Acertou 27 de 27 provas (LGPD só na edição consolidada). Cobre menos e traz o texto revogado riscado junto do vigente |
| [danalec/legalize-br](https://github.com/danalec/legalize-br) | 🔴 Não usar | Quase só ementas, sem texto integral; todas as entradas marcadas "vigente" |
| [minutei-ai/precedentes](https://github.com/minutei-ai/precedentes) | 🟢 Bom para súmulas e temas | Situação (vigente/cancelada) correta nos testes, com link para o BNP/CNJ |

## Números

| | ctresb/leis | minutei-ai/leis | danalec/legalize-br | minutei-ai/precedentes |
| --- | ---: | ---: | ---: | ---: |
| Estrelas / forks (13/11) | 2,8 mil / 477 | não conferido | 22 / 4 | não conferido |
| Último commit | 02/11/2026 | 06/11/2026 | 19/04/2026 | 06/11/2026 |
| Arquivos de norma (`.md`) | 1.218.992 | 232.848 | — | — |
| Normas federais no catálogo | 169.660 | 96.506 | — | — |
| Arquivos estaduais MG / MT | 84.839 / 26.358 | 65.933 / 338 | — | — |
| Licença | MIT (scripts) | não declarada | BSD-3 | não declarada |

O ctresb é de longe o mais popular. As estrelas dos dois repositórios do minutei não puderam ser conferidas nesta sessão (em 05/11 eram 0 e 2).

## As provas

Cada prova é um trecho que **tem** de estar no texto vigente (alteração recente) ou um trecho revogado que **não pode** aparecer como vigente.

| Prova | Lei que alterou | ctresb | minutei |
| --- | --- | :---: | :---: |
| LEP, art. 112, caput (progressão com 1/6) | Lei 15.402/2026 | ✅ | ✅ |
| LEP, art. 112, I (25% primário com violência) | Lei 15.402/2026 | ✅ | ✅ |
| LEP, art. 112, V (70% hediondo primário) | Lei 15.358/2026 | ✅ | ✅ ¹ |
| LEP, art. 126, § 9º (remição em domiciliar) | Lei 15.402/2026 | ✅ | ✅ |
| CP, art. 103, parágrafo único (decadência 12 meses) | Lei 15.438/2026 | ✅ | ✅ |
| CP, art. 121-A (feminicídio autônomo) | Lei 14.994/2024 | ✅ | ✅ |
| CP, art. 147-A (perseguição) | Lei 14.132/2021 | ✅ | ✅ |
| CPP, art. 38, § 2º (decadência 12 meses) | Lei 15.438/2026 | ✅ | ✅ |
| Lei Maria da Penha, art. 16-A | Lei 15.438/2026 | ✅ | ✅ |
| Lei Maria da Penha, art. 24-A (pena 2 a 5 anos) | Lei 14.994/2024 | ✅ | ✅ |
| CC, art. 1.584, § 2º (guarda e risco de violência) | Lei 14.713/2023 | ✅ | ✅ |
| **CC, arts. 757 a 802 (seguro) revogados desde 10/12/2025** | Lei 15.040/2024 | ❌ | ✅ |
| CPC, art. 63, § 1º (foro de eleição) | Lei 14.879/2024 | ✅ | ✅ |
| CPC, art. 1.035-A (relevância do recurso especial) | Lei 15.484/2026 | ❌ | ✅ |
| CDC, art. 54-A (superendividamento) | Lei 14.181/2021 | ✅ | ✅ |
| Lei 8.560/92, art. 2º-A, § 2º (DNA em parentes) | Lei 14.138/2021 | ✅ | — |
| CP, art. 121-B (vicaricídio) | Lei 15.384/2026 | ✅ | ✅ |
| CP, art. 129, § 9º (lesão doméstica e trabalho doméstico) | Lei 15.455/2026 | ✅ | ✅ |
| CP, art. 155, § 10 (furto de combustível) | Lei 15.517/2026 | ✅ | ✅ |
| Lei 8.072/90, art. 1º, I-C (vicaricídio hediondo) | Lei 15.384/2026 | ✅ | ✅ |
| Maria da Penha, art. 7º, VI (violência vicária) | Lei 15.384/2026 | ✅ | ✅ |
| Maria da Penha, art. 16, p. único (retratação só a pedido da vítima) | Lei 15.380/2026 | ✅ | ✅ |
| Maria da Penha, art. 12-C (afastamento por risco sexual, psicológico, moral ou patrimonial) | Lei 15.411/2026 | ✅ | ✅ |
| LEP, art. 52, § 8º (RDD para agressor que ameaça a vítima) | Lei 15.410/2026 | ✅ | ✅ |
| Estatuto da Advocacia, art. 22, § 9º (honorários com natureza alimentar) | Lei 15.472/2026 | ✅ | ✅ |
| Estatuto da Pessoa Idosa, art. 94 (sem Lei 9.099 nos crimes com violência) | Lei 15.163/2025 | ❌ | ✅ |
| LGPD, art. 55-A (ANPD vira Agência Nacional) | Lei 15.352/2026 | ❌ | ✅ ² |
| CPP, art. 313, VI (preventiva em crime sexual contra criança ou adolescente) | Lei 15.487/2026 | ✅ | ✅ |

¹ Só depois da limpeza. No arquivo original o minutei traz `~~V - 40% (quarenta por cento)…~~` logo acima do inciso vigente. Para quem lê, é claro; para uma IA, pode virar "40% ou 70%". Este compilado remove o riscado.

² Na edição consolidada (`federal/edicoes/`). O arquivo principal do minutei para a LGPD falha nesta prova.

### Os erros do ctresb, em detalhe

1. **Código Civil, contrato de seguro.** O arquivo traz os arts. 757 a 802 inteiros, cada um com a nota *"(Vide Lei nº 15.040, de 9/12/2024)"*. A Lei 15.040/2024 revogou todos eles (e o art. 206, § 1º, II), com vigência em 10/12/2025 ([Senado, ficha da norma](https://legis.senado.leg.br/norma/39893545)). Uma IA alimentada por esse arquivo citaria o art. 757 como vigente.
2. **CPC, filtro de relevância.** O arquivo diz ter sido baixado em 13/10/2026, mas não tem o art. 1.035-A nem as demais mudanças da Lei 15.484, de 4/8/2026, em vigor 30 dias depois ([Câmara, publicação original](https://www2.camara.leg.br/legin/fed/lei/2026/lei-15484-4-agosto-2026-799698-publicacaooriginal-180680-pl.html)).

3. **LGPD, ANPD.** O arquivo não traz as mudanças da Lei 15.352, de 25/2/2026, que transformou a Autoridade em Agência Nacional de Proteção de Dados (art. 55-A e outros).
4. **Estatuto da Pessoa Idosa, art. 94.** O arquivo ainda manda aplicar o procedimento da Lei 9.099 aos crimes com pena máxima de até 4 anos. A Lei 15.163/2025 trocou essa regra e incluiu o parágrafo único: crimes do Estatuto e crimes com violência contra a pessoa idosa não admitem a Lei 9.099, qualquer que seja a pena.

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
- Um mantenedor (≈ 600 commits) e dezenas de rotinas automáticas de coleta no GitHub Actions. Ritmo alto até 06/11/2026 (dezenas de commits por dia); sem commit novo entre 06 e 13/11.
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
2. Remove o texto riscado, as notas editoriais do acervo, as imagens e os links; mantém as notas "(Redação dada pela Lei …)".
3. Publica catálogos das 172.931 normas federais, das 91.533 de MG e das 26.179 de MT, com o caminho em cada acervo, e um mapa do resto do ctresb ([catalogo/ACERVOS.md](catalogo/ACERVOS.md)).
4. Roda toda semana e **não publica se uma prova falhar**.

## Limites desta análise

- Testei 28 dispositivos, escolhidos entre alterações de 2021 a 2026 que afetam família, execução, penal, processo civil e advocacia. Passar nas provas não garante que o resto do texto esteja certo; só reduz o risco nas mudanças mais recentes.
- O Planalto bloqueou o acesso automatizado durante a análise. As alterações foram conferidas na Câmara (LegIn), no Senado (legis.senado.leg.br) e no DOU.
- Estaduais, municipais, súmulas e atos de órgãos não foram testados artigo por artigo (as súmulas 309, 385 e 469 do STJ conferiram no ctresb).
