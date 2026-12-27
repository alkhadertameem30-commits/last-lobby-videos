# render the film in 30 second parts, four at a time; finished parts are skipped
export CUE=~/long/a/cue.json PL=~/long/pl OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 CRF=${CRF:-20} PRE=${PRE:-veryfast} XT=1; unset FALL
R=~/long/run; D=~/long/v30; mkdir -p $D; S=$(date +%s); LIM=${LIM:-690}
rm -rf $D/*.lk; cd $R
work(){ for i in ${LIST:-$(seq 0 39)}; do n=$(printf %02d $((10#$i))); [ -f $D/$n.mp4 ] && continue; mkdir $D/$n.lk 2>/dev/null || continue; if [ $(( $(date +%s)-S )) -gt $LIM ]; then rmdir $D/$n.lk; break; fi; a=$((10#$i*30)); b=$((a+30)); [ $((10#$i)) = 39 ] && b=1189.4; q=$(date +%s); python3 film.py render $a $b $D/$n.mp4 && echo "$n $(( $(date +%s)-q )) s"; rmdir $D/$n.lk 2>/dev/null; done; }
for k in 1 2 3 4; do work & sleep 1; done; wait; echo "parts: $(ls $D/??.mp4 | wc -l)"
