# Invisible Force  |  Stage 02 of 05

Companion video   02_Nocturne.mp4
Scene             Nocturne.hip
Tested in         Houdini 22.0.368 on Windows

Extract this ZIP to a writable folder and open Nocturne.hip. The scene contains the procedural setup. Large simulation caches and rendered frames are omitted. They can be regenerated.
The scene embeds the custom asset. The separate .hda under hda/ is for reuse in another project.

Open /obj/SMOKE/Nocturne and adjust Second wisp or Loop length. The film uses an external projection. Run python source/export.py video for the saved settings or python source/render.py for the original default look.

## Optional rebuild

Run commands from the folder containing the HIP. Use Houdini's hython for scripts that import hou. The source/build.py script recreates the original scene and can overwrite existing files. Run it only in a fresh copy if needed. Use empty output and cache directories after changing the scene.

External preview or encoding scripts may need Python with NumPy, OpenCV, Pillow, SciPy for the score, Windows fonts and FFmpeg on PATH. These are not required to open the HIP. Classroom MP4 files were compressed separately.

The visual direction came from the student. Codex assisted with scripting, asset development, rendering and validation.
