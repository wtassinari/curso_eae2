# O que mudou neste material

Atualização do projeto **Estatística Aplicada à Epidemiologia II** (ENSP/Fiocruz) com dois módulos novos e a renomeação do módulo de máxima verossimilhança. Todos os módulos foram renumerados.

## Nova grade: onze módulos

| Antes | Agora | Módulo |
|:--:|:--:|:--|
| 1 | 1 | Apresentação da disciplina |
| — | **2** | **ANOVA: do teste t à análise de variância (novo)** |
| 2 | 3 | Correlação entre variáveis |
| 3 | 4 | Regressão linear simples |
| 4 | 5 | DAGs: o modelo conceitual dos determinantes do desfecho |
| 5 | 6 | Regressão linear múltipla |
| — | **7** | **Qui-quadrado e teste exato de Fisher (novo)** |
| 6 | 8 | **Introdução à máxima verossimilhança** (título novo) |
| 7 | 9 | Regressão logística simples |
| 8 | 10 | Regressão logística múltipla |
| 9 | 11 | Da análise à dissertação |

## Arquivos novos

Cada módulo novo segue o padrão do projeto: slides, capítulo do ebook, lista de exercícios e gabarito com código executado.

| Módulo | Slides | Ebook | Lista | Gabarito |
|:--|:--|:--|:--|:--|
| 2 — ANOVA | `02_anova.qmd` | `ebook/02_anova.qmd` | `listas/02_anova_lista.qmd` | `gabaritos/02_anova_gabarito.qmd` |
| 7 — Qui-quadrado | `07_qui_quadrado.qmd` | `ebook/07_qui_quadrado.qmd` | `listas/07_qui_quadrado_lista.qmd` | `gabaritos/07_qui_quadrado_gabarito.qmd` |

Figuras novas em `images/`, geradas por `scripts_py/gera_figuras_novos_modulos.py`:

- `fig_anova_entre_dentro.png` — as duas fontes de variação (entre e dentro dos grupos).
- `fig_anova_distribuicao_f.png` — a distribuição F e a posição do F observado.
- `fig_qui_quadrado_esperado.png` — observado, esperado e resíduos na tabela 2×2.
- `fig_qui_quadrado_distribuicao.png` — a distribuição χ² e o valor crítico.

## Conteúdo do módulo 2 (ANOVA)

O roteiro pedido: a evolução do teste t para a análise de variância, a ANOVA e o pós-teste de Tukey.

- Do teste t de dois grupos à necessidade de comparar três médias; o problema das comparações múltiplas (3 testes: 14% de falso positivo; 6 grupos: 54%).
- A lógica da ANOVA: decomposição da variação (SQ entre, SQ dentro, SQ total), os quadrados médios e a estatística F.
- A tabela ANOVA pelo R (`summary(aov())`), leitura de F e do p-valor, e o tamanho de efeito (η² = 0,023).
- Pressupostos: independência, normalidade dos resíduos e homocedasticidade (Levene, Bartlett, boxplot).
- Pós-teste de Tukey: a fórmula do intervalo, a saída do `TukeyHSD()` e o gráfico dos intervalos.
- Quando os pressupostos falham: ANOVA de Welch e Kruskal–Wallis.
- A ponte para a regressão: ANOVA é regressão com variáveis indicadoras.
- Exercícios, resumo e transição para o módulo de correlação.

## Conteúdo do módulo 7 (qui-quadrado)

- Tabela de contingência, proporções e o que o χ² compara (observado × esperado).
- A fórmula de Pearson, os graus de liberdade e a leitura do p-valor.
- Correção de Yates: o que é, quando muda a decisão (mortalidade neonatal × pré-natal: p = 0,030 → 0,051) e por que o R a usa como padrão.
- Teste exato de Fisher: quando usar (esperados < 5) e como ler.
- A regra dos esperados e a interpretação do resíduo.
- O que o p-valor não mede: V de Cramér, diferença de proporções com IC.
- **Ponte para o odds ratio:** do χ² ao OR, odds e razão de chances, leitura da OR com intervalo de confiança e comparação com o RR (OR = 3,26; RR = 3,07), e a ligação com a regressão logística do módulo 9.

## Arquivos atualizados

## Reforço no módulo 4 (regressão linear simples)

Pedido posterior: mostrar que a leitura do coeficiente depende do tipo da variável explicativa.

Quatro lâminas novas, entre a interpretação do coeficiente quantitativo e o intercepto:

| Lâmina | Conteúdo |
|:--|:--|
| O tipo de $X$ muda a leitura do coeficiente | tabela com os três casos e o teste clássico equivalente |
| $X$ quantitativa: o coeficiente é uma taxa | 166 g por semana; a mesma variável em meses produz 721 g/mês, com o mesmo $t$ e o mesmo $p$ |
| $X$ com dois níveis: a reta é um teste t | coeficiente = diferença de médias (108 g; IC95% 43 a 173); $t = -3{,}26$; $t^2 = F = 10{,}62$ |
| $X$ com mais de dois níveis: a reta é uma ANOVA | duas indicadoras, referência Fundamental; +78 g e +201 g; $F = 10{,}51$ e $R^2 = \\eta^2 = 0{,}023$ |

No ebook, a nova seção 4.7 ("O tipo de variável explicativa muda a interpretação") traz o mesmo conteúdo em texto corrido, com quatro subseções e o código executado, incluindo a comparação entre Welch e o teste t clássico (no tabagismo, $t^2 = 21{,}4$ contra $F = 19{,}5$).

Na lista de exercícios, a nova Questão 10 ("A mesma reta, três tipos de X") pede a comparação entre regressão e teste t, entre $t^2$ e $F$ e a leitura dos coeficientes com variável de três níveis; a antiga Questão 10 passou a ser a Questão 11. O gabarito traz o código executado e as respostas comentadas.

O módulo 2 (ANOVA) ganhou uma remissão para essa seção, para que o estudante reconheça o mesmo modelo nas duas aulas.

- `_quarto.yml`: menus Módulos, Listas e Gabaritos com as onze entradas.
- `ebook/_quarto.yml`: ordem dos capítulos (prefácio + onze módulos).
- `index.qmd`: onze cartões na página inicial.
- `01_apresentacao.qmd` e `ebook/01_apresentacao.qmd`: tabelas da grade, texto da ordem dos módulos e transição para o módulo 2.
- `08_maxima_verossimilhanca.qmd` e `ebook/08_maxima_verossimilhanca.qmd`: título "Introdução à máxima verossimilhança".
- Transições "Próximo módulo" dos módulos 6, 9 e 10.
- `README.md`: tabela dos onze módulos e texto de apoio.
- `R/01_resultados_chave.R`: passou a conferir também os resultados de ANOVA e de qui-quadrado; `analises_resumo.txt` regenerado.

## Correções de renderização

- Callouts escritos como `<div class="callout-...">` fechados com `:::` foram convertidos para o padrão Pandoc `::: {.callout-...}`, o que elimina os avisos de div não fechado no render.
- Slides com código e figura na mesma lâmina foram reorganizados para não estourar a área útil (pressupostos da ANOVA e leitura da OR com intervalo).
- Valor do teste de Levene corrigido para o número que o R devolve na base do curso: *p* = 0,26 (antes constava 0,84).

## Como reproduzir

```bash
Rscript R/00_simula_dados.R        # base simulada (semente fixa)
Rscript R/01_resultados_chave.R    # confere os números citados no texto
quarto render                      # site: slides, listas e gabaritos
cd ebook && quarto render --to html # ebook
```

Pacotes R usados: `tidyverse`, `broom`, `scales`, `car`, `corrplot` e `knitr`.
