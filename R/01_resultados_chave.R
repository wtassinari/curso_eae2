# Resultados-chave usados nas explicações dos slides (gabarito do professor)
d <- read.csv("dados/coorte_nascimentos.csv")
d$escolaridade <- factor(d$escolaridade, levels = c("Fundamental", "Medio", "Superior"))
d$tabagismo <- factor(d$tabagismo, levels = c("Nao", "Sim"))
d$prematuro <- factor(d$prematuro, levels = c("Nao", "Sim"))
d$baixo_peso <- factor(d$baixo_peso, levels = c("Nao", "Sim"))
d$mortalidade_neonatal <- factor(d$mortalidade_neonatal, levels = c("Nao", "Sim"))
d$prenatal_inadequado <- factor(d$prenatal_inadequado, levels = c("Nao", "Sim"))
d$sexo <- factor(d$sexo, levels = c("Feminino", "Masculino"))

sink("analises_resumo.txt")
cat("=== CORRELAÇÕES ===\n")
print(round(cor(d[, c("peso_nasc", "idade_gest", "renda_sm", "consultas_prenatal", "idade_mae")]), 3))
cat("\nSpearman peso x idade_gest:\n")
print(round(cor(d$peso_nasc, d$idade_gest, method = "spearman"), 3))

cat("\n=== RLS: peso ~ idade_gest ===\n")
m1 <- lm(peso_nasc ~ idade_gest, data = d)
print(summary(m1))
cat("IC95%:\n"); print(round(confint(m1), 1))

cat("\n=== RLS: peso ~ tabagismo ===\n")
m2 <- lm(peso_nasc ~ tabagismo, data = d)
print(summary(m2)$coefficients); print(round(confint(m2), 1))
cat("Médias por grupo:\n"); print(tapply(d$peso_nasc, d$tabagismo, mean))

cat("\n=== RLM: peso ~ idade_gest + tabagismo + renda ===\n")
m3 <- lm(peso_nasc ~ idade_gest + tabagismo + renda_sm, data = d)
print(summary(m3))
cat("IC95%:\n"); print(round(confint(m3), 1))

cat("\n=== Interação: peso ~ idade_gest * sexo ===\n")
m4 <- lm(peso_nasc ~ idade_gest * sexo, data = d)
print(summary(m4)$coefficients)
cat("anova:\n"); print(anova(m3, lm(peso_nasc ~ idade_gest + tabagismo + renda_sm + sexo, data = d)))

cat("\n=== VIF (sem pacote) ===\n")
m5 <- lm(peso_nasc ~ idade_gest + renda_sm + consultas_prenatal + idade_mae, data = d)
r2 <- summary(m5)$r.squared
cat("R2 global:", round(r2, 3), "\n")
for (v in c("idade_gest", "renda_sm", "consultas_prenatal", "idade_mae")) {
  f <- as.formula(paste(v, "~ ."))
  mm <- lm(update(f, paste(". ~", paste(setdiff(c("idade_gest","renda_sm","consultas_prenatal","idade_mae"), v), collapse = " + "))), data = d)
  cat(v, "VIF:", round(1 / (1 - summary(mm)$r.squared), 2), "\n")
}

cat("\n=== Tabelas 2x2 ===\n")
print(table(d$tabagismo, d$baixo_peso))
print(table(d$consultas_prenatal >= 6, d$baixo_peso))
cat("\nConsultas médias por renda (quartis):\n")
print(tapply(d$consultas_prenatal, cut(d$renda_sm, quantile(d$renda_sm, 0:4/4)), mean))

cat("\n=== RL simples: baixo_peso ~ prenatal_inadequado ===\n")
g1 <- glm(baixo_peso ~ prenatal_inadequado, data = d, family = binomial)
print(summary(g1)$coefficients)
cat("OR:\n"); print(round(exp(coef(g1)), 2)); print(round(exp(confint(g1)), 2))
print(table(d$prenatal_inadequado, d$baixo_peso))

cat("\n=== RL simples: baixo_peso ~ renda_sm ===\n")
g2 <- glm(baixo_peso ~ renda_sm, data = d, family = binomial)
print(summary(g2)$coefficients)
cat("OR:\n"); print(round(exp(coef(g2)), 2)); print(round(exp(confint(g2)), 2))

cat("\n=== RL múltipla: baixo_peso ~ prenatal + renda + escolaridade ===\n")
g3 <- glm(baixo_peso ~ prenatal_inadequado + renda_sm + escolaridade, data = d, family = binomial)
print(summary(g3)$coefficients)
cat("OR:\n"); print(round(exp(coef(g3)), 2)); print(round(exp(confint(g3)), 2))
cat("AIC:", AIC(g3), "\n")

cat("\n=== OR bruto x ajustado (prenatal_inadequado) ===\n")
cat("Bruto:", round(exp(coef(g1))[2], 2), "| Ajustado:",
    round(exp(coef(g3))["prenatal_inadequadoSim"], 2), "\n")

cat("\n=== RL múltipla: mortalidade ~ baixo_peso + prenatal ===\n")
g5 <- glm(mortalidade_neonatal ~ baixo_peso + prenatal_inadequado, data = d, family = binomial)
print(round(exp(coef(g5)), 2)); print(round(exp(confint(g5)), 2))

cat("\n=== Mortalidade neonatal ~ baixo_peso ===\n")
g4 <- glm(mortalidade_neonatal ~ baixo_peso, data = d, family = binomial)
print(round(exp(coef(g4)), 2)); print(round(exp(confint(g4)), 2))
print(table(d$baixo_peso, d$mortalidade_neonatal))

cat("\n=== Descritivas ===\n")
print(summary(d[, c("peso_nasc", "idade_gest", "renda_sm", "consultas_prenatal")]))
print(table(d$escolaridade)); print(table(d$sexo))
sink()
cat("ok\n")
