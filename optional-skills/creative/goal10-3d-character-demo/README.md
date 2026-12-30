# Goal10 3D Character Demo

A starter Blender scene and Hermes skill for prototyping an original stylized character from the saved video reference notes.

## Contents

- `SKILL.md` — agent workflow and safety/quality rules.
- `scripts/blender_demo.py` — self-contained Blender scene generator.
- `references/reference-notes.md` — what was legible in the supplied reference video.
- `references/creative-toolkit.md` — saved creative-tool roles and integration caveats.

## Run the demo

From the skill directory, with Blender 3.6+ installed:

```bash
blender -b -P scripts/blender_demo.py
```

The script writes `goal10_character_demo.blend` and `goal10_character_demo.png` in the current working directory. Open the .blend file in Blender to inspect the scene and scrub frames 1–24 for the arm-swing preview.

## Current scope

This is a primitive-based blockout, not a finished anime model, a production rig, or a recovered copy of the source video's code. The script has been committed to GitHub but has not been executed in Blender in this environment. Run it locally and inspect the PNG before treating the demo as verified.
