# Style samples (26 Dec 2026): 16 looks for Ashish to choose from
`vo.py` voice lines (Kokoro TTS, needs `kokoro-onnx` + model files from its GitHub releases: `kokoro.onnx`, `voices.bin`) -> `lib.py` drawing list, characters (`person`), style renderers, sound -> `scenes.py` 2D samples -> `clay.py` real 3D (GLSL ray marching with moderngl on the CPU, < 1 s per frame) -> `ink_dub.py` our V4 cast with a voice.
Run from a folder with `vo/`, `out/` and a `kenney` link: `python3 scenes.py test 01`, `python3 scenes.py render 01`, `python3 clay.py render 02`.
Samples only: NOT approved for the daily Shorts until Ashish picks numbers.
