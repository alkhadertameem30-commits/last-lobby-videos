# renders film 12 and copies every finished frame to permanent storage
cd /tmp/f; exec > setup.log 2>&1; mkdir -p /workspace/f12 fr/film12; cp -n /workspace/f12/*.jpg fr/film12/ 2>/dev/null
(apt-get update -qq; apt-get install -y -qq ffmpeg libegl1 libgl1 libxi6 libxrender1 libxkbcommon0 libsm6 libxfixes3 libxxf86vm1 libxext6)
command -v uv || pip install -q uv
[ -x /tmp/v/bin/python ] || { uv venv --python 3.13 /tmp/v && VIRTUAL_ENV=/tmp/v uv pip install bpy==5.3.1 opencv-python-headless pillow numpy; }
P=/tmp/v/bin/python; export RW=810 RH=1440; L=""
( while [ ! -e /tmp/f/alldone ]; do cp -u fr/film12/?????.jpg /workspace/f12/ 2>/dev/null; sleep 12; done ) &
for k in 0 1 2 3 4 5; do $P job12.py film12 CYCLES 8 $k 6 > j12.$k.log 2>&1 & L="$L $!"; done; wait $L
[ $(ls fr/film12/?????.jpg | wc -l) -ge 3376 ] || $P job12.py film12 CYCLES 8 0 1 > j12.x.log 2>&1
cp -u fr/film12/?????.jpg /workspace/f12/; touch alldone
ffmpeg -hide_banner -v error -y -framerate 30 -i fr/film12/%05d.jpg -c:v h264_nvenc -preset p5 -rc vbr -cq 16 -b:v 0 -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 /tmp/s12.mp4; cp /tmp/s12.mp4 /workspace/s12.mp4; touch /tmp/f/encoded
