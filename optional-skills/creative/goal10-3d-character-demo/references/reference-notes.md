# Saved reference video notes

Source: Facebook video supplied by the user and uploaded in the conversation as a 43.52-second, 640×360 MP4.

## What was visibly identifiable

- Source labels: `src/base.py`, `src/coat.py`, `src/hair.py`, and `src/toon.js`.
- The clip depicts a stylized 3D character pipeline with body landmarks/measurements, coat or clothing geometry, hair clumps, toon-style shading, and motion labels including `Walk` and `Run_Loop`.
- A readable shader fragment used a dot product remapped into a 0–1 range and a smoothstep threshold for a lighting band. Other visible fragments mixed skin, cloth, gear and hair color terms.
- Some body landmark coordinates and measurement values were visible, but OCR quality was imperfect.

## Reliability boundary

The full original source was not present in the video as a downloadable text file. Several code panels were too small or blurred for reliable transcription. This note is a visual/OCR summary, not a recovered source repository. Do not present guessed geometry, animation values or unreadable code as exact facts.

## Demo direction

Build an original, modular character prototype with:
1. A proportioned base body and readable silhouette.
2. A coat/clothing layer with simple trim.
3. Hair built from separate clumps.
4. A restrained toon-like material palette.
5. A preview animation that can later be upgraded to a proper rig and walk/run cycles.
