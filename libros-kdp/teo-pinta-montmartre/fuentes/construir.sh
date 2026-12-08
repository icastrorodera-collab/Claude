#!/usr/bin/env bash
# Regenera el interior y la cubierta. Uso: bash fuentes/construir.sh  (desde la carpeta del libro)
set -e
TMP=$(mktemp -d)
python3 fuentes/libro.py "$TMP"
node fuentes/exportar.js "$TMP" .
python3 fuentes/ajustar_cubierta.py cubierta-teo-pinta-montmartre.pdf 17.304 11.25
rm -rf "$TMP"
