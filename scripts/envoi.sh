#!/bin/bash
# envoi.sh CLONE_DU_DEPOT "Part N.mp4" 001-2 : met le mp4 seul sur la branche « envoi » (écrasée à chaque fois, le dépôt reste léger) et affiche son lien public.
# Les releases GitHub sont interdites aux sessions Claude, d'où la branche.
set -e; D=$(cd "$1" && pwd); V=$(realpath "$2"); O=$(git -C "$D" remote get-url origin); R=$(echo "$O" | sed -E 's#.*github.com[/:]##;s#\.git$##')
[ $(stat -c %s "$V") -lt 99000000 ] || { echo "TROP GROS (limite 99 Mo)"; exit 1; }
W=$(mktemp -d); git -C "$D" worktree add -q --detach "$W"; cd "$W"; git checkout -q --orphan envoi_$$; git rm -rqf . >/dev/null 2>&1 || true
cp "$V" "$3.mp4"; git add "$3.mp4"; git commit -qm "Fichier pour YouTube : $3"; git push -q -f origin HEAD:envoi; cd "$D"; git worktree remove --force "$W"; git branch -qD envoi_$$
U=https://raw.githubusercontent.com/$R/envoi/$3.mp4; T=$(stat -c %s "$V")
for i in 1 2 3 4 5 6; do L=$(curl -sIL "$U?v=$i" | tr -d '\r' | awk 'tolower($1)=="content-length:"{n=$2}END{print n}'); [ "$L" = "$T" ] && { echo "OK $T octets"; echo "$U"; exit 0; }; sleep 10; done; echo "LIEN PAS ENCORE BON ($L au lieu de $T)"; echo "$U"; exit 1
