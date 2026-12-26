# bash mix.sh  (needs v1 v2 m1 m2 x1 x2 mp3 and sfx/)
set -e
S="aresample=48000,aformat=channel_layouts=stereo"
mix(){ n=$1; end=$2; shift 2; IN=(); F=""; L=""; i=3; for q in "$@"; do IFS=, read f at ss du vol <<<"$q"; IN+=(-ss $ss -t $du -i sfx/$f.mp3); F+="[$i]$S,afade=t=in:d=0.02,afade=t=out:st=$(python3 -c "print(max(0,$du-0.25))"):d=0.25,volume=${vol}dB,adelay=$(python3 -c "print(int($at*1000))"):all=1[e$i];"; L+="[e$i]"; i=$((i+1)); done
ffmpeg -v error -y -i v$n.mp3 -i m$n.mp3 -i x$n.mp3 "${IN[@]}" -filter_complex "[0]$S,highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=2,loudnorm=I=-15:TP=-2:LRA=7,aresample=48000,apad,atrim=0:$end,asplit[v][k];[1]$S,loudnorm=I=-23:TP=-4:LRA=16,aresample=48000[m0];[m0][k]sidechaincompress=threshold=0.03:ratio=3:attack=25:release=450[m];[2]$S,volume=-1dB[x];$F[v][m][x]${L}amix=inputs=$i:normalize=0:duration=longest,atrim=0:$end,alimiter=limit=0.84:level=0,volume=0.8dB[o]" -map "[o]" -ar 48000 -c:a libmp3lame -b:a 320k a$n.mp3; ffmpeg -hide_banner -i a$n.mp3 -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2; ffprobe -v error -show_entries format=duration -of csv=p=0 a$n.mp3; }
mix "$@"
