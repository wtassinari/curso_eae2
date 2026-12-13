# Gera as figuras de diagnóstico a partir da base real da disciplina,
# para que os números das figuras coincidam com os do texto.
library(tidyverse)

dados <- read_csv("dados/coorte_nascimentos.csv", show_col_types = FALSE) |>
  mutate(across(where(is.character), factor))

modelo <- lm(peso_nasc ~ idade_gest, data = dados)

# --- Figura 1: reta ajustada, com equação real
png("images/fig_reta_ajuste.png", width = 1680, height = 920, res = 200)
par(mar = c(4.2, 4.4, 2.2, 1), mgp = c(2.4, 0.7, 0), cex.axis = 0.9,
    col.axis = "#5A6B75", fg = "#5A6B75", bty = "n")
plot(dados$idade_gest, dados$peso_nasc,
     pch = 19, col = rgb(18, 62, 90, 60, maxColorValue = 255), cex = 0.9,
     xlab = "Idade gestacional (semanas)", ylab = "Peso ao nascer (g)",
     las = 1)
abline(modelo, col = "#B4553F", lwd = 3)
b0 <- coef(modelo)[1]
b1 <- coef(modelo)[2]
legend("topleft", bty = "n", cex = 0.95, text.col = "#123E5A",
       legend = sprintf("Ajuste: y = %.0f + %.0f \u00b7 idade_gest (R\u00b2 = %.2f)",
                        b0, b1, summary(modelo)$r.squared))
dev.off()

# --- Figura 2: painel de diagnóstico do modelo real
png("images/fig_pressupostos.png", width = 1600, height = 1400, res = 190)
par(mfrow = c(2, 2), mar = c(4.0, 4.2, 2.6, 1.2), mgp = c(2.3, 0.6, 0),
    cex.lab = 0.9, cex.axis = 0.8, cex.main = 1.0, col.axis = "#5A6B75",
    fg = "#5A6B75", font.main = 1)
plot(modelo, which = 1, col = rgb(18, 62, 90, 70, maxColorValue = 255),
     pch = 19, cex = 0.7, caption = "", id.n = 0, cex.caption = 0.8)
title(main = "Resíduos vs. valores ajustados", col.main = "#123E5A", line = 1.2)
plot(modelo, which = 2, col = rgb(18, 62, 90, 70, maxColorValue = 255),
     pch = 19, cex = 0.7, caption = "", id.n = 0, cex.caption = 0.8)
title(main = "Normal Q-Q (normalidade)", col.main = "#123E5A", line = 1.2)
plot(modelo, which = 3, col = rgb(18, 62, 90, 70, maxColorValue = 255),
     pch = 19, cex = 0.7, caption = "", id.n = 0, cex.caption = 0.8)
title(main = "Escala-localização", col.main = "#123E5A", line = 1.2)
plot(modelo, which = 5, col = rgb(18, 62, 90, 70, maxColorValue = 255),
     pch = 19, cex = 0.7, caption = "", id.n = 0, cex.caption = 0.8)
title(main = "Alavancagem e distância de Cook", col.main = "#123E5A", line = 1.2)
dev.off()

cat("ok\n")
