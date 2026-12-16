# Invisible Force  |  Stage 03 of 05

Companion video   03_POP_Volume.mp4
Scene             Native.hip
Tested in         Houdini 22.0.368 on Windows

Extract this ZIP to a writable folder and open Native.hip. The scene contains the procedural setup. Large simulation caches and rendered frames are omitted. They can be regenerated.
The scene embeds the custom asset. The separate .hda under hda/ is for reuse in another project.

Open /obj/SMOKE/Silk. This is the first POP Solver and VDB version. Use /out/Review to render the 15 fps review sequence with a frame step of 2, then run hython source/encode.py Review. The scene timeline runs at 30 fps.

## Optional rebuild

Run commands from the folder containing the HIP. Use Houdini's hython for scripts that import hou. The source/build.py script recreates the original scene and can overwrite existing files. Run it only in a fresh copy if needed. Use empty output and cache directories after changing the scene.

External preview or encoding scripts may need Python with NumPy, OpenCV, Pillow, SciPy for the score, Windows fonts and FFmpeg on PATH. These are not required to open the HIP. Classroom MP4 files were compressed separately.

The visual direction came from the student. Codex assisted with scripting, asset development, rendering and validation.
