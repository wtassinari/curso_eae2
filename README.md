# Estatística Aplicada à Epidemiologia II

Material didático da disciplina **Estatística Aplicada à Epidemiologia II**, da Escola Nacional de Saúde Pública Sergio Arouca (ENSP/Fiocruz), construído como projeto [Quarto](https://quarto.org) com saída HTML. O projeto reúne, para cada um dos onze módulos: **slides** de aula (reveal.js), o **capítulo do ebook** com a exposição detalhada, uma **lista de exercícios** e o **gabarito** com o código R executado.

## Como abrir

- Site completo (página inicial): `_site/index.html`
- Ebook completo: `ebook/_book/index.html`
- Slides de um módulo: `_site/NN_slug.html` (por exemplo, `_site/02_correlacao.html`)

O site é estático: qualquer navegador abre os arquivos diretamente. Para navegar com todos os recursos (busca do ebook, código copiável), sirva a pasta com um servidor local:

```bash
cd _site && python3 -m http.server 8000
# abra http://localhost:8000
```

## Os onze módulos

| Módulo | Tema | Desfecho típico |
|:--|:--|:--|
| 1 | Apresentação da disciplina | — |
| 2 | ANOVA: do teste t à análise de variância | contínuo × categórico |
| 3 | Correlação entre variáveis | contínuo × contínuo |
| 4 | Regressão linear simples | contínuo |
| 5 | DAGs: o modelo conceitual dos determinantes do desfecho | qualquer |
| 6 | Regressão linear múltipla | contínuo |
| 7 | Qui-quadrado e teste exato de Fisher | binário × categórico |
| 8 | Introdução à máxima verossimilhança | qualquer |
| 9 | Regressão logística simples | binário |
| 10 | Regressão logística múltipla | binário |
| 11 | Da análise à dissertação | qualquer |

## Estrutura de arquivos

```
slides_eae2/
├── _quarto.yml                  configuração do site (menus, tema, formato)
├── slides.scss                  tema visual dos slides e posição do logo
├── index.qmd                    página inicial com os onze módulos
├── NN_slug.qmd                  slides de cada módulo
├── listas/                      listas de exercícios (NN_slug_lista.qmd)
├── gabaritos/                   gabaritos comentados (NN_slug_gabarito.qmd)
├── ebook/
│   ├── _quarto.yml              configuração do livro
│   ├── ebook.scss               estilo do livro
│   ├── index.qmd                prefácio
│   ├── NN_slug.qmd              capítulos
│   └── _book/                   HTML renderizado do livro
├── dados/coorte_nascimentos.csv base simulada (n = 900)
├── R/                           scripts de geração dos dados e das figuras
├── images/                      figuras didáticas e marca Fiocruz
└── _site/                       HTML renderizado do site
```

## Como reproduzir

Requisitos: R (4.2 ou superior), Quarto (1.4 ou superior) e os pacotes `tidyverse`, `broom`, `car`, `corrplot` e `performance`. O código de DAGs (`dagitty` e `ggdag`) aparece nos materiais com `eval: false`, porque depende de instalação opcional.

```bash
# 1. Gerar a base de dados (semente fixa: os números se repetem)
Rscript R/00_simula_dados.R

# 2. Conferir os resultados-chave citados no texto
Rscript R/01_resultados_chave.R

# 3. Renderizar o site (slides, listas e gabaritos)
quarto render

# 4. Renderizar o ebook
cd ebook && quarto render --to html
```

## A base de dados

`dados/coorte_nascimentos.csv` é uma coorte **simulada** de 900 nascimentos, com o perfil de uma maternidade pública brasileira. Os dados são fictícios; as magnitudes foram calibradas para reproduzir situações didáticas reais (confundimento socioeconômico, mediação pela prematuridade, colisores) e para que os exemplos tenham poder suficiente para as demonstrações.

Variáveis: `idade_mae`, `escolaridade`, `renda_sm`, `tabagismo`, `consultas_prenatal`, `prenatal_inadequado`, `sexo`, `prematuro`, `idade_gest`, `peso_nasc`, `baixo_peso`, `mortalidade_neonatal`.

## Marca institucional

O logo da Fiocruz (`images/logo_fiocruz.png` e variantes) é aplicado em todas as capas e no rodapé dos slides, na barra de navegação do site e na lateral do ebook.
