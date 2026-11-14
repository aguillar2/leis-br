# O que tem em cada acervo de origem

Levantamento de 13/11/2026, só pela lista de arquivos (sem baixar os textos). Commits em [`commits.txt`](commits.txt).

Para abrir um arquivo: `https://github.com/<acervo>/blob/<commit>/<caminho>`, com o caminho tirado dos CSV desta pasta.

## Os dois acervos de leis

| | [ctresb/leis](https://github.com/ctresb/leis) | [minutei-ai/leis](https://github.com/minutei-ai/leis) |
| --- | ---: | ---: |
| Arquivos de norma (`.md`, sem pastas de trabalho) | 1.218.992 | 232.848 |
| Federal | 191.564 | 100.035 |
| Estaduais e DF | 703.353 | 119.964 |
| Minas Gerais | 84.839 | 65.933 |
| Mato Grosso | 26.358 | 338 |
| Municipais | 38.760 | 12.849 |
| Atos de órgãos e agências (Receita, Anvisa etc.) | 273.448 | — |
| Jurisprudência (súmulas, temas, teses) | 11.700 | — (fica em [minutei-ai/precedentes](https://github.com/minutei-ai/precedentes)) |
| Tratados | 161 | — |

O ctresb é muito mais amplo. O minutei é mais confiável no texto federal (ver [RELATORIO.md](../RELATORIO.md)). Por isso o núcleo de 30 normas sai, norma a norma, da fonte que passa nas provas, e os catálogos apontam para os dois.

## Catálogos desta pasta

| Arquivo | Linhas | Cobertura |
| --- | ---: | --- |
| [`federal.csv`](federal.csv) | 172.931 | Leis, LC, decretos-lei, decretos, MPs, emendas e resoluções federais; caminho em cada acervo |
| [`estadual-mg.csv`](estadual-mg.csv) | 91.533 | Normas de Minas Gerais; 59.160 nos dois acervos |
| [`estadual-mt.csv`](estadual-mt.csv) | 26.179 | Normas de Mato Grosso; praticamente só no ctresb (o minutei usa identificador interno no nome do arquivo, sem número) |

## O que só o ctresb tem

Não entra no núcleo nem nos catálogos, mas está lá para consulta direta.

**Jurisprudência** (`jurisprudencia/`): STF — 736 súmulas, 62 súmulas vinculantes, 1.494 temas de repercussão geral, 5.198 decisões de controle concentrado; STJ — 649 súmulas e 1.474 repetitivos; TST — 463 súmulas e 694 OJs; TNU — 89 súmulas e 394 uniformizações; TRF4 — 136 súmulas; TCU e STM. Cada súmula traz `revogada: true/false` e a fonte do tribunal. Conferidas: STJ 469 marcada revogada; 385 e 309 vigentes.

**Órgãos e agências** (`reguladores/`): Receita Federal (75.512 atos, do Sijut), Anvisa (26.244), Ministério da Saúde (24.394), MAPA, ANAC, MEC, conselhos profissionais, ANTT, MJ, SUSEP, Inmetro, entre outros.

**Municípios** (`municipais/`): coleta parcial. Em MG, sobretudo Buritis, Congonhas, Brasilândia de Minas, Bicas, Cabeceira Grande e Dores do Indaiá. Em MT, Campo Novo do Parecis, Alto Garças, Barra do Garças e Tapurah. Três Pontas, Belo Horizonte e Cuiabá não aparecem.

## Cuidados

- O próprio ctresb avisa que MG não atualiza desde que o portal de dados abertos passou a responder vazio. O RJ e o PR têm pouca ou nenhuma coleta estadual.
- Nenhum dos dois acervos tinha, em 13/11/2026, as Leis 15.527 e 15.528 (de 6 e 11/11/2026).
- Parte do ctresb vem de OCR. Antes de citar, confira na fonte oficial do link no cabeçalho do arquivo.
