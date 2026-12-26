cd /tmp/f; P=/tmp/v/bin/python
go(){ L=""; for k in 0 1 2 3; do $P job.py $1 CYCLES 24 $k 4 > /tmp/$1.$k.log 2>&1 & L="$L $!"; done; wait $L; $P job.py $1 CYCLES 24 0 1 > /tmp/$1.x.log 2>&1; }
fin(){ $P capt.py $1 fr/film$1 c$1.mp4 > /tmp/c$1.log 2>&1 && ffmpeg -v error -y -i c$1.mp4 -i a$1.mp3 -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart f$1.mp4 && cp f$1.mp4 /workspace/ && echo FIN$1 >> /tmp/run.log; }
go film1; echo A >> /tmp/run.log; fin 1 & go film2; echo B >> /tmp/run.log; fin 2; echo ALL >> /tmp/run.log
