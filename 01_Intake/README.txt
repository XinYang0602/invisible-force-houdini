# Invisible Force  |  Stage 01 of 05

Companion video   01_Intake.mp4
Scene             Intake.hip
Tested in         Houdini 22.0.368 on Windows

Extract this ZIP to a writable folder and open Intake.hip. The scene contains the procedural setup. Large simulation caches and rendered frames are omitted. They can be regenerated.

Open /obj/STEAM/Suction to edit travel time and turbulence. The HIP contains procedural points and the model. The supplied three-view video uses an external density projection. Run hython source/build.py to regenerate the point cache and then python source/preview.py.

## Optional rebuild

Run commands from the folder containing the HIP. Use Houdini's hython for scripts that import hou. The source/build.py script recreates the original scene and can overwrite existing files. Run it only in a fresh copy if needed. Use empty output and cache directories after changing the scene.

External preview or encoding scripts may need Python with NumPy, OpenCV, Pillow, SciPy for the score, Windows fonts and FFmpeg on PATH. These are not required to open the HIP. Classroom MP4 files were compressed separately.

The visual direction came from the student. Codex assisted with scripting, asset development, rendering and validation.
