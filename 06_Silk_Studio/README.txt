Invisible Force 06  |  Silk Studio 4.0

Open SilkStudio.hip in Houdini 22.0.368 on Windows. The embedded HDA works without a separate install. Use a writable directory. Look through HERO and select /obj/SMOKE/Silk. Start at frame 1.

CLASS DEMO

1. In Sources, press Three / Silk. Compare One / Whisper and Six / Fan. A layout preset resets all six slot settings. Save a copy before changing presets.
2. Return to Three / Silk. In Per stream choose slot 2. Turn on Solo edited stream. Move Horizontal offset slightly, then reduce Width multiplier. Switch Solo off to see the change in context.
3. Auto balance divides each stream's density by the square root of the number of active streams. Disabled and zero-intensity streams are excluded. Source spacing is capped at a total span of 1.8 units. Reducing the count clamps the selected slot.
4. The streams share one POP simulation. VEX branches the particle sheet before the streams enter a shared Sparse Pyro field. Each stream has its own shape and timing controls. Pyro mix at 0 bypasses the fluid branch.
5. After editing the simulation use Motion > Reset POP + Pyro, then play forward from frame 1. The timed reveal is off by default.
6. In Render, select Hero and press Render Preview. Find the PNG under renders. For an animation, open Sequence settings, choose the frame range and click Render to Disk. The default sequence covers 576 frames at 24 fps.

PLUGIN

For another scene, install hda/SilkStudio.hda using File > Import > Houdini Digital Asset, or the Asset Manager. Create Silk Studio inside a Geometry node. The SOP outputs a density VDB. Studio lighting, camera selection and render buttons depend on the supplied HIP. Use a fresh session if another definition of silk::stream_studio::4.0 is loaded.

FILES

Open docs/index.html for the English guide with eight annotated screenshots and original panel captures. The companion 06_Silk_Studio.mp4 is a silent 17-second demonstration. The first 15 seconds compare frame 4 of each preset and show the two new control panels. The last two seconds show 48 consecutive Karma frames at 24 fps. The scene has a longer timeline.

REBUILD

Run these from a fresh extracted copy. Use Houdini's hython for the first four scripts. The build script recreates the HIP and HDA and can overwrite edits. Skip the build to keep the supplied scene.

hython source/build.py
hython source/standalone.py
hython source/check.py
hython source/demo.py
python source/finish_demo.py

The last command needs Pillow, Windows Segoe UI fonts, and either FFmpeg on PATH or the imageio-ffmpeg package. The demo renderer resumes in eight-frame chunks. Use a new empty frames folder after changing the setup. Caches and rendered sequences are omitted from the ZIP.

The student directed visual development. Codex assisted with implementation, testing and packaging.
