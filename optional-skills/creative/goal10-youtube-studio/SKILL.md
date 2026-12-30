---
name: goal10-youtube-studio
description: Plans, creates, reviews and packages YouTube videos for Goal10.
version: 1.0.0
author: Goal10 (GitHub: chopdog419-code), with Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [youtube, shorts, video, editing, publishing, workflow]
    category: creative
---

# Goal10 YouTube Studio Skill

A repeatable workflow for planning, producing, reviewing and preparing YouTube videos. It uses connected services only when they are actually available and keeps final publication under the creator's approval.

## When to Use

- The user asks to plan, script, create, edit, package or publish a YouTube video or Short.
- The user asks to turn a saved visual reference into a repeatable YouTube production process.

## Prerequisites

- Use `terminal`, `read_file`, `patch` and `vision_analyze` when available for local assets and quality checks.
- Use connected YouTube/vidIQ actions only after checking the connected channel and publishing permissions.
- Use a video generator only after checking availability and disclosing any paid credit cost before one batch approval.
- Do not assume third-party tools in the user's preferred toolkit are connected.

## How to Run

1. Identify the content direction from the current request and saved project references. If the topic is clear, do not ask again.
2. Read the Creator Blueprint for the user's own channel before creating titles, thumbnails, ideas or descriptions; read script guidance before drafting scripts.
3. Prepare the production plan: hook, script, shot list, visual style, voice/music, captions, CTA, title, description, tags and thumbnail concept.
4. Make a first preview using an available no-cost route where practical. For paid generation, disclose the total estimated credit cost before asking for one approval for the complete batch.
5. Review the output for factual accuracy, pacing, audio balance, face visibility, captions, aspect ratio and export quality.
6. Show the preview and a draft post with title, description, tags, privacy and channel destination. Do not publish until the creator explicitly approves the exact draft.
7. After approval, publish once and verify the returned post status. Never retry a destination already submitted or completed.

## Quick Reference

- Shorts: 9:16, strong opening in the first 1–2 seconds, concise spoken copy and clear ending.
- Long-form: 16:9, clear promise, structured chapters and an end CTA.
- Audio: speech must remain clearly louder than background music.
- Visual safety: never cover the creator's face with captions, graphics or overlays.
- Review: per-section approve/reject/comment; no final edit or publication without creator approval.
- Publishing: use exact platform account IDs with canPublish=true; ask the creator for YouTube privacy and any synthetic-media disclosure answer when required.

## Procedure

### 1. Channel and brief
- Use connected account listing to find the user's YouTube channel and its publish eligibility.
- Use the channel's Creator Blueprint and actual uploaded-video context when available.
- Use an existing clear topic rather than asking a redundant question.
- Ask only for a missing essential choice, such as target channel or whether the video should be public, unlisted or private.

### 2. Script and story
- Write in the user's language unless they request another.
- Start with a hook, then deliver one clear idea per beat, and close with a natural CTA.
- Avoid unsupported claims, copied scripts, copyrighted lyrics and misleading promises.
- For the saved 3D reference, use the Goal10 3D Character Demo reference notes. Do not pretend the original source code was recovered.

### 3. Production
- Use the user's preferred tool roles where connected: Perplexity for research; Claude for scripting; Supen​​li/Syllaby for ideation; ElevenLabs for voice; Suno for original music; Canva/Skysnail for graphics; Luma/Runway for video; Descript for speech cleanup; RecCloud for summaries.
- If unavailable, use a verified alternative and state the limitation.
- Prefer a no-cost preview first when its format is suitable.
- Keep separate project files, source, exports and notes.

### 4. Review
- Verify the actual output, not just the prompt or generation job.
- Keep the speaker's face visible and speech above music.
- Check that text is readable and within safe margins.
- Provide a review page or clearly separated sections for approve/reject/comment.
- Do not finalize or publish until the creator approves.

### 5. YouTube packaging and publishing
- Prepare a title under 100 characters, concise description, relevant tags and thumbnail plan.
- Create a draft against the exact connected YouTube account.
- Show title, description, media, privacy and any disclosure fields.
- Publishing is a separate action: call it only after the creator sees the draft and clearly says to post that exact draft.
- Verify status; report the public URL only when the platform confirms completion.

## Pitfalls

- A created video file is not the same as a published YouTube video.
- A saved skill in a GitHub repository is not automatically installed in a running Hermes instance.
- Never invent channel names, handles, permissions, video URLs or analytics.
- Never claim an external tool is connected without checking.
- Never publish an unreviewed video or choose privacy settings for the creator.
- Do not spend paid credits before the total cost is disclosed and approved.

## Verification

- Confirm the generated file exists and inspect it.
- Confirm the YouTube draft is ready and show it to the creator.
- After explicit approval, check the publish status until completed or a clear failure is returned.
