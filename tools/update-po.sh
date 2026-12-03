#!/bin/bash
# Collects the strings to translate into po/nowplaying.pot and merges them into
# every translation in po/. Run it after a string changes in the sources.
set -euo pipefail
shopt -s nullglob
cd "$(dirname "$0")/.."

xgettext --from-code=UTF-8 --add-location=file \
    --package-name='Now Playing Card' \
    --msgid-bugs-address=https://github.com/epogonii/nowplaying-card/issues \
    --output=po/nowplaying.pot extension.js prefs.js

for po in po/*.po; do
    msgmerge --quiet --update --backup=none "$po" po/nowplaying.pot
done
