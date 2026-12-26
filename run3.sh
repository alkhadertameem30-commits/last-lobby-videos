cd /tmp/f; exec > setup.log 2>&1; set -x
(apt-get update -qq; apt-get install -y -qq ffmpeg libegl1 libgl1 libxi6 libxrender1 libxkbcommon0 libsm6 libxfixes3 libxxf86vm1 libxext6)
command -v uv || pip install -q uv
[ -x /tmp/v/bin/python ] || { uv venv --python 3.13 /tmp/v && VIRTUAL_ENV=/tmp/v uv pip install bpy==5.3.1 opencv-python-headless pillow numpy; }
P=/tmp/v/bin/python; F=$1; NP=${2:-5}; L=""
for k in $(seq 0 $((NP-1))); do $P job.py film$F CYCLES 14 $k $NP > j$F.$k.log 2>&1 & L="$L $!"; done; wait $L
$P job.py film$F CYCLES 14 0 1 > j$F.x.log 2>&1
$P capt.py $F fr/film$F c$F.mp4 > c$F.log 2>&1 && mkdir -p /workspace/out && cp c$F.mp4 /workspace/out/ && echo DONE$F >> done.txt
