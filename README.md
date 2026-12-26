# Visualize F/X

A Codex skill for making vertical Blender stories and mechanism explainers. Start with a question, narration or recorded voiceover. Develop shot timing, model the scene, review an animation with sound and decide who handles the final render.

## Install in Codex

Open this repository on GitHub. Press **Y** on the skill directory page for a link pinned to a revision, or copy the normal URL for the latest version. The [skill directory](skills/visualize-fx) contains SKILL.md, assets, instructions and scripts. Review them before installing.

Paste this request into Codex to install the latest version.

    $skill-installer Install the skill from https://github.com/abhijeet-hunterx/Visualize-FX/tree/main/skills/visualize-fx

Start a new Codex session and try the example below. If the skill is missing, restart Codex and check the manual installation path.

### Manual installation

1. Choose **Code → Download ZIP** on GitHub and extract it.
2. Copy the complete `skills/visualize-fx` folder into your Codex skills directory. Use `$CODEX_HOME/skills` when configured. The default is `%USERPROFILE%\.codex\skills` on Windows or `~/.codex/skills` on macOS and Linux.
3. Verify that the path ends in `skills/visualize-fx/SKILL.md`. Keep agents, assets, references and scripts alongside that file. Back up any existing local edits before replacing a previous installation.

## Story and animation choices

The [discovery guide](skills/visualize-fx/references/discovery.md) covers progressive invention, surprising design choices, behind-the-scenes reveals and historical reconstruction. The [direction guide](skills/visualize-fx/references/direction.md) covers physical transitions and loop review.

## First project

For moving mechanisms, see the [film projector example](skills/visualize-fx/references/projector.md). It covers a continuous workbench shot, a threaded film path, a running projection and a pencil loop. The optional [Blender motion check](skills/visualize-fx/scripts/check_coupling.py) detects relative drift between rigidly attached parts.

    $visualize-fx Plan a 30-second vertical Blender explainer about how
    a bicycle freewheel works. Use the supplied garage template.
    Start with narration and a shot list. Wait for my approval before editing.

Use a Codex environment with access to your project files and Blender for 3D work. The planning and writing guides can be used without Blender.

- **Blender** — The template and four embedded scripts were tested with Blender 5.3.1 on Windows. Other builds and operating systems have not been tested. Use File → Save As to make a project copy before running scripts. Leave the bundled master intact.
- **Media** — Supply your own voiceover and matching SRT. Optional word timing JSON helps align actions. External reference media, personal projects and commercial services are excluded.
- **Video checks** — Install Python 3, FFmpeg and FFprobe on PATH to use the [movie checker](skills/visualize-fx/scripts/check_movie.py). Run it with `--help` for its arguments.

## Garage template

Open [the Blender file](skills/visualize-fx/assets/Explainer_Garage_Template.blend) and read its README text in the Scripting workspace. The four numbered scripts are embedded and also provided as [readable source](skills/visualize-fx/scripts). Run the embedded copies manually in the project copy after reviewing them. Global script auto-execution is unnecessary.

| Script | Use |
| --- | --- |
| 0_QUALITY.py | Choose an EEVEE or Cycles preset. Check device settings first. |
| 1_VOICE_AND_MARKERS.py | Start narration at frame 1 and create VO markers. Use a single audio file and SRT beside the project or set the filenames explicitly. |
| 2_SUBTITLES.py | Build timed captions for the portrait layout. |
| 3_LABELS.py | Edit the example list and generate animated labels and leaders. |

Rerunning helpers replaces their generated strips, markers or text objects. Keep a backup of manual adjustments. Adapt the default closing hold for a loop. The room and guides assume the supplied portrait setup.

## Workflow

[Story](skills/visualize-fx/references/story.md) · [Mechanism](skills/visualize-fx/references/explainer.md) · [Writing](skills/visualize-fx/references/writing.md) · [Direction](skills/visualize-fx/references/direction.md) · [Production](skills/visualize-fx/references/production.md) · [Cinematic craft](skills/visualize-fx/references/cinematic.md) · [Review and rendering](skills/visualize-fx/references/rendering.md)

The default review movie uses 20% of each dimension with the original frame rate and synchronized audio. The final render requires a separate decision. You can also render the finished project yourself.

## Font credits

Barlow Condensed Bold and SemiBold are packed in the garage file. Copyright 2017 The Barlow Project Authors. The [SIL Open Font License](skills/visualize-fx/assets/Barlow-OFL.txt) applies to the fonts only.
