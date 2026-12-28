#!/bin/bash
# rendu.sh scene.html DUREE_SECONDES : segments seg/p_XX.mp4 de 57 images, reprenable ; écrit seg/DONE à la fin.
# Compter ~2 s par image sur 2 cœurs sans carte graphique (≈ 65 min par minute de vidéo). Lancer en fond et attendre seg/DONE.
S=$1; N=$(python3 -c "import math;print(math.ceil(float('$2')*30))"); K=$(( (N+56)/57 )); C=$(nproc); mkdir -p seg; rm -f seg/DONE
w(){ for ((k=$1;k<K;k+=C)); do a=$((k*57)); b=$((a+57)); ((b>N))&&b=$N; o=p_$(printf %03d $k).mp4; [ -f seg/$o ] || (node cap.cjs $S $((8200+k)) r $a $b | python3 post.py $o $((b-a)) && mv $o seg/$o); done; }
for ((c=0;c<C;c++)); do w $c & done; wait; [ $(ls seg/p_*.mp4 | wc -l) = $K ] && echo $N > seg/DONE && echo DONE $N
