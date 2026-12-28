# bash short.sh N END "sfx,at,from,len,dB" ... : sound of a Short, then put on the pictures. Works in ~/s2/gp
set -e; cd ~/s2/gp; n=$1; end=$2; mkdir -p sfx; for d in ~/film3/five/sfx ~/film3/sfx ~/film/sfx; do ln -sf $d/*.mp3 sfx/ 2>/dev/null || true; done; cp ~/s2/mx/v$n.mp3 .; cp ~/s2/code/mixer.sh .
bash mixer.sh "$@"; ls -la *$n*
