---
name: goal10-3d-character-demo
description: Builds and reviews stylized 3D character prototypes.
version: 1.0.0
author: Goal10 (GitHub: chopdog419-code), with Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [3d, character, blender, animation, toon]
    category: creative
---

# Goal10 3D Character Demo Skill

Create a small, inspectable 3D character prototype inspired by the user's saved reference video. This skill creates an original demo; it does not claim to recover the video's complete source code or exact model.

## When to Use

- The user asks for an anime/toon character demo, character blockout, coat/hair variation, or a simple walk/run preview.
- The user wants to turn the saved reference breakdown into an original prototype.

## Prerequisites

- Blender 3.6 or newer installed locally.
- The agent can use `terminal` to check for Blender and run the script, and `read_file` / `patch` to inspect or edit project files.
- Render output requires a working Blender installation. No cloud render or paid credits are assumed.

## How to Run

1. Save or locate `scripts/blender_demo.py` within this skill.
2. Run it with Blender in background mode: `blender -b -P scripts/blender_demo.py`.
3. The script saves `goal10_character_demo.blend` and a preview render named `goal10_character_demo.png` in the current working directory.

## Quick Reference

- Geometry: original primitive-based stylized character blockout.
- Materials: simple toon-like flat palette with material lighting.
- Animation: keyed idle/walk-style arm and leg motion, designed as a starter preview rather than a production rig.
- Reference: `references/reference-notes.md` records only the source-video details that were legible.

## Procedure

1. Read `references/reference-notes.md` before building; distinguish observed facts from inferred ideas.
2. Check Blender availability with `terminal`. If unavailable, do not claim the demo was rendered.
3. Run the starter script and inspect the saved scene and render.
4. Improve proportions, coat silhouette, hair clumps, shader and motion in separate passes.
5. Use `vision_analyze` on the render when available; check silhouette, face readability, intersections, lighting and framing.
6. Present a preview and a concise change log. Do not publish or overwrite the user's final footage without explicit approval.

## Pitfalls

- Do not describe the rough blockout as a finished anime character or production-ready rig.
- Do not invent unreadable source-code fragments from the reference video.
- Do not add captions, graphics or overlays over a user's face in any footage.
- For video edits, keep speech clearly louder than background music.
- Before any paid video-generation/editing workflow, disclose the total estimated credit cost upfront and obtain one approval for the complete batch.
- The user's listed third-party creative tools are not automatically connected to Hermes. Check availability before claiming an integration works.

## Verification

- Confirm Blender exits successfully.
- Confirm both output files exist and are non-empty.
- Inspect the PNG preview for framing, missing geometry and obvious intersections.
- Report exactly what was and was not verified; never claim a render was checked unless it was opened or inspected.
