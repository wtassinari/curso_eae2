# =============================================================================
# 00_simula_dados.R
# -----------------------------------------------------------------------------
# Gera a base de dados simulada usada em TODOS os módulos do curso.
#
# A base representa uma coorte hipotética de nascimentos em uma maternidade
# pública do Rio de Janeiro (n = 900). Os dados são fictícios: servem para
# praticar as análises sem risco de identificação e sem depender de autorização
# de uso de dados.
#
# Como usar: execute este script uma única vez (Source no Positron) ou rode
# `Rscript R/00_simula_dados.R` no terminal. O arquivo gerado é
# dados/coorte_nascimentos.csv.
# =============================================================================

set.seed(2026)  # garante que todos os alunos obtenham a MESMA base

n <- 900

# --- 1. Características maternas --------------------------------------------
escolaridade <- sample(
  c("Fundamental", "Medio", "Superior"),
  size = n, replace = TRUE, prob = c(0.35, 0.40, 0.25)
)

# Renda em salários mínimos: cresce com a escolaridade, com variabilidade
renda_media <- c(Fundamental = 1.8, Medio = 3.2, Superior = 6.0)[escolaridade]
renda_sm <- round(rgamma(n, shape = 4, rate = 4 / renda_media), 2)
renda_sm <- pmin(renda_sm, 15)

# Tabagismo na gestação: mais frequente entre mulheres de menor escolaridade
p_fumo <- c(Fundamental = 0.26, Medio = 0.15, Superior = 0.07)[escolaridade]
tabagismo <- ifelse(runif(n) < p_fumo, "Sim", "Nao")

# Idade materna (anos)
idade_mae <- round(rnorm(n, mean = 26, sd = 6))
idade_mae <- pmin(pmax(idade_mae, 14), 45)

# --- 2. Assistência pré-natal ------------------------------------------------
# Número de consultas: aumenta com a renda e com a escolaridade
lambda <- 2.2 + 0.85 * renda_sm
consultas_prenatal <- rpois(n, lambda)
consultas_prenatal <- pmin(consultas_prenatal, 12)

# --- 3. Desfechos perinatais -------------------------------------------------
# Sexo do recém-nascido
sexo <- sample(c("Feminino", "Masculino"), size = n, replace = TRUE)

# Prematuridade: mais frequente quando há menos consultas de pré-natal
p_prematuro <- plogis(-1.62 - 0.22 * consultas_prenatal + 0.06 * (renda_sm < 2))
prematuro <- ifelse(runif(n) < p_prematuro, "Sim", "Nao")

# Idade gestacional (semanas)
idade_gest <- ifelse(
  prematuro == "Sim",
  round(rnorm(n, mean = 34.5, sd = 1.8), 1),
  round(rnorm(n, mean = 39.2, sd = 1.1), 1)
)
idade_gest <- pmin(pmax(idade_gest, 26), 42)

# Peso ao nascer (gramas): depende da idade gestacional, do sexo, do tabagismo
# e da renda (via pré-natal)
peso_nasc <- 3150 +
  165 * (idade_gest - 39) +
  ifelse(sexo == "Masculino", 95, 0) +
  ifelse(tabagismo == "Sim", -190, 0) +
  35 * renda_sm +
  rnorm(n, mean = 0, sd = 370)
peso_nasc <- round(pmin(pmax(peso_nasc, 780), 4980))

# Baixo peso ao nascer (< 2.500 g)
baixo_peso <- ifelse(peso_nasc < 2500, "Sim", "Nao")

# Pré-natal inadequado: menos de 6 consultas (critério simplificado, para aula)
prenatal_inadequado <- ifelse(consultas_prenatal < 6, "Sim", "Nao")

# Mortalidade neonatal (< 28 dias): depende principalmente do baixo peso,
# da prematuridade e da assistência pré-natal
z <- -3.55 +
  ifelse(baixo_peso == "Sim", 1.95, 0) +
  ifelse(prematuro == "Sim", 0.75, 0) -
  0.16 * consultas_prenatal +
  0.20 * (renda_sm < 2)
p_morte <- plogis(z)
mortalidade_neonatal <- ifelse(runif(n) < p_morte, "Sim", "Nao")

# --- 4. Montagem da base -----------------------------------------------------
coorte_nascimentos <- data.frame(
  id = 1:n,
  idade_mae = idade_mae,
  escolaridade = factor(escolaridade, levels = c("Fundamental", "Medio", "Superior")),
  renda_sm = renda_sm,
  tabagismo = factor(tabagismo, levels = c("Nao", "Sim")),
  consultas_prenatal = consultas_prenatal,
  prenatal_inadequado = factor(prenatal_inadequado, levels = c("Nao", "Sim")),
  sexo = factor(sexo, levels = c("Feminino", "Masculino")),
  prematuro = factor(prematuro, levels = c("Nao", "Sim")),
  idade_gest = idade_gest,
  peso_nasc = peso_nasc,
  baixo_peso = factor(baixo_peso, levels = c("Nao", "Sim")),
  mortalidade_neonatal = factor(mortalidade_neonatal, levels = c("Nao", "Sim"))
)

dir.create("dados", showWarnings = FALSE)
write.csv(coorte_nascimentos, "dados/coorte_nascimentos.csv", row.names = FALSE)

# --- 5. Conferência rápida ---------------------------------------------------
cat("Dimensões:", dim(coorte_nascimentos), "\n\n")
cat("Peso ao nascer (g):\n"); print(summary(coorte_nascimentos$peso_nasc))
cat("\nPrematuros:", round(100 * mean(coorte_nascimentos$prematuro == "Sim"), 1), "%\n")
cat("Baixo peso:", round(100 * mean(coorte_nascimentos$baixo_peso == "Sim"), 1), "%\n")
cat("Pré-natal inadequado:",
    round(100 * mean(coorte_nascimentos$prenatal_inadequado == "Sim"), 1), "%\n")
cat("Mortalidade neonatal:",
    round(100 * mean(coorte_nascimentos$mortalidade_neonatal == "Sim"), 1), "%\n")
