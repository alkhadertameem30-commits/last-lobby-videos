# Rebuild the Shorts pipeline in a fresh workspace
1. mkdir -p /home/claude/vid && cp pipeline/* /home/claude/vid/ && cd /home/claude/vid
2. gcc -O3 -march=native -ffast-math -shared -fPIC r.c -o r.so -lm
3. pip install --break-system-packages kokoro-onnx soundfile opencv-python-headless numpy pillow
4. mkdir -p tts seg out && cd tts && curl -L -O https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx && curl -L -O https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
5. Fonts used: Archivo Black and Anton (system fonts). Narrator: kokoro blend 0.6 am_puck + 0.4 am_michael, speed 1.1.
6. Each batch file (more.py / more2.py) defines shot functions + a VIDEOS dict; python3 <file> voice | still | render.

## House style (use pipeline/more3.py as the template for every new Short)
- Characters: square cube-style (Roblox/Minecraft-like) via the Sharp wrapper + actor_sharp in more3.py.
- Captions: phrase captions (2-3 words at a time); wrap the key words in *asterisks* in the narration text to highlight them in yellow.
- Music: the soft music-box score in more3.py (soft_score / soundtrack_light): light major key first, switches to minor with a quiet heartbeat at the story's turn (the shot named in starts[fns.index('w_found')] - change that shot name per video), fades out on an unresolved chord. Original tune only.
- Story: "In this world..." style hook, one twist, ~30-35s, ends on "PART 2?" when it fits.
