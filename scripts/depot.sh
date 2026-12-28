#!/bin/bash
# depot.sh CLONE DOSSIER prendre : copie moteur/ et scripts/ du dépôt par-dessus DOSSIER (le dépôt a toujours la version la plus récente)
# depot.sh CLONE DOSSIER rendre "message" : enregistre dans le dépôt le moteur modifié de DOSSIER, puis pousse
set -e; D=$(cd "$1" && pwd); W=$(cd "$2" && pwd)
if [ "$3" = prendre ]; then git -C "$D" pull -q --ff-only || true; [ -d "$D/moteur" ] && cp "$D"/moteur/* "$W"/; mkdir -p "$W/scripts"; [ -d "$D/scripts" ] && cp "$D"/scripts/* "$W/scripts/"; echo PRIS
else mkdir -p "$D/moteur" "$D/scripts"; for f in cap.cjs cast.js film.js lib.js inside.js post.py sculpt.py geo.bin geo.json; do [ -f "$W/$f" ] && cp "$W/$f" "$D/moteur/"; done; cp "$W"/scripts/* "$D/scripts/" 2>/dev/null || true; cd "$D"; git add -A; git commit -qm "$4" || true; git push -q origin HEAD:main; git log --oneline | head -1; fi
