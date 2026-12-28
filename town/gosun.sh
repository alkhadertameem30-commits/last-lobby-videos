# the sun film in 30 second parts, four at a time; finished parts are skipped. bash gosun.sh
export CUE=~/s2/mx/suncue.json PL=~/s2/plx SP=~/s2/spx OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 CRF=${CRF:-19} PRE=${PRE:-veryfast} XT=1 NPL=4; unset FALL
D=~/s2/vid; mkdir -p $D; S=$(date +%s); LIM=${LIM:-640}; rm -rf $D/*.lk; cd ~/s2/code/town; P=~/long/v/bin/python
work(){ for i in $(seq 0 24); do n=$(printf %02d $i); [ -f $D/$n.mp4 ] && continue; mkdir $D/$n.lk 2>/dev/null || continue; if [ $(( $(date +%s)-S )) -gt $LIM ]; then rmdir $D/$n.lk; break; fi; a=$((i*30)); b=$((a+30)); [ $i = 24 ] && b=722.5; q=$(date +%s); $P sun.py render $a $b $D/$n.mp4 && echo "$n $(( $(date +%s)-q )) s"; rmdir $D/$n.lk 2>/dev/null; done; }
for k in 1 2 3 4; do work & sleep 1; done; wait; echo "parts: $(ls $D/??.mp4 | wc -l)"
