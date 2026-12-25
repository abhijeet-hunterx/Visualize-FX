# Rendering, review and handoff

## Choose settings from evidence

- Confirm Blender build, active project, intended render machine, GPU backend, available VRAM, storage and linked media. The connected machine may differ from the delivery machine. Preserve the approved engine, FPS, aspect, frame range, caption visibility, audio mix and look. Check version-specific properties and sockets before scripting.
- Keep the viewport responsive independently of final quality. On capable laptops, test EEVEE with AgX, half-resolution reflections, soft area lights, local volumes and compositing. A useful first test is 12 viewport and 48 render samples. Tune from visible noise, motion and memory pressure. For Cycles, check that the intended device is actually rendering. Avoid global preference changes.
- When shadow buffers overflow, reduce redundant shadow casters on fills and overlapping practicals first. Test shadow resolution, volume steps, ray cost and buffer size against available memory. Keep directional contact shadows. Recheck the heaviest shot and logs. Disclose consequential compromises before adopting changes to the approved look.

## Full preview with sound

1. For a requested whole-film review, default to **20% of each dimension** at the original FPS and full duration. At 1080 × 1920 this is 216 × 384. Respect other requested sizes. Use even output dimensions for H.264 4:2:0. Check the actual encoded dimensions.
2. Use an isolated process or copy. Keep all preview overrides temporary. Render the approved camera with effects, labels, caption visibility and compositing intact. Try four EEVEE samples for motion review. Scale pixel-based blur kernels and other screen-space sizes where needed. Inspect the opening, darkest shot, contact, peak effects and loop at review size. Disclose noise or omitted effects.
3. Preserve narration, pauses, offsets, fades, speed and track balance. Use the scene mix for edited or layered sound. Direct muxing is suitable for a verified unmodified single track aligned at the first frame. Preserve the approved visual edit, including any sequencer overlays. Do not composite a visual sequence twice.
4. Render into a dedicated review directory. For a long job use numbered frames and checkpoint progress. Estimate remaining time from completed frames across different shots, separating startup compilation. Encode a playable H.264 MP4 with AAC sound and fast start. Keep the final settings and output path untouched.
5. Run the checks below, give a direct local link, state resolution, runtime and compromises, and wait for feedback. Approval of a preview alone does not authorize a final render.

## Preflight and decision

- If the user requests readiness or delegates preparation, time two or three full-resolution frames at the actual final settings. Sample a typical shot, a detailed close-up and the heaviest effects shot. Separate shader warm-up from steady times. Inspect saved images and logs for missing textures, sharpness, clipping, noise, shadow warnings and broken caches.
- Estimate hours as sum of representative seconds per frame × remaining frame count **for each shot class**, divided by 3600. Give a range when timings vary. Separately estimate encoding and verification. Estimate storage from actual PNG sizes plus space for temporary files and the movie. Check free space on each target volume.
- Report dimensions, effective FPS, duration, audio and subtitle state, engine, timings, disk budget and unresolved issues. Obtain a separate final decision after the estimate. For a long local run remind the user about power, sleep, ventilation and heavy apps.
- If the user will render personally, stop. When helpful give the exact approved file, output path, frame range and audio instructions. PNG sequences contain no audio. Explain how the approved mix will be combined with the frames. Never start a job, edit the project or change system settings on their behalf after handoff without a new request.

## Approved final and recovery

Use a version-specific frame folder. Record the source revision, render settings, frame range, naming pattern, FPS, dimensions, linked assets and cache versions. Freeze these during the run. Before resuming compare the record and verify existing frames decode at the right dimensions. Identify missing, duplicated, empty or corrupt frames. Render only missing or invalid ranges from the same revision. If provenance differs, use a fresh folder. Preserve completed frames until the movie passes checks.

## Verify both preview and final

Count frames inclusively. Effective FPS is fps divided by fps_base. Expected seconds are frame count divided by effective FPS. Pass the same rate when reading the image sequence. Account for the first frame number. Avoid truncating either stream to hide mismatches. Pad only intended silence or the fractional last frame. Resolve meaningful differences against the approved edit.

Run the bundled checker with Python, FFmpeg and FFprobe on PATH. Example from the skill directory for a 2,554-frame preview with sound:

    python scripts/check_movie.py "Review/preview.mp4" --size 216x384 --fps 24 --frames 2554

Use actual expected values, including fractional FPS such as 24000/1001. The checker tests stream structure, frame count, time bounds and decode integrity. Independently compare sound to the approved mix near the start, middle and end. Check a precise spoken cue, final tail and loop by playback if available. Check motion and exposure across cuts and review once muted for readability. State which checks were performed, sampled or unavailable. Reopen the delivered file at its destination and report its path and any limitations.
