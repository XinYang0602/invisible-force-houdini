# Invisible Force

Can a viewer see the pull of a range hood without arrows? These Houdini studies explore how the shape and timing of smoke make suction visible.

## 01 · Intake

![Three views of the intake study](01_Intake/preview.jpg)

VEX places each point according to its age. Three views make the upward motion easy to follow, but the dense plume obscures individual strands.

[Watch MP4](01_Intake/01_Intake.mp4) · [Download source ZIP](01_Intake/01_Intake_Source.zip) · [Browse code](01_Intake/source)

Open **Intake.hip** and select `/obj/STEAM/Suction` to adjust travel time and turbulence.

## 02 · Nocturne

![Two wisps against a dark background](02_Nocturne/preview.jpg)

Two folding sheets of points leave more room between the wisps. Python and NumPy generate their shapes inside a Houdini Digital Asset. The projection pass draws fine threads where the points overlap.

[Watch MP4](02_Nocturne/02_Nocturne.mp4) · [Download source ZIP](02_Nocturne/02_Nocturne_Source.zip) · [Browse code](02_Nocturne/source) · [Nocturne HDA](02_Nocturne/hda/Nocturne.hda)

Open **Nocturne.hip** and select `/obj/SMOKE/Nocturne` to adjust the second wisp and loop length. The scene embeds the asset. To rerun the export, set the hython executable path in `02_Nocturne/source/export.py` to match your installation.

## 03 · From points to volume

![Two smoke strands converge under the hood in a Karma render](03_POP_Volume/preview.jpg)

A POP Solver moves 61,440 particles. VEX folds the particle sheet into shape, then Houdini converts the particle density into a fog VDB. Karma renders the smoke and hood under the same lights.

[Watch MP4](03_POP_Volume/03_POP_Volume.mp4) · [Download source ZIP](03_POP_Volume/03_POP_Volume_Source.zip) · [Browse code](03_POP_Volume/source) · [Native Intake HDA](03_POP_Volume/hda/NativeIntake.hda)

Open **Native.hip** and select `/obj/SMOKE/Silk` to edit the smoke. Use `/out/Review` to render the review sequence.

## 04 · Silk FX — A six-shot product film

![A narrow ribbon of smoke rises toward the illuminated intake](04_Silk_FX/preview.jpg)

The 24-second film follows one main strand from a close-up to a wider view of the hood and back to the intake. Two faint wisps, eight fine filaments and a diffuse layer add depth while keeping the center clear.

[Watch MP4](04_Silk_FX/04_Silk_FX.mp4) · [Download source ZIP](04_Silk_FX/04_Silk_FX_Source.zip) · [Browse code](04_Silk_FX/source) · [Silk FX 2.0 HDA](04_Silk_FX/hda/SilkFX2.hda)

Open **SilkFX2.hip**, select `/obj/SMOKE/Silk` and look through the `FILM` camera. Jump to frame 343 for the main composition.

## 05 · Silk Hybrid — A softer edge with Sparse Pyro

![A single ribbon of smoke with soft curls at the edges](05_POP_Pyro/preview.jpg)

POP particles supply density, temperature and velocity to Sparse Pyro. The solved velocity field bends the strands, while a faint wake softens their edges. The 24-second film ends with an additional eight seconds comparing both versions under the same lighting.

[Watch MP4](05_POP_Pyro/05_POP_Pyro.mp4) · [Download original source ZIP](05_POP_Pyro/05_POP_Pyro_Source.zip) · [Browse code](05_POP_Pyro/source) · [Silk Hybrid HDA](05_POP_Pyro/hda/SilkHybrid.hda) · [Panel guide](05_POP_Pyro/guide)

![POP on the left and POP with Sparse Pyro on the right](05_POP_Pyro/comparison.jpg)

For the six-tab interface, download [SilkHybrid_Panels.hip](05_POP_Pyro/SilkHybrid_Panels.hip) separately and open `/obj/SMOKE/Silk`. Set **Pyro mix** to **0** for POP alone or **0.76** for the hybrid. Use **Motion → Reset POP + Pyro** after edits and play from frame 1.

## 06 · Silk Studio — Directing multiple smoke streams

| One · Whisper | Three · Silk | Six · Fan |
| --- | --- | --- |
| ![One stream](06_Silk_Studio/docs/gallery/single.png) | ![Three streams](06_Silk_Studio/docs/gallery/trio.png) | ![Six streams](06_Silk_Studio/docs/gallery/fan.png) |

One POP simulation feeds up to six streams into a shared Sparse Pyro solver. Adjust each stream’s position, width, intensity and timing. Auto balance scales density as streams enter or leave the shot.

[17-second walkthrough](06_Silk_Studio/06_Silk_Studio.mp4) · [Clean animation](06_Silk_Studio/06_Trio_Clean.mp4) · [Source ZIP](06_Silk_Studio/06_Silk_Studio_Source.zip) · [Browse code](06_Silk_Studio/source) · [Silk Studio HDA](06_Silk_Studio/hda/SilkStudio.hda) · [Eight-panel guide](06_Silk_Studio/docs)

Open **SilkStudio.hip** and select `/obj/SMOKE/Silk`. Choose **Three / Silk** under **Sources**. In **Per stream**, solo the second stream and change its width. Disable solo, then use **Motion → Reset POP + Pyro** and play from frame 1.

## Setup

Extract the stage ZIP to a writable directory. The scenes were tested with Houdini 22.0.368 on Windows. Each stage includes a README.txt with rebuild instructions. Stages 01 and 02 use an external projection pass. Stages 03 through 06 use Karma. Rebuild in a fresh copy to protect scene edits.

The student directed visual development. Codex assisted with implementation and testing.
