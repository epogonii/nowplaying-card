#!/bin/bash
# Compiles every translation in po/ into locale/, the folder the shell looks in.
set -euo pipefail
shopt -s nullglob
cd "$(dirname "$0")/.."

domain=nowplaying@epogonii.github.io

rm -rf locale
for po in po/*.po; do
    lang=$(basename "$po" .po)
    mkdir -p "locale/$lang/LC_MESSAGES"
    msgfmt --check --output-file="locale/$lang/LC_MESSAGES/$domain.mo" "$po"
done
