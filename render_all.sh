#!/usr/bin/env bash
# Renderiza o site (slides, listas, gabaritos) e o ebook, e integra o ebook ao site.
set -e
cd "$(dirname "$0")"

# 1. Base de dados (só é preciso gerar uma vez)
[ -f dados/coorte_nascimentos.csv ] || Rscript R/00_simula_dados.R

# 2. Imagens do ebook (o ebook usa ../images; a cópia deixa a pasta _book autossuficiente)
cp -r images ebook/images

# 3. Site
quarto render

# 4. Ebook
(cd ebook && quarto render --to html)

# 5. Integra o ebook ao site, para que _site/ possa ser aberto ou publicado sozinho
rm -rf _site/ebook && cp -r ebook/_book _site/ebook

echo "Pronto: abra _site/index.html (site) ou _site/ebook/index.html (ebook)."
