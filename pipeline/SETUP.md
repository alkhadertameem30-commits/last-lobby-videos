# Rebuild the Shorts pipeline in a fresh workspace
1. mkdir -p /home/claude/vid && cp pipeline/* /home/claude/vid/ && cd /home/claude/vid
2. gcc -O3 -march=native -ffast-math -shared -fPIC r.c -o r.so -lm
3. pip install --break-system-packages kokoro-onnx soundfile opencv-python-headless numpy pillow
4. mkdir -p tts seg out && cd tts && curl -L -O https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx && curl -L -O https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
5. Fonts used: Archivo Black and Anton (system fonts). Narrator: kokoro blend 0.6 am_puck + 0.4 am_michael, speed 1.1.
6. Each batch file (more.py / more2.py) defines shot functions + a VIDEOS dict; python3 <file> voice | still | render.
