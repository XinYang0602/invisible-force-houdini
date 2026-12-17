# Invisible Force  |  Stage 05 of 05

Companion video   05_POP_Pyro.mp4
Scene             SilkHybrid.hip
Tested in         Houdini 22.0.368 on Windows

Extract this ZIP to a writable folder and open SilkHybrid.hip. The scene contains the procedural setup. Large simulation caches and rendered frames are omitted. They can be regenerated.
The scene embeds the custom asset. The separate .hda under hda/ is for reuse in another project.

Select /obj/SMOKE/Silk and open Pyro. Set Pyro mix to 0 for the POP branch and 0.76 for the hybrid. Reset POP + Pyro after source edits. Start from frame 1 and allow the simulation to cook. For the 24 fps film run hython source/simulate.py 576 and hython source/render.py frames 1 576 1. Then run python source/score.py and python source/finish.py. The eight-second comparison uses the original POP frames from stage 04. Place the extracted SilkFX2 folder next to SilkHybrid and regenerate its frames before running python source/append_comparison.py.

## Optional rebuild

Run commands from the folder containing the HIP. Use Houdini's hython for scripts that import hou. The source/build.py script recreates the original scene and can overwrite existing files. Run it only in a fresh copy if needed. Use empty output and cache directories after changing the scene.

External preview or encoding scripts may need Python with NumPy, OpenCV, Pillow, SciPy for the score, Windows fonts and FFmpeg on PATH. These are not required to open the HIP. Classroom MP4 files were compressed separately.

The visual direction came from the student. Codex assisted with scripting, asset development, rendering and validation.
