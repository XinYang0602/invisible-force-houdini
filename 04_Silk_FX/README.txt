# Invisible Force  |  Stage 04 of 05

Companion video   04_Silk_FX.mp4
Scene             SilkFX2.hip
Tested in         Houdini 22.0.368 on Windows

Extract this ZIP to a writable folder and open SilkFX2.hip. The scene contains the procedural setup. Large simulation caches and rendered frames are omitted. They can be regenerated.
The scene embeds the custom asset. The separate .hda under hda/ is for reuse in another project.

Select /obj/SMOKE/Silk and look through FILM. Frame 343 shows the main composition. For the 24 fps review run hython source/batch.py frames 960 4 1 576. Run python source/score.py then python source/finish.py. Clean.mp4 is the ungraded version.

## Optional rebuild

Run commands from the folder containing the HIP. Use Houdini's hython for scripts that import hou. The source/build.py script recreates the original scene and can overwrite existing files. Run it only in a fresh copy if needed. Use empty output and cache directories after changing the scene.

External preview or encoding scripts may need Python with NumPy, OpenCV, Pillow, SciPy for the score, Windows fonts and FFmpeg on PATH. These are not required to open the HIP. Classroom MP4 files were compressed separately.

The visual direction came from the student. Codex assisted with scripting, asset development, rendering and validation.
